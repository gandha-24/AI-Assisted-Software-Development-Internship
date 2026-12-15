"""Resilient Open-Meteo HTTP client with timeouts, retries, and backoff."""

from __future__ import annotations

import random
import time
from typing import Any

import requests

from weather.config import WeatherConfig, load_config
from weather.errors import ApiUnavailable, CityNotFound, InvalidResponse
from weather.models import WeatherReport

RETRYABLE_STATUS = {429, 500, 502, 503, 504}


class OpenMeteoClient:
    """Client for Open-Meteo geocoding and current forecast APIs."""

    def __init__(
        self,
        config: WeatherConfig | None = None,
        session: requests.Session | None = None,
    ) -> None:
        self.config = config or load_config()
        self.session = session or requests.Session()

    def _compute_delay(self, attempt: int, retry_after: str | None) -> float:
        """Compute retry delay using Retry-After (if valid) or exponential backoff + jitter."""
        if retry_after is not None:
            try:
                parsed = float(retry_after)
                if parsed >= 0:
                    return parsed
            except ValueError:
                pass
        exp = self.config.base_backoff_seconds * (2**attempt)
        jitter = random.uniform(0.0, 0.25 * exp)
        return exp + jitter

    def _get_json(self, url: str, params: dict[str, Any]) -> dict[str, Any]:
        """Perform a GET request with retries, backoff, and JSON validation."""
        query = dict(params)
        if self.config.api_key:
            query["apikey"] = self.config.api_key

        last_exc: Exception | None = None
        attempts = self.config.max_retries + 1

        for attempt in range(attempts):
            try:
                resp = self.session.get(url, params=query, timeout=self.config.timeout_seconds)
            except requests.RequestException as exc:
                last_exc = exc
                if attempt < self.config.max_retries:
                    time.sleep(self._compute_delay(attempt, None))
                    continue
                raise ApiUnavailable(f"Request failed after {attempts} attempts: {exc}") from exc

            if resp.status_code in RETRYABLE_STATUS:
                if attempt < self.config.max_retries:
                    delay = self._compute_delay(attempt, resp.headers.get("Retry-After"))
                    time.sleep(delay)
                    continue
                raise ApiUnavailable(f"Upstream returned HTTP {resp.status_code} after {attempts} attempts")

            if 400 <= resp.status_code < 500:
                raise ApiUnavailable(f"Non-retryable client error HTTP {resp.status_code}")

            if resp.status_code >= 500:
                raise ApiUnavailable(f"Server error HTTP {resp.status_code}")

            try:
                data = resp.json()
            except ValueError as exc:
                raise InvalidResponse("Upstream returned non-JSON body") from exc

            if not isinstance(data, dict):
                raise InvalidResponse("Expected JSON object from upstream")
            return data

        raise ApiUnavailable(f"Upstream unavailable: {last_exc}")

    def geocode(self, city: str) -> tuple[str, str, float, float]:
        """Resolve a city name to (name, country, latitude, longitude)."""
        clean_city = city.strip()
        if not clean_city:
            raise CityNotFound("City name cannot be empty")
        data = self._get_json(self.config.geocode_url, {"name": clean_city, "count": 1})
        results = data.get("results")
        if not isinstance(results, list) or not results:
            raise CityNotFound(f"No matching city found for '{clean_city}'")
        first = results[0]
        try:
            name = str(first["name"])
            country = str(first.get("country", "Unknown"))
            lat = float(first["latitude"])
            lon = float(first["longitude"])
        except (KeyError, TypeError, ValueError) as exc:
            raise InvalidResponse("Geocoding response missing coordinates") from exc
        return name, country, lat, lon

    def get_current_weather(self, city: str) -> WeatherReport:
        """Fetch current weather for a city name."""
        name, country, lat, lon = self.geocode(city)
        data = self._get_json(
            self.config.forecast_url,
            {"latitude": lat, "longitude": lon, "current_weather": "true"},
        )
        current = data.get("current_weather")
        if not isinstance(current, dict):
            raise InvalidResponse("Forecast response missing 'current_weather'")
        try:
            temp = float(current["temperature"])
            wind = float(current["windspeed"])
            code = int(current["weathercode"])
        except (KeyError, TypeError, ValueError) as exc:
            raise InvalidResponse("Forecast response missing weather fields") from exc
        return WeatherReport(
            city=name,
            country=country,
            latitude=lat,
            longitude=lon,
            temperature_c=temp,
            windspeed_kmh=wind,
            weather_code=code,
        )
