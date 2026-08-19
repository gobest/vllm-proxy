import json
import os
from datetime import datetime
from pathlib import Path
from typing import Any, Optional

import aiosqlite

DB_PATH = Path(os.environ.get("VLLM_PROXY_DB", str(Path.cwd() / "logs" / "vllm_proxy.db")))


class Database:
    def __init__(self):
        self._db: Optional[aiosqlite.Connection] = None

    async def _get_db(self) -> aiosqlite.Connection:
        if self._db is None:
            DB_PATH.parent.mkdir(parents=True, exist_ok=True)
            self._db = await aiosqlite.connect(str(DB_PATH))
            self._db.row_factory = aiosqlite.Row
            await self._db.execute("PRAGMA journal_mode=WAL")
            await self._db.execute("PRAGMA foreign_keys=ON")
        return self._db

    async def init(self) -> None:
        db = await self._get_db()
        await db.executescript("""
            CREATE TABLE IF NOT EXISTS agents (
                id TEXT PRIMARY KEY,
                parent_id TEXT,
                name TEXT DEFAULT '',
                model TEXT,
                provider TEXT,
                created_at TEXT,
                updated_at TEXT,
                turn_count INTEGER DEFAULT 0,
                FOREIGN KEY (parent_id) REFERENCES agents(id)
            );

            CREATE TABLE IF NOT EXISTS turns (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                session_id TEXT REFERENCES agents(id),
                turn_index INTEGER,
                request_id TEXT,
                model TEXT,
                provider TEXT,
                timestamp TEXT,

                system_prompt_length INTEGER,
                system_prompt_tokens INTEGER,
                tools_count INTEGER,
                tools_length INTEGER,
                tools_tokens INTEGER,
                user_input_tokens INTEGER,
                model_output_tokens INTEGER,
                input_tokens INTEGER,
                output_tokens INTEGER,
                total_tokens INTEGER,
                cache_hit_tokens INTEGER,
                ttft_ms REAL,
                total_latency_ms REAL,
                tool_calls_count INTEGER,
                tool_calls_length INTEGER,
                tool_calls_tokens INTEGER,

                request_headers TEXT,
                request_body TEXT,
                response_headers TEXT,
                response_body TEXT,
                response_status INTEGER DEFAULT 0
            );

            CREATE TABLE IF NOT EXISTS settings (
                key TEXT PRIMARY KEY,
                value TEXT NOT NULL
            );

            CREATE INDEX IF NOT EXISTS idx_turns_session ON turns(session_id);
            CREATE INDEX IF NOT EXISTS idx_turns_timestamp ON turns(timestamp);
            CREATE INDEX IF NOT EXISTS idx_turns_model ON turns(model);
        """)
        await db.commit()

        try:
            await db.execute("ALTER TABLE turns ADD COLUMN response_status INTEGER DEFAULT 0")
            await db.commit()
        except Exception:
            pass

        await db.execute(
            "INSERT OR IGNORE INTO settings (key, value) VALUES (?, ?)",
            ("log_request_headers", "false"),
        )
        await db.execute(
            "INSERT OR IGNORE INTO settings (key, value) VALUES (?, ?)",
            ("log_request_body", "true"),
        )
        await db.execute(
            "INSERT OR IGNORE INTO settings (key, value) VALUES (?, ?)",
            ("log_response_headers", "true"),
        )
        await db.execute(
            "INSERT OR IGNORE INTO settings (key, value) VALUES (?, ?)",
            ("log_response_body", "true"),
        )
        await db.commit()

    async def close(self) -> None:
        if self._db:
            await self._db.close()
            self._db = None

    async def get_settings(self) -> dict[str, str]:
        db = await self._get_db()
        cursor = await db.execute("SELECT key, value FROM settings")
        rows = await cursor.fetchall()
        return {row["key"]: row["value"] for row in rows}

    async def update_settings(self, settings: dict[str, str]) -> None:
        db = await self._get_db()
        for key, value in settings.items():
            await db.execute(
                "INSERT OR REPLACE INTO settings (key, value) VALUES (?, ?)",
                (key, value),
            )
        await db.commit()

    async def upsert_agent(
        self,
        agent_id: str,
        parent_id: Optional[str],
        name: str,
        model: str,
        provider: str,
    ) -> None:
        db = await self._get_db()
        now = datetime.now().isoformat()
        existing = await db.execute(
            "SELECT id, name FROM agents WHERE id = ?", (agent_id,)
        )
        row = await existing.fetchone()
        if row:
            existing_name = row["name"]
            new_name = name if (name and not existing_name) else existing_name
            await db.execute(
                "UPDATE agents SET parent_id = COALESCE(?, parent_id), name = ?, model = ?, provider = ?, updated_at = ? WHERE id = ?",
                (parent_id, new_name, model, provider, now, agent_id),
            )
        else:
            await db.execute(
                "INSERT INTO agents (id, parent_id, name, model, provider, created_at, updated_at) VALUES (?, ?, ?, ?, ?, ?, ?)",
                (agent_id, parent_id, name, model, provider, now, now),
            )
        await db.commit()

    async def increment_turn_count(self, agent_id: str) -> int:
        db = await self._get_db()
        await db.execute(
            "UPDATE agents SET turn_count = turn_count + 1, updated_at = ? WHERE id = ?",
            (datetime.now().isoformat(), agent_id),
        )
        cursor = await db.execute("SELECT turn_count FROM agents WHERE id = ?", (agent_id,))
        row = await cursor.fetchone()
        await db.commit()
        return row["turn_count"] if row else 0

    async def insert_turn(self, stats: dict[str, Any]) -> int:
        db = await self._get_db()
        cursor = await db.execute(
            """INSERT INTO turns (
                session_id, turn_index, request_id, model, provider, timestamp,
                system_prompt_length, system_prompt_tokens,
                tools_count, tools_length, tools_tokens,
                user_input_tokens, model_output_tokens,
                input_tokens, output_tokens, total_tokens,
                cache_hit_tokens, ttft_ms, total_latency_ms,
                tool_calls_count, tool_calls_length, tool_calls_tokens,
                request_headers, request_body, response_headers, response_body,
                response_status
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
            (
                stats["session_id"],
                stats.get("turn_index", 0),
                stats.get("request_id", ""),
                stats.get("model", ""),
                stats.get("provider", ""),
                stats.get("timestamp", datetime.now().isoformat()),
                stats["system_prompt"]["text_length"],
                stats["system_prompt"]["estimated_tokens"],
                stats["tools"]["count"],
                stats["tools"]["text_length"],
                stats["tools"]["estimated_tokens"],
                stats["user_input"]["estimated_tokens"],
                stats["model_output"]["completion_tokens"],
                stats["total"]["input_tokens"],
                stats["total"]["output_tokens"],
                stats["total"]["total_tokens"],
                stats["cache_hit_tokens"],
                stats["ttft_ms"],
                stats["total_latency_ms"],
                stats["tool_calls"]["count"],
                stats["tool_calls"]["text_length"],
                stats["tool_calls"]["estimated_tokens"],
                stats.get("request_headers"),
                stats.get("request_body"),
                stats.get("response_headers"),
                stats.get("response_body"),
                stats.get("response_status", 0),
            ),
        )
        await db.commit()
        return cursor.lastrowid

    async def get_agents(self) -> list[dict]:
        db = await self._get_db()
        cursor = await db.execute(
            "SELECT * FROM agents ORDER BY created_at DESC"
        )
        rows = await cursor.fetchall()
        return [dict(row) for row in rows]

    async def get_agents_in_date_range(self, start: str, end: str) -> list[dict]:
        db = await self._get_db()
        cursor = await db.execute(
            """SELECT DISTINCT a.* FROM agents a
            INNER JOIN turns t ON t.session_id = a.id
            WHERE t.timestamp BETWEEN ? AND ?
            ORDER BY a.created_at DESC""",
            (start, end + "T23:59:59"),
        )
        rows = await cursor.fetchall()
        return [dict(row) for row in rows]

    async def get_agent(self, agent_id: str) -> Optional[dict]:
        db = await self._get_db()
        cursor = await db.execute("SELECT * FROM agents WHERE id = ?", (agent_id,))
        row = await cursor.fetchone()
        return dict(row) if row else None

    async def update_agent(self, agent_id: str, data: dict) -> None:
        db = await self._get_db()
        updates = []
        params = []
        for key in ("name", "model", "provider"):
            if key in data:
                updates.append(f"{key} = ?")
                params.append(data[key])
        if updates:
            params.append(datetime.now().isoformat())
            params.append(agent_id)
            await db.execute(
                f"UPDATE agents SET {', '.join(updates)}, updated_at = ? WHERE id = ?",
                params,
            )
            await db.commit()

    async def get_agent_turns(self, agent_id: str) -> list[dict]:
        db = await self._get_db()
        cursor = await db.execute(
            "SELECT * FROM turns WHERE session_id = ? ORDER BY turn_index",
            (agent_id,),
        )
        rows = await cursor.fetchall()
        return [dict(row) for row in rows]

    async def get_turn_raw(self, turn_id: int) -> Optional[dict]:
        db = await self._get_db()
        cursor = await db.execute(
            "SELECT id, request_headers, request_body, response_headers, response_body FROM turns WHERE id = ?",
            (turn_id,),
        )
        row = await cursor.fetchone()
        return dict(row) if row else None

    async def get_daily_stats(self, start: str, end: str) -> dict[str, Any]:
        db = await self._get_db()
        cursor = await db.execute(
            """SELECT
                DATE(timestamp) as date,
                model,
                COUNT(DISTINCT session_id) as session_count,
                COUNT(*) as request_count,
                SUM(input_tokens) as total_input_tokens,
                SUM(output_tokens) as total_output_tokens,
                SUM(total_tokens) as total_tokens_sum,
                AVG(ttft_ms) as ttft_avg_ms,
                MAX(ttft_ms) as ttft_max_ms,
                MIN(ttft_ms) as ttft_min_ms
            FROM turns
            WHERE timestamp BETWEEN ? AND ?
            GROUP BY DATE(timestamp), model
            ORDER BY date, model""",
            (start, end + "T23:59:59"),
        )
        daily_rows = await cursor.fetchall()

        cursor2 = await db.execute(
            """SELECT
                COUNT(DISTINCT session_id) as total_session_count,
                COUNT(*) as total_request_count,
                SUM(input_tokens) as total_input_tokens,
                SUM(output_tokens) as total_output_tokens,
                SUM(total_tokens) as total_tokens_sum,
                AVG(ttft_ms) as ttft_avg_ms,
                MAX(ttft_ms) as ttft_max_ms,
                MIN(ttft_ms) as ttft_min_ms
            FROM turns
            WHERE timestamp BETWEEN ? AND ?""",
            (start, end + "T23:59:59"),
        )
        summary_row = await cursor2.fetchone()

        daily = {}
        for row in daily_rows:
            date = row["date"]
            if date not in daily:
                daily[date] = {"date": date, "models": {}}
            daily[date]["models"][row["model"]] = {
                "session_count": row["session_count"],
                "request_count": row["request_count"],
                "input_tokens": row["total_input_tokens"] or 0,
                "output_tokens": row["total_output_tokens"] or 0,
                "total_tokens": row["total_tokens_sum"] or 0,
                "ttft_avg_ms": round(row["ttft_avg_ms"], 2) if row["ttft_avg_ms"] else 0,
                "ttft_max_ms": round(row["ttft_max_ms"], 2) if row["ttft_max_ms"] else 0,
                "ttft_min_ms": round(row["ttft_min_ms"], 2) if row["ttft_min_ms"] else 0,
            }

        summary = {
            "total_session_count": summary_row["total_session_count"] or 0,
            "total_request_count": summary_row["total_request_count"] or 0,
            "total_input_tokens": summary_row["total_input_tokens"] or 0,
            "total_output_tokens": summary_row["total_output_tokens"] or 0,
            "total_tokens": summary_row["total_tokens_sum"] or 0,
            "ttft_avg_ms": round(summary_row["ttft_avg_ms"], 2) if summary_row["ttft_avg_ms"] else 0,
            "ttft_max_ms": round(summary_row["ttft_max_ms"], 2) if summary_row["ttft_max_ms"] else 0,
            "ttft_min_ms": round(summary_row["ttft_min_ms"], 2) if summary_row["ttft_min_ms"] else 0,
        }

        return {
            "start": start,
            "end": end,
            "daily": list(daily.values()),
            "summary": summary,
        }

    async def get_agent_tree(self, agent_id: str) -> list[dict]:
        db = await self._get_db()
        agents = await self.get_agents()
        agent_map = {a["id"]: a for a in agents}

        def build_tree(root_id: str) -> list[dict]:
            children = [a for a in agents if a.get("parent_id") == root_id]
            result = []
            for child in children:
                node = dict(child)
                node["children"] = build_tree(child["id"])
                node["display_name"] = child["name"] if child["name"] else child["id"]
                result.append(node)
            return result

        return build_tree(agent_id)


_db: Optional[Database] = None


def get_database() -> Database:
    global _db
    if _db is None:
        _db = Database()
    return _db