import os
import json
from typing import Any

import httpx

from memory.database import SessionLocal
from memory.repository import (
    get_similar_decisions,
    get_decision_patterns,
    save_memory_pattern,
)

_CALENDAR_SERVICE = None


def _get_calendar_service():
    global _CALENDAR_SERVICE
    if _CALENDAR_SERVICE is not None:
        return _CALENDAR_SERVICE

    try:
        from google.oauth2.credentials import Credentials
        from google_auth_oauthlib.flow import InstalledAppFlow
        from google.auth.transport.requests import Request
        from googleapiclient.discovery import build

        creds_path = os.getenv("GOOGLE_CALENDAR_CREDENTIALS_PATH", "credentials/google_calendar_credentials.json")
        token_path = os.getenv("GOOGLE_CALENDAR_TOKEN_PATH", "credentials/google_calendar_token.json")
        SCOPES = ["https://www.googleapis.com/auth/calendar.readonly"]

        creds = None
        if os.path.exists(token_path):
            creds = Credentials.from_authorized_user_file(token_path, SCOPES)
        if not creds or not creds.valid:
            if creds and creds.expired and creds.refresh_token:
                creds.refresh(Request())
            elif os.path.exists(creds_path):
                flow = InstalledAppFlow.from_client_secrets_file(creds_path, SCOPES)
                creds = flow.run_local_server(port=0)
            else:
                _CALENDAR_SERVICE = None
                return None
            with open(token_path, "w") as token:
                token.write(creds.to_json())

        _CALENDAR_SERVICE = build("calendar", "v3", credentials=creds)
        return _CALENDAR_SERVICE
    except Exception:
        _CALENDAR_SERVICE = None
        return None


def get_calendar_density(days: int = 3) -> dict[str, Any]:
    days = max(1, min(days, 90))
    service = _get_calendar_service()
    if not service:
        return {"error": "Calendar service not available", "days_checked": days}

    from datetime import datetime, timezone, timedelta

    now = datetime.now(timezone.utc)
    time_min = now.isoformat()
    time_max = (now + timedelta(days=days)).isoformat()

    try:
        events_result = service.events().list(
            calendarId="primary",
            timeMin=time_min,
            timeMax=time_max,
            singleEvents=True,
            orderBy="startTime",
        ).execute()
        events = events_result.get("items", [])

        early_meetings = sum(1 for e in events if _is_early_meeting(e))
        evening_events = sum(1 for e in events if _is_evening_event(e))
        event_count = len(events)

        if event_count >= 8:
            density = "high"
        elif event_count >= 4:
            density = "medium"
        else:
            density = "low"

        return {
            "days_checked": days,
            "event_count": event_count,
            "density": density,
            "early_meetings": early_meetings > 0,
            "evening_events": evening_events > 0,
            "summary": f"You have {event_count} events over the next {days} days. Density: {density}.",
        }
    except Exception as e:
        return {"error": str(e), "days_checked": days}


def get_upcoming_commitments_summary(days: int = 3) -> dict[str, Any]:
    days = max(1, min(days, 90))
    service = _get_calendar_service()
    if not service:
        return {"error": "Calendar service not available"}

    from datetime import datetime, timezone, timedelta

    now = datetime.now(timezone.utc)
    time_min = now.isoformat()
    time_max = (now + timedelta(days=days)).isoformat()

    try:
        events_result = service.events().list(
            calendarId="primary",
            timeMin=time_min,
            timeMax=time_max,
            singleEvents=True,
            orderBy="startTime",
        ).execute()
        events = events_result.get("items", [])

        if not events:
            return {"summary": "No upcoming commitments detected.", "commitment_pressure": "low"}

        tomorrow_start = (now + timedelta(days=1)).replace(hour=0, minute=0, second=0)
        tomorrow_end = tomorrow_start + timedelta(days=1)

        tomorrow_count = sum(
            1 for e in events
            if e.get("start", {}).get("dateTime") and tomorrow_start.isoformat() <= e["start"]["dateTime"] < tomorrow_end.isoformat()
        )

        morning_count = sum(1 for e in events if _is_early_meeting(e))
        evening_count = sum(1 for e in events if _is_evening_event(e))

        if len(events) >= 6:
            pressure = "high"
        elif len(events) >= 3:
            pressure = "medium"
        else:
            pressure = "low"

        summary_parts = []
        if tomorrow_count:
            summary_parts.append(f"Tomorrow has {tomorrow_count} meeting(s).")
        if morning_count:
            summary_parts.append(f"{morning_count} early meeting(s) this period.")
        if evening_count:
            summary_parts.append(f"{evening_count} evening commitment(s) detected.")

        return {
            "summary": " ".join(summary_parts) or "Some events found.",
            "commitment_pressure": pressure,
        }
    except Exception as e:
        return {"error": str(e)}


def _is_early_meeting(event: dict) -> bool:
    start = event.get("start", {})
    dt = start.get("dateTime")
    if not dt:
        return False
    try:
        hour = int(dt[11:13])
        return hour < 10
    except (ValueError, IndexError):
        return False


def _is_evening_event(event: dict) -> bool:
    start = event.get("start", {})
    dt = start.get("dateTime")
    if not dt:
        return False
    try:
        hour = int(dt[11:13])
        return hour >= 17
    except (ValueError, IndexError):
        return False
