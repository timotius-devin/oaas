import pytest

from memory.database import SessionLocal, init_db
from memory.repository import (
    create_decision,
    get_decision,
    get_recent_decisions,
    save_final_result,
    update_decision_status,
    create_agent_run,
    complete_agent_run,
    create_tool_call,
    complete_tool_call,
    get_decision_patterns,
    save_memory_pattern,
)


class TestDecisionRepository:
    def test_create_and_retrieve(self):
        data = {
            "decision_text": "Should I buy bubble tea?",
            "energy": 5,
            "stress": 5,
            "social_battery": 5,
            "willingness_to_spend": 5,
        }
        db = SessionLocal()
        try:
            d = create_decision(db, data)
            assert d.id is not None
            assert d.status == "draft"

            retrieved = get_decision(db, d.id)
            assert retrieved is not None
            assert retrieved.decision_text == data["decision_text"]
        finally:
            db.close()

    def test_update_status(self):
        db = SessionLocal()
        try:
            d = create_decision(db, {"decision_text": "Test", "energy": 5, "stress": 5, "social_battery": 5, "willingness_to_spend": 5})
            update_decision_status(db, d.id, "analysed")
            refreshed = get_decision(db, d.id)
            assert refreshed.status == "analysed"
        finally:
            db.close()

    def test_save_final_result(self):
        db = SessionLocal()
        try:
            d = create_decision(db, {"decision_text": "Test", "energy": 5, "stress": 5, "social_battery": 5, "willingness_to_spend": 5})
            result = {
                "recommendation": "yes",
                "confidence_score": 85.0,
                "social_cost_score": 30.0,
                "brutal_truth": "Just do it.",
            }
            save_final_result(db, d.id, result)
            refreshed = get_decision(db, d.id)
            assert refreshed.final_recommendation == "yes"
            assert refreshed.confidence_score == 85.0
            assert refreshed.brutal_truth == "Just do it."
        finally:
            db.close()

    def test_get_recent_decisions(self):
        db = SessionLocal()
        try:
            for i in range(3):
                create_decision(db, {"decision_text": f"Test {i}", "energy": 5, "stress": 5, "social_battery": 5, "willingness_to_spend": 5})
            recent = get_recent_decisions(db, limit=2)
            assert len(recent) == 2
        finally:
            db.close()

    def test_agent_run_lifecycle(self):
        db = SessionLocal()
        try:
            d = create_decision(db, {"decision_text": "Test", "energy": 5, "stress": 5, "social_battery": 5, "willingness_to_spend": 5})
            run = create_agent_run(db, d.id, "emotional")
            assert run.status == "running"

            complete_agent_run(db, run.id, output_data={"summary": "ok"}, duration_ms=100)
            refreshed = db.query(type(run)).filter(type(run).id == run.id).first()
            assert refreshed.status == "completed"
            assert refreshed.duration_ms == 100
        finally:
            db.close()

    def test_tool_call_lifecycle(self):
        db = SessionLocal()
        try:
            d = create_decision(db, {"decision_text": "Test", "energy": 5, "stress": 5, "social_battery": 5, "willingness_to_spend": 5})
            call = create_tool_call(db, d.id, "calendar", {"days": 3})
            assert call.tool_name == "calendar"

            complete_tool_call(db, call.id, output_data={"density": "low"}, duration_ms=50)
            from memory.models import ToolCall
            refreshed = db.query(ToolCall).filter(ToolCall.id == call.id).first()
            assert refreshed.output_json is not None
        finally:
            db.close()

    def test_memory_pattern(self):
        db = SessionLocal()
        try:
            save_memory_pattern(db, "stress_purchase", "Buys when stressed", 0.75)
            patterns = get_decision_patterns(db)
            assert len(patterns) >= 1
            assert patterns[0].pattern_name == "stress_purchase"
        finally:
            db.close()
