import json
from datetime import datetime
from pathlib import Path
from typing import Any, Optional
import uuid

from app.config import get_config


class RequestLogger:
    def __init__(self):
        self._init_logger()

    def _init_logger(self) -> None:
        config = get_config()
        if not config.logging.enabled:
            return

        log_path = Path(config.logging.path)
        log_path.mkdir(parents=True, exist_ok=True)

    def _get_log_file(self) -> Path:
        config = get_config()
        date_str = datetime.now().strftime("%Y-%m-%d")
        return Path(config.logging.path) / f"requests-{date_str}.jsonl"

    def log_request(
        self,
        request_id: str,
        model: str,
        provider: str,
        request_body: dict[str, Any],
        response_status: int,
        response_body: Optional[dict[str, Any]] = None,
        latency_ms: float = 0,
        tokens: Optional[dict[str, int]] = None,
        error: Optional[str] = None,
        stats: Optional[dict[str, Any]] = None,
        settings: Optional[dict[str, str]] = None,
        request_headers: Optional[str] = None,
        response_headers: Optional[str] = None,
    ) -> None:
        config = get_config()
        if not config.logging.enabled:
            return

        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "request_id": request_id,
            "model": model,
            "provider": provider,
            "request": {
                "messages": request_body.get("messages", []),
                "temperature": request_body.get("temperature"),
                "max_tokens": request_body.get("max_tokens"),
                "stream": request_body.get("stream", False),
            },
            "response_status": response_status,
            "latency_ms": round(latency_ms, 2),
        }

        if response_body:
            log_entry["response"] = response_body

        if tokens:
            log_entry["tokens"] = tokens

        if error:
            log_entry["error"] = error

        if stats:
            log_entry["stats"] = stats

        if settings:
            if settings.get("log_request_headers") == "true" and request_headers:
                log_entry["request_headers"] = request_headers
            if settings.get("log_request_body") != "false":
                log_entry["request"] = request_body
            if settings.get("log_response_headers") == "true" and response_headers:
                log_entry["response_headers"] = response_headers
            if settings.get("log_response_body") != "false":
                log_entry["response"] = response_body

        self._write_log(log_entry)

    def log_streaming_chunk(
        self,
        request_id: str,
        chunk: str,
    ) -> None:
        config = get_config()
        if not config.logging.enabled:
            return

        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "request_id": request_id,
            "event": "stream_chunk",
            "chunk": chunk,
        }

        self._write_log(log_entry)

    def _write_log(self, entry: dict[str, Any]) -> None:
        log_file = self._get_log_file()
        with open(log_file, "a", encoding="utf-8") as f:
            f.write(json.dumps(entry, ensure_ascii=False) + "\n")


_logger: Optional[RequestLogger] = None


def get_logger() -> RequestLogger:
    global _logger
    if _logger is None:
        _logger = RequestLogger()
    return _logger


def generate_request_id() -> str:
    return str(uuid.uuid4())[:8]