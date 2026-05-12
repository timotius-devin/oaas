from typing import Any, Optional, TypedDict

DecisionCategory = str


class OverthinkState(TypedDict, total=False):
    decision_id: str

    # LLM
    llm_provider: str

    # User input
    decision_text: str
    context: Optional[str]
    energy: int
    stress: int
    social_battery: int
    willingness_to_spend: int
    cost: Optional[float]
    current_leaning: Optional[str]

    # Planner
    categories: list[DecisionCategory]
    agents_to_run: list[str]
    tools_to_call: list[str]
    planner_rationale: str

    # Tool context
    calendar_context: dict[str, Any]
    weather_context: dict[str, Any]
    memory_context: dict[str, Any]

    # Agent outputs
    emotional_output: dict[str, Any]
    social_battery_output: dict[str, Any]
    willingness_to_spend_output: dict[str, Any]
    future_regret_output: dict[str, Any]
    existential_output: dict[str, Any]
    practical_adult_output: dict[str, Any]

    # Synthesis
    debate_output: dict[str, Any]
    reflection_output: dict[str, Any]
    final_output: dict[str, Any]

    # Observability
    trace: list[dict[str, Any]]
    errors: list[dict[str, Any]]
