import os
from typing import Any

import httpx


def get_current_weather(latitude: float | None = None, longitude: float | None = None) -> dict[str, Any]:
    lat = latitude or float(os.getenv("DEFAULT_LATITUDE", "-37.8136"))
    lon = longitude or float(os.getenv("DEFAULT_LONGITUDE", "144.9631"))

    try:
        url = (
            f"https://api.open-meteo.com/v1/forecast"
            f"?latitude={lat}&longitude={lon}"
            f"&current=temperature_2m,rain,wind_speed_10m,weather_code"
            f"&timezone=auto"
        )
        response = httpx.get(url, timeout=10)
        data = response.json()

        current = data.get("current", {})
        temp = current.get("temperature_2m")
        rain = (current.get("rain", 0) or 0) > 0
        wind_speed = current.get("wind_speed_10m", 0)
        weather_code = current.get("weather_code", 0)

        windy = (wind_speed or 0) > 20
        summary = _build_weather_summary(temp, rain, windy)

        return {
            "temperature_c": temp,
            "rain_expected": rain,
            "windy": windy,
            "summary": summary,
        }
    except Exception as e:
        return {"error": str(e)}


def get_weather_decision_context(activity_type: str = "going_out") -> dict[str, Any]:
    weather = get_current_weather()
    if "error" in weather:
        return {"error": weather["error"]}

    rain = weather.get("rain_expected", False)
    temp = weather.get("temperature_c")
    windy = weather.get("windy", False)

    friction = "low"
    reasons = []

    if rain:
        friction = "medium"
        reasons.append("Rain increases friction for outdoor activities.")
    if temp is not None and temp < 10:
        friction = "medium"
        reasons.append("Cold temperature may reduce motivation to go out.")
    if temp is not None and temp < 5:
        friction = "high"
        reasons.append("Very cold conditions.")
    if windy:
        if friction == "low":
            friction = "medium"
        reasons.append("Wind adds discomfort.")

    return {
        "weather_friction": friction,
        "summary": " ".join(reasons) if reasons else "Weather is fine. No additional friction.",
    }


def _build_weather_summary(temp: float | None, rain: bool, windy: bool) -> str:
    parts = []
    if temp is not None:
        if temp < 10:
            parts.append("Cold")
        elif temp < 18:
            parts.append("Cool")
        elif temp < 28:
            parts.append("Pleasant")
        else:
            parts.append("Warm")

    if rain:
        parts.append("and rainy")
    else:
        parts.append("and dry")

    if windy:
        parts.append("with wind")

    return " ".join(parts) + "."
