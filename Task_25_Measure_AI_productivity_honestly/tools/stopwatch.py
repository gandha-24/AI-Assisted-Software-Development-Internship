"""Tiny stopwatch CLI for logging human Feature B timing and bugs."""

from __future__ import annotations

import argparse
import csv
from datetime import datetime, timezone
from pathlib import Path

LOG_PATH = Path("docs/time_log.csv")


def append_event(event: str, feature: str = "feature_b", note: str = "") -> None:
    """Append a timestamped event row to docs/time_log.csv."""
    LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
    write_header = not LOG_PATH.exists()
    with LOG_PATH.open("a", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        if write_header:
            writer.writerow(["event", "timestamp", "feature", "note"])
        writer.writerow([event, datetime.now(timezone.utc).isoformat(), feature, note])


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Stopwatch for Feature B")
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("start", help="Log start timestamp")
    sub.add_parser("stop", help="Log stop timestamp")
    bug_p = sub.add_parser("note-bug", help="Log a bug found later")
    bug_p.add_argument("note", help="Short bug description")

    args = parser.parse_args(argv)
    append_event(args.cmd, note=getattr(args, "note", ""))
    print(f"Logged {args.cmd} to {LOG_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
