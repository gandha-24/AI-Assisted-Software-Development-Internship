"""Command-line interface for the Open-Meteo weather client."""

from __future__ import annotations

import argparse
import sys

from weather.client import OpenMeteoClient
from weather.errors import WeatherError


def main(argv: list[str] | None = None) -> int:
    """Run the weather CLI and print formatted output."""
    parser = argparse.ArgumentParser(description="Fetch current weather via Open-Meteo")
    parser.add_argument("city", help="City name, e.g. London")
    args = parser.parse_args(argv)

    client = OpenMeteoClient()
    try:
        report = client.get_current_weather(args.city)
    except WeatherError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    print(
        f"{report.city} ({report.country}) "
        f"[{report.latitude:.2f}, {report.longitude:.2f}]: "
        f"{report.temperature_c} C, wind {report.windspeed_kmh} km/h, code {report.weather_code}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
