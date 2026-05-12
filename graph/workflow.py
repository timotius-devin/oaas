import os
import uuid
from datetime import datetime, timezone

from langgraph.checkpoint.memory import MemorySaver
from langgraph.graph import END, StateGraph

from agents.emotional import emotional_node
from agents.existential import existential_node
from agents.future_regret import future_regret_node
from agents.planner import planner_node
from agents.practical_adult import practical_adult_node
from agents.social_battery import social_battery_node
from agents.willingness_to_spend import willingness_to_spend_node
from agents.debate import debate_node
from agents.reflection import reflection_node
from agents.verdict import verdict_node
from observability.tracer import (
    finish_agent_trace,
    finish_tool_trace,
    now_iso,
    start_agent_trace,
    start_tool_trace,
)
from memory.database import SessionLocal
from memory.repository import save_final_result, update_decision_status
from schemas.state import OverthinkState
from tools.google_calendar import get_calendar_density, get_upcoming_commitments_summary
from tools.memory_tools import retrieve_similar_decisions
from tools.weather import get_current_weather, get_weather_decision_context

MAX_GRAPH_STEPS = int(os.getenv("MAX_GRAPH_STEPS", "20"))


def _ensure_decision_id(state: OverthinkState) -> dict:
    if not state.get("decision_id"):
        return {"decision_id": str(uuid.uuid4())}
    return {}


def _planner(state: OverthinkState) -> dict:
    result = planner_node(state)
    planner_output = result.get("planner_output", {})
    return {
        **result,
        "categories": planner_output.get("categories", []),
        "agents_to_run": planner_output.get("agents_to_run", []),
        "tools_to_call": planner_output.get("tools_to_call", []),
        "planner_rationale": planner_output.get("rationale", ""),
    }


def _load_memory_context(state: OverthinkState) -> dict:
    decision_id = state.get("decision_id", "unknown")

    run_id, trace_entry, start_time = start_agent_trace(decision_id, "memory_tool")
    error = None
    output_data = None

    try:
        result = retrieve_similar_decisions(state.get("decision_text", ""))
        output_data = result
    except Exception as e:
        error = str(e)
        output_data = {"similar_decisions": [], "patterns": []}

    trace_entry = finish_tool_trace(
        run_id, trace_entry, start_time,
        output_data=output_data, error=error,
    )

    return {
        "memory_context": output_data or {},
        "trace": state.get("trace", []) + [trace_entry],
        "errors": state.get("errors", []) + ([{"step": "memory_tool", "error": error}] if error else []),
    }


def _call_calendar_tool(state: OverthinkState) -> dict:
    decision_id = state.get("decision_id", "unknown")

    run_id, trace_entry, start_time = start_tool_trace(decision_id, "calendar_tool", {"action": "fetch_calendar"})
    error = None
    output_data = None

    try:
        density = get_calendar_density(days=3)
        commitments = get_upcoming_commitments_summary(days=3)
        output_data = {**density, **commitments}
    except Exception as e:
        error = str(e)
        output_data = {"error": str(e)}

    trace_entry = finish_tool_trace(
        run_id, trace_entry, start_time,
        output_data=output_data, error=error,
    )

    return {
        "calendar_context": output_data or {},
        "trace": state.get("trace", []) + [trace_entry],
        "errors": state.get("errors", []) + ([{"step": "calendar_tool", "error": error}] if error else []),
    }


def _call_weather_tool(state: OverthinkState) -> dict:
    decision_id = state.get("decision_id", "unknown")

    run_id, trace_entry, start_time = start_tool_trace(decision_id, "weather_tool", {"action": "fetch_weather"})
    error = None
    output_data = None

    try:
        current = get_current_weather()
        context = get_weather_decision_context("going_out")
        output_data = {**current, **context}
    except Exception as e:
        error = str(e)
        output_data = {"error": str(e)}

    trace_entry = finish_tool_trace(
        run_id, trace_entry, start_time,
        output_data=output_data, error=error,
    )

    return {
        "weather_context": output_data or {},
        "trace": state.get("trace", []) + [trace_entry],
        "errors": state.get("errors", []) + ([{"step": "weather_tool", "error": error}] if error else []),
    }


def _emotional(state: OverthinkState) -> dict:
    return emotional_node(state)


def _social_battery(state: OverthinkState) -> dict:
    return social_battery_node(state)


def _willingness_to_spend(state: OverthinkState) -> dict:
    return willingness_to_spend_node(state)


def _future_regret(state: OverthinkState) -> dict:
    return future_regret_node(state)


def _existential(state: OverthinkState) -> dict:
    return existential_node(state)


def _practical_adult(state: OverthinkState) -> dict:
    return practical_adult_node(state)


def _debate(state: OverthinkState) -> dict:
    return debate_node(state)


def _reflection(state: OverthinkState) -> dict:
    return reflection_node(state)


def _verdict(state: OverthinkState) -> dict:
    result = verdict_node(state)
    verdict = result.get("verdict_output", {})
    return {
        **result,
        "final_output": verdict,
    }


def _save_decision(state: OverthinkState) -> dict:
    decision_id = state.get("decision_id", "unknown")
    final_output = state.get("final_output", {})

    db = SessionLocal()
    try:
        update_decision_status(db, decision_id, "analysed")
        save_final_result(db, decision_id, final_output)
    finally:
        db.close()

    return {
        "trace": state.get("trace", []) + [{"step": "save_decision", "status": "completed", "completed_at": now_iso()}],
    }


def _route_tools(state: OverthinkState) -> list[str]:
    tools = state.get("tools_to_call", [])
    nodes = []
    if "calendar" in tools:
        nodes.append("call_calendar_tool")
    if "weather" in tools:
        nodes.append("call_weather_tool")
    nodes.append("load_memory_context")
    return nodes


def _route_agents(state: OverthinkState) -> list[str]:
    agents = state.get("agents_to_run", [])
    node_map = {
        "emotional": "emotional_agent",
        "social_battery": "social_battery_agent",
        "willingness_to_spend": "willingness_to_spend_agent",
        "future_regret": "future_regret_agent",
        "existential": "existential_agent",
        "practical_adult": "practical_adult_agent",
    }
    nodes = []
    for agent in agents:
        node = node_map.get(agent)
        if node:
            nodes.append(node)
    return nodes


def create_graph() -> StateGraph:
    workflow = StateGraph(OverthinkState)

    workflow.add_node("ensure_decision_id", _ensure_decision_id)
    workflow.add_node("planner", _planner)
    workflow.add_node("load_memory_context", _load_memory_context)
    workflow.add_node("call_calendar_tool", _call_calendar_tool)
    workflow.add_node("call_weather_tool", _call_weather_tool)
    workflow.add_node("emotional_agent", _emotional)
    workflow.add_node("social_battery_agent", _social_battery)
    workflow.add_node("willingness_to_spend_agent", _willingness_to_spend)
    workflow.add_node("future_regret_agent", _future_regret)
    workflow.add_node("existential_agent", _existential)
    workflow.add_node("practical_adult_agent", _practical_adult)
    workflow.add_node("debate_agent", _debate)
    workflow.add_node("reflection_agent", _reflection)
    workflow.add_node("verdict_agent", _verdict)
    workflow.add_node("save_decision", _save_decision)

    workflow.set_entry_point("ensure_decision_id")
    workflow.add_edge("ensure_decision_id", "planner")

    workflow.add_conditional_edges(
        "planner",
        _route_after_planner,
        {
            "call_tools": "call_tools",
            "load_memory_context": "load_memory_context",
            "agents": "agents",
            "debate": "debate_agent",
        },
    )

    workflow.add_node("call_tools", _run_tools_sequential)
    workflow.add_edge("call_tools", "load_memory_context")
    workflow.add_edge("load_memory_context", "agents")

    workflow.add_node("agents", _run_agents_sequential)
    workflow.add_edge("agents", "debate_agent")

    workflow.add_edge("debate_agent", "reflection_agent")
    workflow.add_edge("reflection_agent", "verdict_agent")
    workflow.add_edge("verdict_agent", "save_decision")
    workflow.add_edge("save_decision", END)

    memory = MemorySaver()
    return workflow.compile(checkpointer=memory)


def _route_after_planner(state: OverthinkState) -> str:
    tools = state.get("tools_to_call", [])
    if tools and any(t in tools for t in ["calendar", "weather"]):
        return "call_tools"
    return "load_memory_context"


def _run_tools_sequential(state: OverthinkState) -> dict:
    new_state: dict = {}
    tools = state.get("tools_to_call", [])
    trace = state.get("trace", [])
    errors = state.get("errors", [])

    if "calendar" in tools:
        update = _call_calendar_tool(state)
        state = {**state, **update}
        if "calendar_context" in update:
            new_state["calendar_context"] = update["calendar_context"]
        trace = update.get("trace", trace)
        errors = update.get("errors", errors)
        state["trace"] = trace
        state["errors"] = errors

    if "weather" in tools:
        update = _call_weather_tool(state)
        state = {**state, **update}
        if "weather_context" in update:
            new_state["weather_context"] = update["weather_context"]
        trace = update.get("trace", trace)
        errors = update.get("errors", errors)
        state["trace"] = trace
        state["errors"] = errors

    return {**new_state, "trace": trace, "errors": errors}


def _run_agents_sequential(state: OverthinkState) -> dict:
    new_state: dict = {}
    agents = state.get("agents_to_run", [])
    trace = state.get("trace", [])
    errors = state.get("errors", [])

    agent_nodes = {
        "emotional": _emotional,
        "social_battery": _social_battery,
        "willingness_to_spend": _willingness_to_spend,
        "future_regret": _future_regret,
        "existential": _existential,
        "practical_adult": _practical_adult,
    }

    for agent_name in agents:
        node = agent_nodes.get(agent_name)
        if not node:
            continue
        update = node(state)
        output_key = f"{agent_name}_output"
        if output_key in update:
            new_state[output_key] = update[output_key]
            state[output_key] = update[output_key]
        trace = update.get("trace", trace)
        errors = update.get("errors", errors)
        state["trace"] = trace
        state["errors"] = errors

    return {**new_state, "trace": trace, "errors": errors}


def run_decision(state: OverthinkState) -> OverthinkState:
    graph = create_graph()
    result = graph.invoke(state, config={"recursion_limit": MAX_GRAPH_STEPS, "configurable": {"thread_id": state.get("decision_id") or str(uuid.uuid4())}})
    return result
