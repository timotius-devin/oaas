import json
from pathlib import Path

from llm import get_llm_provider, load_prompt
from observability.tracer import finish_agent_trace, start_agent_trace
from schemas.state import OverthinkState

PROMPTS_DIR = Path(__file__).parent.parent / "prompts"


def run_agent(
    state: OverthinkState,
    agent_name: str,
    output_schema: type,
    prompt_name: str | None = None,
    extra_context: dict | None = None,
) -> dict:
    decision_id = state.get("decision_id", "unknown")
    prompt_name = prompt_name or agent_name

    system_prompt = load_prompt(prompt_name)
    user_prompt = _build_user_prompt(state, extra_context)

    run_id, trace_entry, start_time = start_agent_trace(decision_id, agent_name)
    error = None
    output_data = None

    try:
        schema_prompt = _schema_to_prompt(output_schema)
        user_prompt = f"{user_prompt}\n\n{schema_prompt}"

        provider = get_llm_provider(state.get("llm_provider"))
        result, token_input, token_output = provider.generate_json(
            system_prompt=system_prompt,
            user_prompt=user_prompt,
            schema=output_schema,
        )
        output_data = result.model_dump()
    except Exception as e:
        error = str(e)
        output_data = None
        token_input = 0
        token_output = 0

    trace_entry = finish_agent_trace(
        run_id, trace_entry, start_time,
        output_data=output_data, error=error,
        token_input=token_input, token_output=token_output,
    )
    trace_entry["model"] = getattr(provider, "model", "unknown") if not error else "unknown"

    trace = state.get("trace", [])
    trace.append(trace_entry)

    errors = state.get("errors", [])
    if error:
        errors.append({"step": agent_name, "error": error})

    return {
        f"{agent_name}_output": output_data or {},
        "trace": trace,
        "errors": errors,
    }


def _schema_to_prompt(schema: type) -> str:
    json_schema = schema.model_json_schema()
    properties = json_schema.get("properties", {})
    required_fields = json_schema.get("required", [])

    template = {}
    for field_name, field_info in properties.items():
        field_type = field_info.get("type", "string")
        if field_type == "array":
            template[field_name] = ["..."]
        elif field_type in ("number", "integer"):
            template[field_name] = 0
        elif field_type == "boolean":
            template[field_name] = False
        else:
            template[field_name] = "..."

    return f"Respond ONLY with valid JSON in this exact shape (no markdown wrapping):\n{json.dumps(template, indent=2)}"


def _build_user_prompt(state: OverthinkState, extra_context: dict | None = None) -> str:
    user_prompt = f"""Decision: {state.get('decision_text', '')}

Context: {state.get('context', 'N/A')}

Energy: {state.get('energy', 5)}/10
Stress: {state.get('stress', 5)}/10
Social battery: {state.get('social_battery', 5)}/10
Willingness to spend: {state.get('willingness_to_spend', 5)}/10
Cost: ${state.get('cost') if state.get('cost') is not None else 'N/A'}
Current leaning: {state.get('current_leaning', 'N/A')}
"""

    cal = state.get("calendar_context")
    if cal:
        user_prompt += f"\nCalendar context: {json.dumps(cal)}"

    weather = state.get("weather_context")
    if weather:
        user_prompt += f"\nWeather context: {json.dumps(weather)}"

    memory = state.get("memory_context")
    if memory:
        user_prompt += f"\nMemory context: {json.dumps(memory)}"

    planner_rationale = state.get("planner_rationale")
    if planner_rationale:
        user_prompt += f"\nPlanner rationale: {planner_rationale}"

    if extra_context:
        for key, value in extra_context.items():
            user_prompt += f"\n{key}: {json.dumps(value)}"

    return user_prompt
