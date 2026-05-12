import json
from typing import Any

from memory.database import SessionLocal
from memory.repository import (
    get_similar_decisions,
    get_decision_patterns,
    save_memory_pattern,
)


def retrieve_similar_decisions(decision_text: str) -> dict[str, Any]:
    db = SessionLocal()
    try:
        decisions = get_similar_decisions(db, decision_text, limit=5)
        patterns = get_decision_patterns(db, limit=5)

        similar = []
        for d in decisions:
            similar.append({
                "decision_text": d.decision_text,
                "final_recommendation": d.final_recommendation,
                "outcome_rating": "unknown",
            })

        pattern_list = []
        for p in patterns:
            pattern_list.append({
                "pattern_name": p.pattern_name,
                "pattern_description": p.pattern_description,
                "confidence": p.confidence,
            })

        return {
            "similar_decisions": similar,
            "patterns": pattern_list,
        }
    finally:
        db.close()


def save_memory_context(pattern_name: str, pattern_description: str, confidence: float) -> dict[str, Any]:
    if not pattern_name.strip():
        return {"error": "pattern_name must not be empty"}
    if not pattern_description.strip():
        return {"error": "pattern_description must not be empty"}
    confidence = max(0.0, min(1.0, confidence))

    db = SessionLocal()
    try:
        save_memory_pattern(db, pattern_name, pattern_description, confidence)
        return {"saved": True}
    finally:
        db.close()
