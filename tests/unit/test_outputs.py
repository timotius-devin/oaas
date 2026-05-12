import pytest
from pydantic import ValidationError

from schemas.outputs import (
    EmotionalOutput,
    ExistentialOutput,
    FinalOutput,
    FutureRegretOutput,
    PlannerOutput,
    PracticalAdultOutput,
    SocialBatteryOutput,
    WillingnessToSpendOutput,
    DebateOutput,
    ReflectionOutput,
)


class TestPlannerOutput:
    def test_valid(self):
        o = PlannerOutput(
            categories=["social", "emotional"],
            agents_to_run=["emotional", "social_battery"],
            tools_to_call=["calendar", "memory"],
            rationale="It's a social event.",
        )
        assert "social" in o.categories
        assert o.rationale == "It's a social event."


class TestEmotionalOutput:
    def test_valid(self):
        o = EmotionalOutput(
            agent_name="emotional",
            summary="User is stressed.",
            recommendation="maybe",
            confidence=70.0,
            detected_emotional_drivers=["stress", "FOMO"],
            impulse_score=60.0,
            avoidance_score=40.0,
            burnout_signal=50.0,
        )
        assert o.recommendation == "maybe"
        assert o.confidence <= 100
        assert "stress" in o.detected_emotional_drivers

    def test_confidence_bounds(self):
        with pytest.raises(ValidationError):
            EmotionalOutput(
                agent_name="emotional",
                summary="test",
                recommendation="yes",
                confidence=150.0,
                detected_emotional_drivers=[],
                impulse_score=50.0,
                avoidance_score=50.0,
                burnout_signal=50.0,
            )


class TestSocialBatteryOutput:
    def test_valid(self):
        o = SocialBatteryOutput(
            agent_name="social_battery",
            summary="Battery is low.",
            recommendation="no",
            confidence=85.0,
            battery_impact="draining",
            social_cost_score=75.0,
            recovery_needed="A quiet evening.",
        )
        assert o.battery_impact == "draining"
        assert o.social_cost_score <= 100


class TestWillingnessToSpendOutput:
    def test_valid(self):
        o = WillingnessToSpendOutput(
            agent_name="willingness_to_spend",
            summary="Spending is high.",
            recommendation="delay",
            confidence=60.0,
            spend_alignment="high",
            cooling_period_recommended=True,
        )
        assert o.spend_alignment == "high"
        assert o.cooling_period_recommended is True


class TestFutureRegretOutput:
    def test_valid(self):
        o = FutureRegretOutput(
            agent_name="future_regret",
            summary="Low regret.",
            recommendation="yes",
            confidence=80.0,
            regret_if_yes=20.0,
            regret_if_no=70.0,
            tomorrow_self_view="Happy I went.",
            one_month_self_view="Glad I made the memory.",
        )
        assert o.regret_if_yes <= 100
        assert o.regret_if_no >= 0


class TestExistentialOutput:
    def test_valid(self):
        o = ExistentialOutput(
            agent_name="existential",
            summary="Deep thoughts.",
            recommendation="maybe",
            confidence=50.0,
            deeper_theme="Seeking small joy in chaos.",
            drama_level=70.0,
        )
        assert o.drama_level <= 100
        assert o.deeper_theme


class TestPracticalAdultOutput:
    def test_valid(self):
        o = PracticalAdultOutput(
            agent_name="practical_adult",
            summary="Just eat first.",
            recommendation="delay",
            confidence=90.0,
            simplest_next_action="Eat dinner first.",
            boring_but_correct_take="You can always go tomorrow.",
        )
        assert o.simplest_next_action
        assert o.boring_but_correct_take


class TestDebateOutput:
    def test_valid(self):
        o = DebateOutput(
            strongest_argument_for_yes="You deserve a treat.",
            strongest_argument_for_no="You're just stressed, not hungry.",
            key_disagreement="Whether this is self-care or avoidance.",
            synthesis="This is probably stress-eating, but small joys matter.",
            provisional_recommendation="delay",
            confidence=65.0,
        )
        assert o.provisional_recommendation == "delay"


class TestReflectionOutput:
    def test_valid(self):
        o = ReflectionOutput(
            critique="Analysis was reasonable.",
            weak_evidence=["Cost not provided"],
            overthinking_detected=True,
            adjusted_confidence=60.0,
            drama_adjustment="Toned down existential agent.",
        )
        assert o.overthinking_detected is True
        assert o.adjusted_confidence <= 100


class TestFinalOutput:
    def test_valid(self):
        o = FinalOutput(
            recommendation="no",
            recommendation_text="Skip it.",
            confidence_score=81.0,
            regret_forecast="Low regret if skipped.",
            social_cost_score=72.0,
            emotional_damage_score=18.0,
            next_best_action="Stay home, drink tea.",
            brutal_truth="You are not networking, you are outsourcing hope.",
            agent_summary=["Emotional: stressed", "Practical: skip"],
        )
        assert o.recommendation == "no"
        assert o.confidence_score <= 100
        assert o.brutal_truth
