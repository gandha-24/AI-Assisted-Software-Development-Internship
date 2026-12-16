"""Equivalence tests comparing modern/inventory_report.py against legacy."""

from __future__ import annotations

from pathlib import Path

from legacy.inventory_report import run_legacy
from modern.inventory_report import run_modern

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def test_modern_matches_legacy_on_sample_inventory() -> None:
    path = str(DATA_DIR / "sample_inventory.csv")
    assert run_modern(path) == run_legacy(path)
    assert run_modern(path, include_zero=True) == run_legacy(path, include_zero=True)
    assert run_modern(path, cat_filter="stationery") == run_legacy(path, cat_filter="stationery")
    assert run_modern(path, apply_tax=True) == run_legacy(path, apply_tax=True)


def test_modern_matches_legacy_on_edge_cases() -> None:
    path = str(DATA_DIR / "edge_cases.csv")
    assert run_modern(path) == run_legacy(path)
    assert run_modern(path, include_zero=True) == run_legacy(path, include_zero=True)


def test_modern_matches_legacy_on_missing_file() -> None:
    path = str(DATA_DIR / "missing.csv")
    assert run_modern(path) == run_legacy(path)
