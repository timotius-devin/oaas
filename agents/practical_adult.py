from agents import run_agent
from schemas.outputs import PracticalAdultOutput
from schemas.state import OverthinkState


def practical_adult_node(state: OverthinkState) -> dict:
    return run_agent(
        state=state,
        agent_name="practical_adult",
        output_schema=PracticalAdultOutput,
    )
