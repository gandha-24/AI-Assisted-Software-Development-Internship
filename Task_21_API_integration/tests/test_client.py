"""Unit tests for OpenMeteoClient using mocked HTTP responses."""

from __future__ import annotations

import pytest
import requests
import responses

from weather.client import OpenMeteoClient
from weather.config import WeatherConfig
from weather.errors import ApiUnavailable, CityNotFound, InvalidResponse


@pytest.fixture()
def client(monkeypatch: pytest.MonkeyPatch) -> OpenMeteoClient:
    """Create a client with fast retry config and patched sleep."""
    monkeypatch.setattr("weather.client.time.sleep", lambda _s: None)
    cfg = WeatherConfig(timeout_seconds=2.0, max_retries=2, base_backoff_seconds=0.1)
    return OpenMeteoClient(config=cfg)


@responses.activate
def test_get_current_weather_success(client: OpenMeteoClient) -> None:
    responses.get(
        client.config.geocode_url,
        json={"results": [{"name": "London", "country": "United Kingdom", "latitude": 51.5, "longitude": -0.12}]},
        status=200,
    )
    responses.get(
        client.config.forecast_url,
        json={"current_weather": {"temperature": 14.2, "windspeed": 11.5, "weathercode": 3}},
        status=200,
    )
    report = client.get_current_weather("London")
    assert report.city == "London"
    assert report.temperature_c == 14.2
    assert report.weather_code == 3


@responses.activate
def test_city_not_found_raises(client: OpenMeteoClient) -> None:
    responses.get(client.config.geocode_url, json={"results": []}, status=200)
    with pytest.raises(CityNotFound):
        client.get_current_weather("NoSuchCityXYZ")


@responses.activate
def test_429_respects_retry_after_and_succeeds(
    client: OpenMeteoClient, monkeypatch: pytest.MonkeyPatch
) -> None:
    sleeps: list[float] = []
    monkeypatch.setattr("weather.client.time.sleep", lambda s: sleeps.append(s))
    responses.get(client.config.geocode_url, status=429, headers={"Retry-After": "1.5"})
    responses.get(
        client.config.geocode_url,
        json={"results": [{"name": "Paris", "country": "France", "latitude": 48.85, "longitude": 2.35}]},
        status=200,
    )
    responses.get(
        client.config.forecast_url,
        json={"current_weather": {"temperature": 18.0, "windspeed": 8.0, "weathercode": 1}},
        status=200,
    )
    report = client.get_current_weather("Paris")
    assert report.city == "Paris"
    assert sleeps == [1.5]


@responses.activate
def test_400_does_not_retry(client: OpenMeteoClient) -> None:
    responses.get(client.config.geocode_url, status=400)
    with pytest.raises(ApiUnavailable, match="Non-retryable"):
        client.get_current_weather("Berlin")
    assert len(responses.calls) == 1


@responses.activate
def test_503_exhausts_retries(client: OpenMeteoClient) -> None:
    for _ in range(3):
        responses.get(client.config.geocode_url, status=503)
    with pytest.raises(ApiUnavailable, match="503"):
        client.get_current_weather("Berlin")
    assert len(responses.calls) == 3


@responses.activate
def test_malformed_json_raises_invalid_response(client: OpenMeteoClient) -> None:
    responses.get(client.config.geocode_url, body="not-json", status=200)
    with pytest.raises(InvalidResponse):
        client.get_current_weather("Tokyo")


@responses.activate
def test_timeout_retries_then_raises_api_unavailable(client: OpenMeteoClient) -> None:
    for _ in range(3):
        responses.get(client.config.geocode_url, body=requests.Timeout("timed out"))
    with pytest.raises(ApiUnavailable, match="Request failed"):
        client.get_current_weather("Rome")
    assert len(responses.calls) == 3
