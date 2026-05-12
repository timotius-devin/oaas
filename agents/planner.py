from agents import run_agent
from schemas.outputs import PlannerOutput
from schemas.state import OverthinkState


def planner_node(state: OverthinkState) -> dict:
    return run_agent(
        state=state,
        agent_name="planner",
        output_schema=PlannerOutput,
    )
