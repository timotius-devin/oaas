from agents import run_agent
from schemas.outputs import EmotionalOutput
from schemas.state import OverthinkState


def emotional_node(state: OverthinkState) -> dict:
    return run_agent(
        state=state,
        agent_name="emotional",
        output_schema=EmotionalOutput,
    )
