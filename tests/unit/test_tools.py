from unittest.mock import MagicMock, patch

import pytest

from tools.weather import _build_weather_summary, get_current_weather
from tools.memory_tools import retrieve_similar_decisions, save_memory_context
from tools.google_calendar import _is_early_meeting, _is_evening_event


class TestWeatherSummary:
    def test_cold_and_rainy(self):
        summary = _build_weather_summary(5.0, True, False)
        assert "Cold" in summary
        assert "rainy" in summary

    def test_warm_and_dry(self):
        summary = _build_weather_summary(30.0, False, False)
        assert "Warm" in summary
        assert "dry" in summary

    def test_pleasant_windy(self):
        summary = _build_weather_summary(22.0, False, True)
        assert "Pleasant" in summary
        assert "wind" in summary


class TestCalendarHelpers:
    def test_early_meeting(self):
        event = {"start": {"dateTime": "2026-01-01T08:00:00+00:00"}}
        assert _is_early_meeting(event) is True

    def test_not_early_meeting(self):
        event = {"start": {"dateTime": "2026-01-01T14:00:00+00:00"}}
        assert _is_early_meeting(event) is False

    def test_evening_event(self):
        event = {"start": {"dateTime": "2026-01-01T18:00:00+00:00"}}
        assert _is_evening_event(event) is True

    def test_not_evening_event(self):
        event = {"start": {"dateTime": "2026-01-01T12:00:00+00:00"}}
        assert _is_evening_event(event) is False

    def test_no_dateTime(self):
        event = {"start": {"date": "2026-01-01"}}
        assert _is_early_meeting(event) is False
        assert _is_evening_event(event) is False


class TestMemoryTools:
    def test_retrieve_similar_decisions_empty(self):
        result = retrieve_similar_decisions("Should I buy bubble tea?")
        assert "similar_decisions" in result
        assert "patterns" in result
        assert isinstance(result["similar_decisions"], list)

    def test_save_pattern(self):
        result = save_memory_context("test_pattern", "Test pattern description", 0.5)
        assert result["saved"] is True
