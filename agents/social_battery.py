from agents import run_agent
from schemas.outputs import SocialBatteryOutput
from schemas.state import OverthinkState


def social_battery_node(state: OverthinkState) -> dict:
    return run_agent(
        state=state,
        agent_name="social_battery",
        output_schema=SocialBatteryOutput,
    )
