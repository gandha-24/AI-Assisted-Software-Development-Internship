"""Configuration loader for Open-Meteo client."""

from __future__ import annotations

import os
from dataclasses import dataclass

from dotenv import load_dotenv


@dataclass(frozen=True)
class WeatherConfig:
    """Runtime settings for Open-Meteo requests."""

    timeout_seconds: float = 5.0
    max_retries: int = 3
    base_backoff_seconds: float = 0.5
    api_key: str | None = None
    geocode_url: str = "https://geocoding-api.open-meteo.com/v1/search"
    forecast_url: str = "https://api.open-meteo.com/v1/forecast"


def load_config() -> WeatherConfig:
    """Load configuration from environment variables (and optional .env)."""
    load_dotenv()
    raw_key = os.getenv("OPEN_METEO_API_KEY", "").strip()
    api_key = raw_key if raw_key and raw_key != "your_optional_key_here" else None
    return WeatherConfig(
        timeout_seconds=float(os.getenv("WEATHER_TIMEOUT_SECONDS", "5.0")),
        max_retries=int(os.getenv("WEATHER_MAX_RETRIES", "3")),
        api_key=api_key,
    )
