"""Security headers, CSRF rejection, health endpoint, and config tests."""

from __future__ import annotations

import pytest

from study_planner.config import load_config


def test_health_and_security_headers(client) -> None:
    res = client.get("/health")
    assert res.status_code == 200
    assert res.get_json() == {"status": "ok"}
    assert res.headers["X-Content-Type-Options"] == "nosniff"
    assert res.headers["X-Frame-Options"] == "DENY"
    assert "Content-Security-Policy" in res.headers


def test_missing_csrf_rejected_with_400(client) -> None:
    res = client.post("/register", data={"username": "no_csrf", "password": "validpassword123"})
    assert res.status_code == 400


def test_prod_config_requires_secret_key(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("SECRET_KEY", raising=False)
    with pytest.raises(RuntimeError, match="SECRET_KEY"):
        load_config(testing=False)


def test_unauthenticated_redirected_to_login(client) -> None:
    res = client.get("/", follow_redirects=False)
    assert res.status_code == 302
    assert "/login" in res.headers["Location"]
