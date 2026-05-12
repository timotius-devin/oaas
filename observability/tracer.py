import time
from datetime import datetime, timezone
from typing import Any

from memory.database import SessionLocal
from memory.repository import complete_agent_run, complete_tool_call, create_agent_run, create_tool_call


def now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def start_agent_trace(decision_id: str, agent_name: str, input_data: dict | None = None) -> tuple[str, dict[str, Any], float]:
    db = SessionLocal()
    run = create_agent_run(db, decision_id, agent_name, input_data)
    db.close()
    entry: dict[str, Any] = {
        "step": agent_name,
        "status": "running",
        "started_at": now_iso(),
    }
    return run.id, entry, time.time()


def finish_agent_trace(run_id: str, entry: dict[str, Any], start_time: float, output_data: dict | None = None, error: str | None = None, token_input: int | None = None, token_output: int | None = None):
    duration_ms = int((time.time() - start_time) * 1000)
    status = "failed" if error else "completed"
    entry["status"] = status
    entry["duration_ms"] = duration_ms
    entry["completed_at"] = now_iso()
    entry["token_input"] = token_input or 0
    entry["token_output"] = token_output or 0
    entry["output"] = output_data
    if error:
        entry["error"] = error

    db = SessionLocal()
    complete_agent_run(db, run_id, output_data=output_data, error=error, duration_ms=duration_ms, token_input=token_input, token_output=token_output)
    db.close()
    return entry


def start_tool_trace(decision_id: str, tool_name: str, input_data: dict) -> tuple[str, dict[str, Any], float]:
    db = SessionLocal()
    call = create_tool_call(db, decision_id, tool_name, input_data)
    db.close()
    entry: dict[str, Any] = {
        "step": tool_name,
        "status": "running",
        "started_at": now_iso(),
    }
    return call.id, entry, time.time()


def finish_tool_trace(call_id: str, entry: dict[str, Any], start_time: float, output_data: dict | None = None, error: str | None = None):
    duration_ms = int((time.time() - start_time) * 1000)
    status = "failed" if error else "completed"
    entry["status"] = status
    entry["duration_ms"] = duration_ms
    entry["completed_at"] = now_iso()
    if error:
        entry["error"] = error

    db = SessionLocal()
    complete_tool_call(db, call_id, output_data=output_data, error=error, duration_ms=duration_ms)
    db.close()
    return entry
