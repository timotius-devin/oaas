"""
Google Calendar MCP Server — read-only calendar access.
Run: python mcp_servers/calendar_server.py
"""

from mcp_servers._base import create_server
from tools.google_calendar import get_calendar_density, get_upcoming_commitments_summary

server = create_server("Calendar", 8001)


@server.tool()
def calendar_density(days: int = 3) -> dict:
    """Get calendar event density for the next N days."""
    return get_calendar_density(days)


@server.tool()
def upcoming_commitments_summary(days: int = 3) -> dict:
    """Get a summary of upcoming commitments."""
    return get_upcoming_commitments_summary(days)


if __name__ == "__main__":
    server.run(transport="sse", log_level="warning")
