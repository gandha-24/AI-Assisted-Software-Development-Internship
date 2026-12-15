"""Entry-point wrapper delegating to weather.cli."""

from weather.cli import main

if __name__ == "__main__":
    raise SystemExit(main())
