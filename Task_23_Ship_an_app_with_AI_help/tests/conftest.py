"""Shared pytest fixtures for Study Planner."""

from __future__ import annotations

import re
from pathlib import Path

import pytest

from study_planner import create_app
from study_planner.auth import rate_limiter


@pytest.fixture()
def app(tmp_path: Path):
    """Create an isolated Study Planner Flask app per test."""
    rate_limiter._failures.clear()
    db_file = tmp_path / "planner.db"
    flask_app = create_app({"TESTING": True, "DATABASE_PATH": str(db_file)})
    yield flask_app


@pytest.fixture()
def client(app):
    """Return a Flask test client."""
    return app.test_client()


def extract_csrf(html_bytes: bytes) -> str:
    """Extract csrf_token hidden input value from rendered HTML."""
    match = re.search(r'name="csrf_token"\s+value="([^"]+)"', html_bytes.decode("utf-8"))
    assert match, "csrf_token hidden input not found"
    return match.group(1)
