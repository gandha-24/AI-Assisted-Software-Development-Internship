"""Regression tests for empty order list and log analyzer."""

from pathlib import Path

from app import average_order_value


def test_empty_orders_returns_zero_without_crashing() -> None:
    assert average_order_value([]) == 0.0


def test_non_empty_orders_average() -> None:
    assert average_order_value([120.0, 80.0]) == 100.0
