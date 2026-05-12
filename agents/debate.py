import json

from agents import _build_user_prompt, run_agent
from schemas.outputs import DebateOutput
from schemas.state import OverthinkState


def debate_node(state: OverthinkState) -> dict:
    extra = {}
    for agent in ["emotional", "social_battery", "willingness_to_spend", "future_regret", "existential", "practical_adult"]:
        output = state.get(f"{agent}_output")
        if output:
            extra[f"{agent}_agent_output"] = output

    return run_agent(
        state=state,
        agent_name="debate",
        output_schema=DebateOutput,
        extra_context=extra,
    )
