"""Pytest unit tests for python/app.py."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from python.app import (
    big_factorial,
    check_truthiness,
    date_add_and_weekday,
    float_sum_format,
    int_div_mod,
    object_key_order_and_lookup,
    round_half,
    sort_mixed_case_strings,
    sort_numbers,
    split_and_trim,
    unicode_length_and_reverse,
)


def test_math_and_rounding_utilities() -> None:
    assert int_div_mod(-7, 3) == {"quotient": -3, "remainder": 2}
    assert round_half(2.5) == 2
    assert round_half(3.5) == 4
    assert float_sum_format(0.1, 0.2) == {"formatted": "0.30", "rounded2": 0.3}
    assert big_factorial(25) == "15511210043330985984000000"


def test_string_sorting_and_unicode() -> None:
    assert split_and_trim("  alpha   beta\tgamma  ") == ["alpha", "beta", "gamma"]
    assert split_and_trim("a, b, , c", ",") == ["a", "b", "c"]
    assert unicode_length_and_reverse("🚀ab") == {"length": 3, "reversed": "ba🚀"}
    assert sort_mixed_case_strings(["banana", "Apple", "cherry"]) == ["Apple", "banana", "cherry"]
    assert sort_numbers([10, 2, -5, 1, 20]) == [-5, 1, 2, 10, 20]


def test_dates_objects_truthiness_and_validation() -> None:
    assert date_add_and_weekday("2026-03-08", 2) == {"date": "2026-03-10", "weekday": "Tuesday"}
    assert object_key_order_and_lookup([["2", "two"], ["1", "one"], ["x", "ex"]], "1") == {
        "keys": ["2", "1", "x"],
        "found": "one",
    }
    assert check_truthiness([]) is False
    assert check_truthiness("0") is True
    assert check_truthiness(0) is False

    with pytest.raises(ValueError):
        int_div_mod(5, 0)
    with pytest.raises(ValueError):
        date_add_and_weekday("2026-02-30", 1)
    with pytest.raises(ValueError):
        big_factorial(-1)
