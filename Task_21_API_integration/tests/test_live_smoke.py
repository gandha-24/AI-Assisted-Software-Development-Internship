"""Optional live smoke test against the real Open-Meteo API."""

from __future__ import annotations

import pytest

from weather.client import OpenMeteoClient


@pytest.mark.live
def test_live_open_meteo_london() -> None:
    report = OpenMeteoClient().get_current_weather("London")
    assert report.city.lower() == "london"
    assert -60.0 < report.temperature_c < 60.0
