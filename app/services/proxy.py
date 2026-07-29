import json
import time
from typing import Any, AsyncGenerator, Optional

import httpx

from app.models import RegisteredModel
from app.services.logger import RequestLogger, generate_request_id, get_logger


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
    ) -> tuple[int, dict[str, Any], float]:
        request_id = generate_request_id()
        start_time = time.time()
        
        client = await self._get_client()
        
        url = f"{model.base_url.rstrip('/')}/chat/completions"
        
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {model.api_key}",
        }
        
        if model.provider == "anthropic":
            headers["anthropic-version"] = "2023-06-01"
            url = f"{model.base_url.rstrip('/')}/messages"
            request_body = self._convert_to_anthropic(request_body)
        
        try:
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
            
            self._logger.log_request(
                request_id=request_id,
                model=model.name,
                provider=model.provider,
                request_body=request_body,
                response_status=response.status_code,
                response_body=response_body,
                latency_ms=latency_ms,
                tokens=self._extract_tokens(response_body),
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
    ) -> AsyncGenerator[str, None]:
        request_id = generate_request_id()
        start_time = time.time()
        
        client = await self._get_client()
        
        url = f"{model.base_url.rstrip('/')}/chat/completions"
        
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {model.api_key}",
        }
        
        if model.provider == "anthropic":
            headers["anthropic-version"] = "2023-06-01"
            url = f"{model.base_url.rstrip('/')}/messages"
            request_body = self._convert_to_anthropic(request_body)
            request_body["stream"] = True
        
        request_body["stream"] = True
        
        full_response = ""
        tokens_info = {}
        
        try:
            async with client.stream(
                "POST",
                url,
                json=request_body,
                headers=headers,
            ) as response:
                async for line in response.aiter_lines():
                    if line.startswith("data: "):
                        data = line[6:]
                        if data == "[DONE]":
                            yield "data: [DONE]\n\n"
                            break
                        try:
                            chunk_data = json.loads(data)
                            full_response += data
                            yield f"data: {data}\n\n"
                        except json.JSONDecodeError:
                            continue
                    elif line:
                        yield f"{line}\n"
            
            latency_ms = (time.time() - start_time) * 1000
            
            self._logger.log_request(
                request_id=request_id,
                model=model.name,
                provider=model.provider,
                request_body=request_body,
                response_status=200,
                response_body={"streamed": True, "chunks_count": len(full_response.split("data: "))},
                latency_ms=latency_ms,
                tokens=tokens_info,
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