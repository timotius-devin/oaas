from agents import run_agent
from schemas.outputs import FutureRegretOutput
from schemas.state import OverthinkState


def future_regret_node(state: OverthinkState) -> dict:
    return run_agent(
        state=state,
        agent_name="future_regret",
        output_schema=FutureRegretOutput,
    )
