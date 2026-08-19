import time
import uuid

from fastapi import APIRouter, HTTPException, Request
from fastapi.responses import StreamingResponse

from app.models import get_registry
from app.schemas.openai import (
    ChatCompletionRequest,
    ChatCompletionResponse,
    ErrorResponse,
    ModelInfo,
    ModelListResponse,
)
from app.services.proxy import get_proxy

router = APIRouter(prefix="/v1")


def _extract_session_info(request: Request, body: dict) -> tuple[str, str]:
    session_id = (
        request.headers.get("X-Session-Id")
        or request.headers.get("x-session-id")
        or body.get("cache_salt")
        or str(uuid.uuid4())[:8]
    )
    parent_session_id = (
        request.headers.get("x-parent-session-id")
        or None
    )
    return session_id, parent_session_id


@router.get("/models", response_model=ModelListResponse)
async def list_models():
    registry = get_registry()
    models = registry.list_models()

    return ModelListResponse(
        data=[
            ModelInfo(
                id=m.name,
                created=int(time.time()),
                owned_by=m.provider,
            )
            for m in models
        ]
    )


@router.post("/chat/completions")
async def chat_completions(request: Request):
    body = await request.json()
    chat_request = ChatCompletionRequest(**body)

    registry = get_registry()
    model = registry.get_model(chat_request.model)

    if not model:
        raise HTTPException(
            status_code=404,
            detail=f"Model '{chat_request.model}' not found",
        )

    proxy = get_proxy()
    request_body = chat_request.model_dump(exclude_none=True)
    if "max_tokens" not in request_body:
        request_body["max_tokens"] = 4096
    session_id, parent_session_id = _extract_session_info(request, body)
    client_headers = {k: v for k, v in request.headers.items()}

    if chat_request.stream:
        return StreamingResponse(
            proxy.forward_streaming_request(model, request_body, session_id, parent_session_id, client_headers),
            media_type="text/event-stream",
        )

    status, response, latency = await proxy.forward_request(
        model, request_body, session_id, parent_session_id, client_headers,
    )

    if status >= 400:
        raise HTTPException(
            status_code=status,
            detail=response.get("error", {}).get("message", "Unknown error"),
        )

    return response


@router.post("/completions")
async def completions(request: Request):
    body = await request.json()
    registry = get_registry()

    model_name = body.get("model")
    if not model_name:
        raise HTTPException(status_code=400, detail="Model is required")

    model = registry.get_model(model_name)
    if not model:
        raise HTTPException(
            status_code=404,
            detail=f"Model '{model_name}' not found",
        )

    proxy = get_proxy()

    messages = []
    if "prompt" in body:
        prompt = body["prompt"]
        if isinstance(prompt, str):
            messages = [{"role": "user", "content": prompt}]
        elif isinstance(prompt, list):
            messages = [{"role": "user", "content": " ".join(prompt)}]

    chat_body = {
        "model": model_name,
        "messages": messages,
        "stream": body.get("stream", False),
        "max_tokens": body.get("max_tokens") if body.get("max_tokens") is not None else 4096,
    }
    if body.get("temperature") is not None:
        chat_body["temperature"] = body["temperature"]

    session_id, parent_session_id = _extract_session_info(request, body)
    client_headers = {k: v for k, v in request.headers.items()}

    if body.get("stream"):
        return StreamingResponse(
            proxy.forward_streaming_request(model, chat_body, session_id, parent_session_id, client_headers),
            media_type="text/event-stream",
        )

    status, response, latency = await proxy.forward_request(
        model, chat_body, session_id, parent_session_id, client_headers
    )

    if status >= 400:
        raise HTTPException(
            status_code=status,
            detail=response.get("error", {}).get("message", "Unknown error"),
        )

    return response