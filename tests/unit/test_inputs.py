import pytest
from pydantic import ValidationError

from schemas.inputs import DecisionInput


class TestDecisionInput:
    def test_valid_input(self):
        d = DecisionInput(
            decision_text="Should I buy bubble tea?",
            energy=5,
            stress=5,
            social_battery=5,
            willingness_to_spend=5,
        )
        assert d.decision_text == "Should I buy bubble tea?"
        assert d.energy == 5

    def test_decision_text_too_short(self):
        with pytest.raises(ValidationError):
            DecisionInput(
                decision_text="ab",
                energy=5,
                stress=5,
                social_battery=5,
                willingness_to_spend=5,
            )

    def test_decision_text_min_length(self):
        d = DecisionInput(
            decision_text="abc",
            energy=5,
            stress=5,
            social_battery=5,
            willingness_to_spend=5,
        )
        assert d.decision_text == "abc"

    def test_energy_out_of_range(self):
        with pytest.raises(ValidationError):
            DecisionInput(
                decision_text="Should I?",
                energy=11,
                stress=5,
                social_battery=5,
                willingness_to_spend=5,
            )

    def test_stress_out_of_range(self):
        with pytest.raises(ValidationError):
            DecisionInput(
                decision_text="Should I?",
                energy=5,
                stress=-1,
                social_battery=5,
                willingness_to_spend=5,
            )

    def test_cost_negative(self):
        with pytest.raises(ValidationError):
            DecisionInput(
                decision_text="Should I?",
                energy=5,
                stress=5,
                social_battery=5,
                willingness_to_spend=5,
                cost=-5.0,
            )

    def test_optional_fields(self):
        d = DecisionInput(
            decision_text="Should I buy bubble tea?",
            context="I'm tired but want a treat",
            energy=4,
            stress=7,
            social_battery=3,
            willingness_to_spend=6,
            cost=8.5,
            current_leaning="Probably yes",
        )
        assert d.context == "I'm tired but want a treat"
        assert d.cost == 8.5
        assert d.current_leaning == "Probably yes"
