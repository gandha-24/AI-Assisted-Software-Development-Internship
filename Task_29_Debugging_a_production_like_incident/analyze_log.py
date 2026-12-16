"""Log analyzer for sample_app.log reporting level counts and error timestamps."""

from __future__ import annotations

import re
import sys
from collections import Counter
from pathlib import Path

LOG_LINE_RE = re.compile(r"^(\d{4}-\d{2}-\d{2}\s+\d{2}:\d{2}:\d{2},\d{3})\s+(INFO|WARNING|ERROR)\s+(.*)$")


def analyze_log(log_path: Path) -> dict[str, object]:
    """Parse log lines and summarize error counts and first/last error timestamps."""
    counts: Counter[str] = Counter()
    error_times: list[str] = []
    for raw in log_path.read_text(encoding="utf-8").splitlines():
        match = LOG_LINE_RE.match(raw.strip())
        if not match:
            continue
        ts, level, _msg = match.groups()
        counts[level] += 1
        if level == "ERROR":
            error_times.append(ts)
    return {
        "counts": dict(counts),
        "error_count": counts["ERROR"],
        "first_error_time": error_times[0] if error_times else None,
        "last_error_time": error_times[-1] if error_times else None,
    }


def main(argv: list[str] | None = None) -> int:
    target = Path(argv[0]) if argv else Path("sample_app.log")
    summary = analyze_log(target)
    print(f"Log file: {target}")
    print(f"Level counts: {summary['counts']}")
    print(f"Error count: {summary['error_count']}")
    print(f"First error time: {summary['first_error_time']}")
    print(f"Last error time: {summary['last_error_time']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
