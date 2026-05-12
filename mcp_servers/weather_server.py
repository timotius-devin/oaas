"""
Weather MCP Server — Open-Meteo weather.
Run: python mcp_servers/weather_server.py
"""

from mcp_servers._base import create_server
from tools.weather import get_current_weather, get_weather_decision_context

server = create_server("Weather", 8002)


@server.tool()
def current_weather(latitude: float = -37.8136, longitude: float = 144.9631) -> dict:
    """Get current weather for a location."""
    return get_current_weather(latitude, longitude)


@server.tool()
def weather_decision_context(activity_type: str = "going_out") -> dict:
    """Get weather friction assessment for an activity type."""
    return get_weather_decision_context(activity_type)


if __name__ == "__main__":
    server.run(transport="sse", log_level="warning")
