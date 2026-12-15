"""Initial single-file Open-Meteo weather CLI prototype."""

from __future__ import annotations

import sys

import requests


def fetch_city_weather(city: str) -> dict[str, object]:
    """Fetch current weather for a city using Open-Meteo."""
    geo = requests.get(
        "https://geocoding-api.open-meteo.com/v1/search",
        params={"name": city, "count": 1},
        timeout=5,
    )
    geo.raise_for_status()
    results = geo.json().get("results") or []
    if not results:
        raise ValueError(f"City not found: {city}")
    place = results[0]
    forecast = requests.get(
        "https://api.open-meteo.com/v1/forecast",
        params={"latitude": place["latitude"], "longitude": place["longitude"], "current_weather": "true"},
        timeout=5,
    )
    forecast.raise_for_status()
    current = forecast.json()["current_weather"]
    return {"city": place["name"], "temperature_c": current["temperature"], "windspeed_kmh": current["windspeed"]}


if __name__ == "__main__":
    city_arg = sys.argv[1] if len(sys.argv) > 1 else "London"
    print(fetch_city_weather(city_arg))
