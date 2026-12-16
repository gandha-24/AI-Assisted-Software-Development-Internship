"""Regression tests for empty order list and log analyzer."""

from pathlib import Path

from analyze_log import analyze_log
from app import average_order_value


def test_empty_orders_returns_zero_without_crashing() -> None:
    assert average_order_value([]) == 0.0


def test_non_empty_orders_average() -> None:
    assert average_order_value([120.0, 80.0]) == 100.0


def test_analyze_sample_log() -> None:
    summary = analyze_log(Path("sample_app.log"))
    assert summary["error_count"] == 5
    assert summary["first_error_time"] == "2026-11-10 09:12:03,016"
    assert summary["last_error_time"] == "2026-11-10 09:12:03,016"
