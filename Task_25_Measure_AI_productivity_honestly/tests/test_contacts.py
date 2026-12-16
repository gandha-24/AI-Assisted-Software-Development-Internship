"""Shared pytest suite running tests/shared_cases.json against Feature A (and B if implemented)."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from feature_a_with_ai import validate_contacts as validate_a
from feature_b_without_ai import validate_contacts as validate_b

CASES = json.loads((Path(__file__).resolve().parent / "shared_cases.json").read_text(encoding="utf-8"))


@pytest.mark.parametrize("case", CASES, ids=[c["name"] for c in CASES])
def test_feature_a_shared_cases(case: dict) -> None:
    valid, invalid = validate_a(case["input"])
    assert len(valid) == case["expected_valid_count"]
    assert len(invalid) == case["expected_invalid_count"]
    if "expected_first_email" in case:
        assert valid[0]["email"] == case["expected_first_email"]
    if "expected_first_phone" in case:
        assert valid[0]["phone"] == case["expected_first_phone"]


def test_feature_b_stub_or_implemented() -> None:
    try:
        valid, invalid = validate_b(CASES[0]["input"])
    except NotImplementedError:
        pytest.skip("Feature B is still a human stub")
    assert len(valid) == CASES[0]["expected_valid_count"]
    assert len(invalid) == CASES[0]["expected_invalid_count"]
