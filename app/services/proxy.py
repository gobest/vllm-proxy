import json
import logging
import time
from typing import Any, AsyncGenerator, Optional

import httpx

from app.models import RegisteredModel
from app.services.logger import RequestLogger, generate_request_id, get_logger
from app.services.stats import compute_turn_stats
from app.services.database import get_database

logger = logging.getLogger(__name__)


class ProxyService:
    def __init__(self):
        self._client: Optional[httpx.AsyncClient] = None
        self._logger = get_logger()

    async def _get_client(self) -> httpx.AsyncClient:
        if self._client is None:
            self._client = httpx.AsyncClient(timeout=300.0)
        return self._client

    async def close(self) -> None:
        if self._client:
            await self._client.aclose()
            self._client = None

    async def forward_request(
        self,
        model: RegisteredModel,
        request_body: dict[str, Any],
        session_id: str = "",
        parent_session_id: str = "",
        client_headers: dict[str, str] | None = None,
    ) -> tuple[int, dict[str, Any], float]:
        request_id = generate_request_id()
        start_time = time.time()

        client = await self._get_client()

        url = f"{model.base_url.rstrip('/')}/chat/completions"

        headers = self._build_headers(model, client_headers)

        if model.provider == "anthropic":
            url = f"{model.base_url.rstrip('/')}/messages"
            request_body = self._convert_to_anthropic(request_body)

        db = get_database()
        settings = await db.get_settings()

        try:
            request_headers_log = json.dumps(dict(headers), ensure_ascii=False) if await self._should_log_headers(settings) else None
            request_body_log = json.dumps(request_body, ensure_ascii=False, default=str) if await self._should_log_body(settings) else None

            response = await client.post(
                url,
                json=request_body,
                headers=headers,
            )

            latency_ms = (time.time() - start_time) * 1000

            try:
                response_body = response.json()
            except Exception:
                response_body = {"raw": response.text}

            response_headers_log = json.dumps(dict(response.headers), ensure_ascii=False) if await self._should_log_resp_headers(settings) else None
            response_body_log = json.dumps(response_body, ensure_ascii=False, default=str) if await self._should_log_body(settings) else None

            stats = compute_turn_stats(
                request_body=request_body,
                response_body=response_body,
                model=model.name,
                latency_ms=latency_ms,
                ttft_ms=latency_ms,
                session_id=session_id,
            )

            await self._persist_turn(
                stats=stats,
                request_id=request_id,
                model=model,
                request_body=request_body,
                response_body=response_body,
                latency_ms=latency_ms,
                session_id=session_id,
                parent_session_id=parent_session_id,
                settings=settings,
                request_headers_log=request_headers_log,
                response_headers_log=response_headers_log,
                request_body_log=request_body_log,
                response_body_log=response_body_log,
                response_status=response.status_code,
            )

            self._logger.log_request(
                request_id=request_id,
                model=model.name,
                provider=model.provider,
                request_body=request_body,
                response_status=response.status_code,
                response_body=response_body,
                latency_ms=latency_ms,
                tokens=self._extract_tokens(response_body),
                stats=stats,
                settings=settings,
                request_headers=request_headers_log,
                response_headers=response_headers_log,
            )

            return response.status_code, response_body, latency_ms

        except Exception as e:
            latency_ms = (time.time() - start_time) * 1000
            self._logger.log_request(
                request_id=request_id,
                model=model.name,
                provider=model.provider,
                request_body=request_body,
                response_status=500,
                latency_ms=latency_ms,
                error=str(e),
            )
            raise

    async def forward_streaming_request(
        self,
        model: RegisteredModel,
        request_body: dict[str, Any],
        session_id: str = "",
        parent_session_id: str = "",
        client_headers: dict[str, str] | None = None,
    ) -> AsyncGenerator[str, None]:
        request_id = generate_request_id()
        start_time = time.time()
        first_chunk_time: Optional[float] = None

        client = await self._get_client()

        url = f"{model.base_url.rstrip('/')}/chat/completions"

        headers = self._build_headers(model, client_headers)

        if model.provider == "anthropic":
            url = f"{model.base_url.rstrip('/')}/messages"
            request_body = self._convert_to_anthropic(request_body)
            request_body["stream"] = True

        request_body["stream"] = True

        full_response_parts: list[dict] = []
        tokens_info = {}
        chunk_count = 0

        db = get_database()
        settings = await db.get_settings()

        try:
            async with client.stream(
                "POST",
                url,
                json=request_body,
                headers=headers,
            ) as response:
                resp_headers = dict(response.headers)
                resp_status = response.status_code
                if response.status_code >= 400:
                    error_body = await response.aread()
                    try:
                        error_json = json.loads(error_body)
                    except Exception:
                        error_json = {"error": {"message": error_body.decode(errors="replace")}}
                    yield f"data: {json.dumps(error_json)}\n\n"
                    yield "data: [DONE]\n\n"
                    latency_ms = (time.time() - start_time) * 1000
                    response_headers_log = json.dumps(resp_headers, ensure_ascii=False) if await self._should_log_resp_headers(settings) else None
                    self._logger.log_request(
                        request_id=request_id,
                        model=model.name,
                        provider=model.provider,
                        request_body=request_body,
                        response_status=response.status_code,
                        response_body=error_json,
                        latency_ms=latency_ms,
                        response_headers=response_headers_log,
                    )
                    return

                async for line in response.aiter_lines():
                    if line.startswith("data: "):
                        data = line[6:]
                        if data == "[DONE]":
                            yield "data: [DONE]\n\n"
                            break

                        if first_chunk_time is None:
                            first_chunk_time = time.time()

                        try:
                            chunk_data = json.loads(data)
                            full_response_parts.append(chunk_data)
                            chunk_count += 1
                            yield f"data: {data}\n\n"
                        except json.JSONDecodeError:
                            continue
                    elif line:
                        yield f"{line}\n"

            latency_ms = (time.time() - start_time) * 1000
            ttft_ms = (first_chunk_time - start_time) * 1000 if first_chunk_time else latency_ms

            response_body = self._merge_stream_parts(full_response_parts)
            if not response_body:
                response_body = {"streamed": True, "chunks_count": chunk_count}

            stats = compute_turn_stats(
                request_body=request_body,
                response_body=response_body,
                model=model.name,
                latency_ms=latency_ms,
                ttft_ms=ttft_ms,
                session_id=session_id,
            )

            request_headers_log = json.dumps(dict(headers), ensure_ascii=False) if await self._should_log_headers(settings) else None
            request_body_log = json.dumps(request_body, ensure_ascii=False, default=str) if await self._should_log_body(settings) else None
            response_body_log = json.dumps(response_body, ensure_ascii=False, default=str) if await self._should_log_body(settings) else None
            response_headers_log = json.dumps(dict(resp_headers), ensure_ascii=False) if await self._should_log_resp_headers(settings) else None

            await self._persist_turn(
                stats=stats,
                request_id=request_id,
                model=model,
                request_body=request_body,
                response_body=response_body,
                latency_ms=latency_ms,
                session_id=session_id,
                parent_session_id=parent_session_id,
                settings=settings,
                request_headers_log=request_headers_log,
                response_headers_log=response_headers_log,
                request_body_log=request_body_log,
                response_body_log=response_body_log,
                response_status=resp_status,
            )

            self._logger.log_request(
                request_id=request_id,
                model=model.name,
                provider=model.provider,
                request_body=request_body,
                response_status=200,
                response_body=response_body,
                latency_ms=latency_ms,
                tokens=tokens_info,
                stats=stats,
                settings=settings,
                request_headers=request_headers_log,
                response_headers=response_headers_log,
            )

        except Exception as e:
            latency_ms = (time.time() - start_time) * 1000
            self._logger.log_request(
                request_id=request_id,
                model=model.name,
                provider=model.provider,
                request_body=request_body,
                response_status=500,
                latency_ms=latency_ms,
                error=str(e),
            )
            raise

    def _build_headers(
        self,
        model: RegisteredModel,
        client_headers: dict[str, str] | None,
    ) -> dict[str, str]:
        SKIP_HEADERS = {
            "content-length", "host", "transfer-encoding",
            "connection", "authorization",
        }
        headers: dict[str, str] = {}
        if client_headers:
            for key, value in client_headers.items():
                if key.lower() not in SKIP_HEADERS:
                    headers[key] = value
        headers.setdefault("Content-Type", "application/json")
        headers["Authorization"] = f"Bearer {model.api_key}"
        if model.provider == "anthropic":
            headers.setdefault("anthropic-version", "2023-06-01")
        return headers

    async def _should_log_headers(self, settings: dict[str, str]) -> bool:
        return settings.get("log_request_headers") == "true"

    async def _should_log_resp_headers(self, settings: dict[str, str]) -> bool:
        return settings.get("log_response_headers") == "true"

    async def _should_log_body(self, settings: dict[str, str]) -> bool:
        return settings.get("log_request_body") != "false"

    async def _persist_turn(
        self,
        stats: dict[str, Any],
        request_id: str,
        model: RegisteredModel,
        request_body: dict[str, Any],
        response_body: dict[str, Any],
        latency_ms: float,
        session_id: str,
        parent_session_id: str,
        settings: dict[str, str],
        request_headers_log: Optional[str],
        response_headers_log: Optional[str],
        request_body_log: Optional[str],
        response_body_log: Optional[str],
        response_status: int = 0,
    ) -> None:
        if not session_id:
            return

        try:
            db = get_database()
            await db.upsert_agent(
                agent_id=session_id,
                parent_id=parent_session_id if parent_session_id else None,
                name="",
                model=model.name,
                provider=model.provider,
            )
            turn_index = await db.increment_turn_count(session_id)

            stats["request_id"] = request_id
            stats["turn_index"] = turn_index
            stats["provider"] = model.provider
            stats["timestamp"] = time.strftime("%Y-%m-%dT%H:%M:%S")
            stats["response_status"] = response_status

            if settings.get("log_request_headers") == "true":
                stats["request_headers"] = request_headers_log
            if settings.get("log_request_body") != "false":
                stats["request_body"] = request_body_log
            if settings.get("log_response_headers") == "true":
                stats["response_headers"] = response_headers_log
            if settings.get("log_response_body") != "false":
                stats["response_body"] = response_body_log

            await db.insert_turn(stats)
        except Exception as e:
            logger.error("Failed to persist turn stats: %s", e)

    def _merge_stream_parts(self, parts: list[dict]) -> dict[str, Any]:
        if not parts:
            return {}

        merged = {
            "id": "",
            "object": "chat.completion",
            "created": 0,
            "model": "",
            "choices": [],
            "usage": {},
        }

        choices_map: dict[int, dict] = {}

        for part in parts:
            if "id" in part and part["id"]:
                merged["id"] = part["id"]
            if "created" in part and part["created"]:
                merged["created"] = part["created"]
            if "model" in part and part["model"]:
                merged["model"] = part["model"]
            if "usage" in part and part["usage"]:
                merged["usage"] = part["usage"]

            choices = part.get("choices", [])
            for choice in choices:
                idx = choice.get("index", 0)
                if idx not in choices_map:
                    choices_map[idx] = {
                        "index": idx,
                        "message": {"role": "assistant", "content": "", "tool_calls": []},
                        "finish_reason": "stop",
                    }

                delta = choice.get("delta", {})
                if delta:
                    if "content" in delta and delta["content"]:
                        choices_map[idx]["message"]["content"] += delta["content"]
                    if "role" in delta:
                        choices_map[idx]["message"]["role"] = delta["role"]

                    tool_calls_delta = delta.get("tool_calls", [])
                    for tc in tool_calls_delta:
                        if not isinstance(tc, dict):
                            continue
                        tc_index = tc.get("index", 0)
                        existing_tcs = choices_map[idx]["message"]["tool_calls"]
                        while len(existing_tcs) <= tc_index:
                            existing_tcs.append({"id": "", "function": {"name": "", "arguments": ""}, "type": "function"})
                        if "id" in tc and tc.get("id"):
                            existing_tcs[tc_index]["id"] = tc["id"]
                        tc_func = tc.get("function")
                        if isinstance(tc_func, dict):
                            if "name" in tc_func and tc_func.get("name"):
                                existing_tcs[tc_index]["function"]["name"] = tc_func["name"]
                            if "arguments" in tc_func:
                                existing_tcs[tc_index]["function"]["arguments"] += tc_func["arguments"]

                if "finish_reason" in choice and choice["finish_reason"]:
                    choices_map[idx]["finish_reason"] = choice["finish_reason"]

        merged["choices"] = list(choices_map.values())

        if not merged["id"]:
            merged["id"] = f"chatcmpl-{int(time.time())}"
        if not merged["created"]:
            merged["created"] = int(time.time())

        return merged

    def _convert_to_anthropic(self, openai_body: dict[str, Any]) -> dict[str, Any]:
        messages = openai_body.get("messages", [])

        system = None
        filtered_messages = []
        for msg in messages:
            if msg.get("role") == "system":
                system = msg.get("content")
            else:
                filtered_messages.append(msg)

        anthropic_body = {
            "model": openai_body.get("model"),
            "messages": filtered_messages,
            "max_tokens": openai_body.get("max_tokens", 4096),
        }

        if system:
            anthropic_body["system"] = system

        if "temperature" in openai_body:
            anthropic_body["temperature"] = openai_body["temperature"]

        if "top_p" in openai_body:
            anthropic_body["top_p"] = openai_body["top_p"]

        if "stream" in openai_body:
            anthropic_body["stream"] = openai_body["stream"]

        return anthropic_body

    def _extract_tokens(self, response_body: dict[str, Any]) -> Optional[dict[str, int]]:
        usage = response_body.get("usage", {})
        if usage:
            return {
                "prompt": usage.get("prompt_tokens", 0),
                "completion": usage.get("completion_tokens", 0),
                "total": usage.get("total_tokens", 0),
            }
        return None


_proxy: Optional[ProxyService] = None


def get_proxy() -> ProxyService:
    global _proxy
    if _proxy is None:
        _proxy = ProxyService()
    return _proxy