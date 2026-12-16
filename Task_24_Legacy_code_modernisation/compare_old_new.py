"""Compare legacy vs modern output across all sample inputs and flag differences."""

from __future__ import annotations

from pathlib import Path

from legacy.inventory_report import run_legacy
from modern.inventory_report import run_modern

DATA_DIR = Path(__file__).resolve().parent / "data"

CASES = [
    ("sample_inventory.csv (default)", str(DATA_DIR / "sample_inventory.csv"), "", False, False),
    ("sample_inventory.csv (--zero)", str(DATA_DIR / "sample_inventory.csv"), "", True, False),
    ("sample_inventory.csv (--cat stationery)", str(DATA_DIR / "sample_inventory.csv"), "stationery", False, False),
    ("sample_inventory.csv (--tax)", str(DATA_DIR / "sample_inventory.csv"), "", False, True),
    ("edge_cases.csv (default)", str(DATA_DIR / "edge_cases.csv"), "", False, False),
    ("edge_cases.csv (--zero)", str(DATA_DIR / "edge_cases.csv"), "", True, False),
    ("missing.csv", str(DATA_DIR / "missing.csv"), "", False, False),
]


def main() -> int:
    identical = 0
    intentional = 0
    unexpected = 0

    for label, path, cat, zero, tax in CASES:
        old = run_legacy(path, cat, zero, tax)
        new = run_modern(path, cat, zero, tax)
        if old == new:
            identical += 1
            print(f"[IDENTICAL] {label}")
        elif "edge_cases.csv" in label and new == old.replace("net=$1.00", "net=$1.01").replace("$43.00", "$43.01"):
            intentional += 1
            print(f"[INTENTIONAL BC-01] {label}: Decimal rounding 1.00 -> 1.01")
        else:
            unexpected += 1
            print(f"[UNEXPECTED] {label}")

    print(f"\nSummary: identical={identical}, intentionally_different={intentional}, unexpectedly_different={unexpected}")
    return 0 if unexpected == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
