import json

from agents import run_agent
from schemas.outputs import ReflectionOutput
from schemas.state import OverthinkState


def reflection_node(state: OverthinkState) -> dict:
    extra = {}
    for agent in ["emotional", "social_battery", "willingness_to_spend", "future_regret", "existential", "practical_adult"]:
        output = state.get(f"{agent}_output")
        if output:
            extra[f"{agent}_agent_output"] = output

    debate_output = state.get("debate_output")
    if debate_output:
        extra["debate_output"] = debate_output

    return run_agent(
        state=state,
        agent_name="reflection",
        output_schema=ReflectionOutput,
        extra_context=extra,
    )
