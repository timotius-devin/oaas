import json
import uuid
from datetime import datetime, timezone

from sqlalchemy.orm import Session

from memory.models import AgentRun, Decision, DecisionOutcome, MemoryPattern, ToolCall


def _utcnow():
    return datetime.now(timezone.utc)


def create_decision(db: Session, decision_data: dict) -> Decision:
    decision = Decision(
        decision_text=decision_data["decision_text"],
        context=decision_data.get("context"),
        energy=decision_data["energy"],
        stress=decision_data["stress"],
        social_battery=decision_data["social_battery"],
        willingness_to_spend=decision_data["willingness_to_spend"],
        cost=decision_data.get("cost"),
        current_leaning=decision_data.get("current_leaning"),
        status="draft",
    )
    db.add(decision)
    db.commit()
    db.refresh(decision)
    return decision


def update_decision_status(db: Session, decision_id: str, status: str):
    decision = db.query(Decision).filter(Decision.id == decision_id).first()
    if decision:
        decision.status = status
        decision.updated_at = _utcnow()
        db.commit()


def save_final_result(db: Session, decision_id: str, result: dict):
    decision = db.query(Decision).filter(Decision.id == decision_id).first()
    if decision:
        decision.status = "analysed"
        decision.final_recommendation = result.get("recommendation")
        decision.confidence_score = result.get("confidence_score")
        decision.social_cost_score = result.get("social_cost_score")
        decision.brutal_truth = result.get("brutal_truth")
        decision.updated_at = _utcnow()
        db.commit()


def get_decision(db: Session, decision_id: str) -> Decision | None:
    return db.query(Decision).filter(Decision.id == decision_id).first()


def get_recent_decisions(db: Session, limit: int = 20) -> list[Decision]:
    return db.query(Decision).order_by(Decision.created_at.desc()).limit(limit).all()


def create_agent_run(db: Session, decision_id: str, agent_name: str, input_data: dict | None = None) -> AgentRun:
    run = AgentRun(
        decision_id=decision_id,
        agent_name=agent_name,
        status="running",
        input_json=json.dumps(input_data) if input_data else None,
    )
    db.add(run)
    db.commit()
    db.refresh(run)
    return run


def complete_agent_run(
    db: Session,
    run_id: str,
    output_data: dict | None = None,
    error: str | None = None,
    duration_ms: int | None = None,
    token_input: int | None = None,
    token_output: int | None = None,
):
    run = db.query(AgentRun).filter(AgentRun.id == run_id).first()
    if run:
        run.completed_at = _utcnow()
        run.status = "failed" if error else "completed"
        run.output_json = json.dumps(output_data) if output_data else None
        run.error = error
        run.duration_ms = duration_ms
        run.token_input = token_input
        run.token_output = token_output
        db.commit()


def create_tool_call(db: Session, decision_id: str, tool_name: str, input_data: dict) -> ToolCall:
    call = ToolCall(
        decision_id=decision_id,
        tool_name=tool_name,
        input_json=json.dumps(input_data),
    )
    db.add(call)
    db.commit()
    db.refresh(call)
    return call


def complete_tool_call(
    db: Session,
    call_id: str,
    output_data: dict | None = None,
    error: str | None = None,
    duration_ms: int | None = None,
):
    call = db.query(ToolCall).filter(ToolCall.id == call_id).first()
    if call:
        call.completed_at = _utcnow()
        call.output_json = json.dumps(output_data) if output_data else None
        call.error = error
        call.duration_ms = duration_ms
        db.commit()


def get_similar_decisions(db: Session, decision_text: str, limit: int = 5) -> list[Decision]:
    return db.query(Decision).filter(Decision.status == "analysed").limit(limit).all()


def get_decision_patterns(db: Session, limit: int = 10) -> list[MemoryPattern]:
    return db.query(MemoryPattern).order_by(MemoryPattern.confidence.desc()).limit(limit).all()


def save_memory_pattern(db: Session, pattern_name: str, pattern_description: str, confidence: float, last_seen_decision_id: str | None = None) -> MemoryPattern:
    pattern = MemoryPattern(
        pattern_name=pattern_name,
        pattern_description=pattern_description,
        confidence=confidence,
        evidence_count=1,
        last_seen_decision_id=last_seen_decision_id,
    )
    db.add(pattern)
    db.commit()
    db.refresh(pattern)
    return pattern


def create_decision_outcome(
    db: Session,
    decision_id: str,
    final_choice: str,
    expected_outcome: str | None = None,
) -> DecisionOutcome:
    outcome = DecisionOutcome(
        decision_id=decision_id,
        final_choice=final_choice,
        expected_outcome=expected_outcome,
        outcome_rating="unknown",
    )
    db.add(outcome)
    db.commit()
    db.refresh(outcome)
    return outcome
