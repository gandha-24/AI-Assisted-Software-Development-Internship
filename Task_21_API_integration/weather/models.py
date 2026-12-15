"""Typed data models for weather responses."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class WeatherReport:
    """Normalized current weather report for a city."""

    city: str
    country: str
    latitude: float
    longitude: float
    temperature_c: float
    windspeed_kmh: float
    weather_code: int
