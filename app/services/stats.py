import hashlib
from typing import Any, Optional

import tiktoken


MODEL_ENCODING = {
    "gpt-4": "o200k_base",
    "gpt-4o": "o200k_base",
    "gpt-3.5-turbo": "cl100k_base",
    "claude": None,
}

DEFAULT_ENCODING = "cl100k_base"


class TokenEstimator:
    def __init__(self):
        self._encoders: dict[str, tiktoken.Encoding] = {}

    def _get_encoder(self, model: str) -> Optional[tiktoken.Encoding]:
        encoding_name = None
        for prefix, enc in MODEL_ENCODING.items():
            if model.startswith(prefix):
                encoding_name = enc
                break
        if encoding_name is None:
            encoding_name = DEFAULT_ENCODING

        if encoding_name not in self._encoders:
            self._encoders[encoding_name] = tiktoken.get_encoding(encoding_name)
        return self._encoders[encoding_name]

    def estimate_tokens(self, text: str, model: str) -> int:
        if not text:
            return 0
        encoder = self._get_encoder(model)
        if encoder is None:
            return max(1, len(text) // 4)
        try:
            return len(encoder.encode(text))
        except Exception:
            return max(1, len(text) // 4)

    def estimate_messages_tokens(self, messages: list[dict], model: str) -> dict[str, int]:
        result = {"system": 0, "user": 0, "assistant": 0, "tool": 0}
        for msg in messages:
            role = msg.get("role", "")
            content = msg.get("content", "")
            if isinstance(content, list):
                text = " ".join(
                    item.get("text", "") if isinstance(item, dict) else str(item)
                    for item in content
                )
            else:
                text = str(content) if content else ""
            if role in result:
                result[role] += self.estimate_tokens(text, model)
        return result


_estimator: Optional[TokenEstimator] = None


def get_estimator() -> TokenEstimator:
    global _estimator
    if _estimator is None:
        _estimator = TokenEstimator()
    return _estimator


def compute_turn_stats(
    request_body: dict[str, Any],
    response_body: dict[str, Any],
    model: str,
    latency_ms: float,
    ttft_ms: float,
    session_id: str,
) -> dict[str, Any]:
    estimator = get_estimator()
    messages = request_body.get("messages") or []
    tools = request_body.get("tools") or []
    usage = response_body.get("usage") or {}

    role_tokens = estimator.estimate_messages_tokens(messages, model)

    system_prompt_text = ""
    for msg in messages:
        if msg.get("role") == "system":
            content = msg.get("content", "")
            if isinstance(content, list):
                system_prompt_text += " ".join(
                    item.get("text", "") if isinstance(item, dict) else str(item)
                    for item in content
                )
            else:
                system_prompt_text += str(content) if content else ""

    tools_text = json_dumps_compact(tools) if tools else ""
    tools_count = len(tools)

    user_tokens = role_tokens.get("user", 0)
    last_user_text = ""
    for msg in reversed(messages):
        if msg.get("role") == "user":
            content = msg.get("content", "")
            if isinstance(content, list):
                last_user_text = " ".join(
                    item.get("text", "") if isinstance(item, dict) else str(item)
                    for item in content
                )
            else:
                last_user_text = str(content) if content else ""
            break

    input_tokens = usage.get("prompt_tokens", 0)
    output_tokens = usage.get("completion_tokens", 0)
    total_tokens = usage.get("total_tokens", 0)

    cache_read = usage.get("cache_read_input_tokens", 0) or usage.get("cache_creation_input_tokens", 0) or 0

    if total_tokens == 0 and input_tokens > 0 and output_tokens > 0:
        total_tokens = input_tokens + output_tokens

    model_output_tokens = output_tokens

    tool_calls = []
    choices = response_body.get("choices", [])
    for choice in choices:
        message = choice.get("message", {})
        tc = message.get("tool_calls", [])
        if tc:
            tool_calls.extend(tc)

    tool_calls_count = len(tool_calls)
    tool_calls_text = json_dumps_compact(tool_calls) if tool_calls else ""
    tool_calls_tokens = estimator.estimate_tokens(tool_calls_text, model) if tool_calls_text else 0

    return {
        "session_id": session_id,
        "model": model,
        "system_prompt": {
            "text_length": len(system_prompt_text),
            "estimated_tokens": estimator.estimate_tokens(system_prompt_text, model),
        },
        "tools": {
            "count": tools_count,
            "text_length": len(tools_text),
            "estimated_tokens": estimator.estimate_tokens(tools_text, model),
        },
        "user_input": {
            "text_length": len(last_user_text),
            "estimated_tokens": user_tokens,
        },
        "model_output": {
            "completion_tokens": model_output_tokens,
        },
        "total": {
            "input_tokens": input_tokens,
            "output_tokens": output_tokens,
            "total_tokens": total_tokens,
        },
        "cache_hit_tokens": cache_read,
        "ttft_ms": round(ttft_ms, 2),
        "total_latency_ms": round(latency_ms, 2),
        "tool_calls": {
            "count": tool_calls_count,
            "text_length": len(tool_calls_text),
            "estimated_tokens": tool_calls_tokens,
        },
    }


def json_dumps_compact(obj: Any) -> str:
    import json
    return json.dumps(obj, ensure_ascii=False, separators=(",", ":"))