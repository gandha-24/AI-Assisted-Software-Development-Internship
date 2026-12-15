"""Domain exceptions for Open-Meteo API integration."""

from __future__ import annotations


class WeatherError(Exception):
    """Base error for weather client failures."""


class CityNotFound(WeatherError):
    """Raised when geocoding returns no matching city."""


class ApiUnavailable(WeatherError):
    """Raised when the upstream API is unreachable, times out, or fails after retries."""


class InvalidResponse(WeatherError):
    """Raised when the upstream API returns malformed JSON or missing required fields."""
