from agents import run_agent
from schemas.outputs import ExistentialOutput
from schemas.state import OverthinkState


def existential_node(state: OverthinkState) -> dict:
    return run_agent(
        state=state,
        agent_name="existential",
        output_schema=ExistentialOutput,
    )
