from agents import run_agent
from schemas.outputs import WillingnessToSpendOutput
from schemas.state import OverthinkState


def willingness_to_spend_node(state: OverthinkState) -> dict:
    return run_agent(
        state=state,
        agent_name="willingness_to_spend",
        output_schema=WillingnessToSpendOutput,
    )
