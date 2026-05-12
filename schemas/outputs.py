from typing import Literal, Optional

from pydantic import BaseModel, Field


class BaseAgentOutput(BaseModel):
    agent_name: str
    summary: str
    recommendation: Literal["yes", "no", "maybe", "delay", "needs_more_context"]
    confidence: float = Field(ge=0, le=100)
    key_reasons: list[str] = Field(default_factory=list)
    warnings: list[str] = Field(default_factory=list)
    comedic_observation: Optional[str] = None


class PlannerOutput(BaseModel):
    categories: list[str]
    agents_to_run: list[str]
    tools_to_call: list[str]
    rationale: str


class EmotionalOutput(BaseAgentOutput):
    detected_emotional_drivers: list[str]
    impulse_score: float = Field(ge=0, le=100)
    avoidance_score: float = Field(ge=0, le=100)
    burnout_signal: float = Field(ge=0, le=100)


class SocialBatteryOutput(BaseAgentOutput):
    battery_impact: Literal["charging", "neutral", "draining"]
    social_cost_score: float = Field(ge=0, le=100)
    recovery_needed: str
    calendar_adjustment: Optional[str] = None


class WillingnessToSpendOutput(BaseAgentOutput):
    spend_alignment: Literal["low", "medium", "high"]
    cooling_period_recommended: bool
    money_story_detected: Optional[str] = None


class FutureRegretOutput(BaseAgentOutput):
    regret_if_yes: float = Field(ge=0, le=100)
    regret_if_no: float = Field(ge=0, le=100)
    tomorrow_self_view: str
    one_month_self_view: str


class ExistentialOutput(BaseAgentOutput):
    deeper_theme: str
    drama_level: float = Field(ge=0, le=100)


class PracticalAdultOutput(BaseAgentOutput):
    simplest_next_action: str
    boring_but_correct_take: str


class DebateOutput(BaseModel):
    strongest_argument_for_yes: str
    strongest_argument_for_no: str
    key_disagreement: str
    synthesis: str
    provisional_recommendation: Literal["yes", "no", "maybe", "delay"]
    confidence: float = Field(ge=0, le=100)


class ReflectionOutput(BaseModel):
    critique: str
    weak_evidence: list[str]
    overthinking_detected: bool
    adjusted_confidence: float = Field(ge=0, le=100)
    drama_adjustment: str


class FinalOutput(BaseModel):
    recommendation: Literal["yes", "no", "maybe", "delay"]
    recommendation_text: str
    confidence_score: float = Field(ge=0, le=100)
    regret_forecast: str
    social_cost_score: float = Field(ge=0, le=100)
    emotional_damage_score: float = Field(ge=0, le=100)
    next_best_action: str
    brutal_truth: str
    agent_summary: list[str]
