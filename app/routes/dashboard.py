from datetime import date, timedelta
from pathlib import Path
from typing import Optional

from fastapi import APIRouter, HTTPException, Query, Request
from fastapi.responses import HTMLResponse

from app.services.database import get_database

router = APIRouter()

TEMPLATES_DIR = Path(__file__).parent.parent / "templates"


def _read_template(name: str) -> str:
    path = TEMPLATES_DIR / name
    if path.exists():
        return path.read_text(encoding="utf-8")
    return ""


@router.get("/dashboard", response_class=HTMLResponse)
async def dashboard_page():
    return HTMLResponse(_read_template("dashboard.html"))


@router.get("/dashboard/settings", response_class=HTMLResponse)
async def settings_page():
    return HTMLResponse(_read_template("settings.html"))


@router.get("/dashboard/{session_id}", response_class=HTMLResponse)
async def session_detail_page(session_id: str):
    return HTMLResponse(_read_template("session_detail.html"))


@router.get("/api/settings")
async def get_settings():
    db = get_database()
    return await db.get_settings()


@router.put("/api/settings")
async def update_settings(request: Request):
    body = await request.json()
    db = get_database()
    await db.update_settings(body)
    return await db.get_settings()


@router.get("/api/agents")
async def list_agents():
    db = get_database()
    agents = await db.get_agents()
    return [
        {
            "id": a["id"],
            "parent_id": a.get("parent_id"),
            "name": a.get("name", ""),
            "display_name": a["name"] if a.get("name") else a["id"],
            "model": a.get("model", ""),
            "provider": a.get("provider", ""),
            "created_at": a.get("created_at", ""),
            "updated_at": a.get("updated_at", ""),
            "turn_count": a.get("turn_count", 0),
        }
        for a in agents
    ]


@router.get("/api/agents/{agent_id}")
async def get_agent(agent_id: str):
    db = get_database()
    agent = await db.get_agent(agent_id)
    if not agent:
        raise HTTPException(status_code=404, detail="Agent not found")
    children = await db.get_agent_tree(agent_id)
    return {
        "id": agent["id"],
        "parent_id": agent.get("parent_id"),
        "name": agent.get("name", ""),
        "display_name": agent["name"] if agent.get("name") else agent["id"],
        "model": agent.get("model", ""),
        "provider": agent.get("provider", ""),
        "created_at": agent.get("created_at", ""),
        "updated_at": agent.get("updated_at", ""),
        "turn_count": agent.get("turn_count", 0),
        "children": children,
    }


@router.put("/api/agents/{agent_id}")
async def update_agent(agent_id: str, request: Request):
    body = await request.json()
    db = get_database()
    await db.update_agent(agent_id, body)
    agent = await db.get_agent(agent_id)
    if not agent:
        raise HTTPException(status_code=404, detail="Agent not found")
    return {
        "id": agent["id"],
        "name": agent.get("name", ""),
        "display_name": agent["name"] if agent.get("name") else agent["id"],
    }


@router.get("/api/agents/{agent_id}/turns")
async def get_agent_turns(agent_id: str):
    db = get_database()
    turns = await db.get_agent_turns(agent_id)
    return [dict(t) for t in turns]


@router.get("/api/stats/sessions")
async def get_sessions(
    start: str = Query(default=None),
    end: str = Query(default=None),
):
    db = get_database()
    if start and end:
        agents = await db.get_agents_in_date_range(start, end)
    else:
        agents = await db.get_agents()

    root_agents = [a for a in agents if not a.get("parent_id")]
    sessions = []

    for root in root_agents:
        tree = await db.get_agent_tree(root["id"])
        turns = await db.get_agent_turns(root["id"])
        total_tokens = sum(t.get("total_tokens", 0) for t in turns)
        total_input = sum(t.get("input_tokens", 0) for t in turns)
        total_output = sum(t.get("output_tokens", 0) for t in turns)

        sessions.append({
            "id": root["id"],
            "display_name": root["name"] if root.get("name") else root["id"],
            "model": root.get("model", ""),
            "provider": root.get("provider", ""),
            "created_at": root.get("created_at", ""),
            "updated_at": root.get("updated_at", ""),
            "turn_count": root.get("turn_count", 0),
            "total_input_tokens": total_input,
            "total_output_tokens": total_output,
            "total_tokens": total_tokens,
            "children": tree,
            "last_active": turns[-1].get("timestamp", "") if turns else "",
        })

    return sessions


@router.get("/api/stats/sessions/{session_id}")
async def get_session_detail(session_id: str):
    db = get_database()
    agent = await db.get_agent(session_id)
    if not agent:
        raise HTTPException(status_code=404, detail="Session not found")

    children = await db.get_agent_tree(session_id)
    turns = await db.get_agent_turns(session_id)

    turn_list = []
    for t in turns:
        turn_list.append({
            "id": t["id"],
            "turn_index": t["turn_index"],
            "request_id": t["request_id"],
            "model": t["model"],
            "provider": t["provider"],
            "timestamp": t["timestamp"],
            "system_prompt": {
                "text_length": t["system_prompt_length"],
                "estimated_tokens": t["system_prompt_tokens"],
            },
            "tools": {
                "count": t["tools_count"],
                "text_length": t["tools_length"],
                "estimated_tokens": t["tools_tokens"],
            },
            "user_input": {"estimated_tokens": t["user_input_tokens"]},
            "model_output": {"completion_tokens": t["model_output_tokens"]},
            "total": {
                "input_tokens": t["input_tokens"],
                "output_tokens": t["output_tokens"],
                "total_tokens": t["total_tokens"],
            },
            "cache_hit_tokens": t["cache_hit_tokens"],
            "ttft_ms": t["ttft_ms"],
            "total_latency_ms": t["total_latency_ms"],
            "tool_calls": {
                "count": t["tool_calls_count"],
                "text_length": t["tool_calls_length"],
                "estimated_tokens": t["tool_calls_tokens"],
            },
            "has_request_headers": t["request_headers"] is not None,
            "has_request_body": t["request_body"] is not None,
            "has_response_headers": t["response_headers"] is not None,
            "has_response_body": t["response_body"] is not None,
            "response_status": t["response_status"] if "response_status" in t.keys() else 0,
        })

    return {
        "id": agent["id"],
        "parent_id": agent.get("parent_id"),
        "name": agent.get("name", ""),
        "display_name": agent["name"] if agent.get("name") else agent["id"],
        "model": agent.get("model", ""),
        "provider": agent.get("provider", ""),
        "created_at": agent.get("created_at", ""),
        "updated_at": agent.get("updated_at", ""),
        "turn_count": agent.get("turn_count", 0),
        "children": children,
        "turns": turn_list,
    }


@router.get("/api/stats/turns/{turn_id}/raw")
async def get_turn_raw(turn_id: int):
    db = get_database()
    turn = await db.get_turn_raw(turn_id)
    if not turn:
        raise HTTPException(status_code=404, detail="Turn not found")
    return {
        "id": turn["id"],
        "request_headers": turn["request_headers"],
        "request_body": turn["request_body"],
        "response_headers": turn["response_headers"],
        "response_body": turn["response_body"],
    }


@router.get("/api/stats/daily")
async def get_daily_stats(
    start: str = Query(default=None),
    end: str = Query(default=None),
):
    if not start:
        start = (date.today() - timedelta(days=7)).isoformat()
    if not end:
        end = date.today().isoformat()

    db = get_database()
    return await db.get_daily_stats(start, end)