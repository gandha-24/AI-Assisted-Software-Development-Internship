"""Pytest suite for Campus Lost and Found: auth, validation, authorization, CSRF, search, health."""

from __future__ import annotations

import re
from pathlib import Path

import pytest

from app import create_app
from app.config import load_config


@pytest.fixture()
def flask_app(tmp_path: Path):
    return create_app({"TESTING": True, "DATABASE_PATH": str(tmp_path / "laf.db")})


@pytest.fixture()
def client(flask_app):
    return flask_app.test_client()


def _csrf(html_bytes: bytes) -> str:
    m = re.search(r'name="csrf_token"\s+value="([^"]+)"', html_bytes.decode("utf-8"))
    assert m
    return m.group(1)


def _register_and_login(client, username: str, password: str = "validpass123") -> None:
    c1 = _csrf(client.get("/register").data)
    client.post("/register", data={"csrf_token": c1, "username": username, "password": password})
    c2 = _csrf(client.get("/login").data)
    res = client.post(
        "/login",
        data={"csrf_token": c2, "username": username, "password": password},
        follow_redirects=True,
    )
    assert res.status_code == 200


def test_health_and_security_headers(client) -> None:
    res = client.get("/health")
    assert res.status_code == 200
    assert res.get_json() == {"status": "ok"}
    assert res.headers["X-Content-Type-Options"] == "nosniff"
    assert res.headers["X-Frame-Options"] == "DENY"


def test_auth_validation_and_generic_login_error(client) -> None:
    c = _csrf(client.get("/register").data)
    bad = client.post("/register", data={"csrf_token": c, "username": "x", "password": "123"})
    assert bad.status_code == 400

    c2 = _csrf(client.get("/login").data)
    fail = client.post("/login", data={"csrf_token": c2, "username": "nobody", "password": "wrongpassword"})
    assert fail.status_code == 401
    assert b"Invalid username or password" in fail.data


def test_csrf_and_prod_secret_key_enforced(client, monkeypatch: pytest.MonkeyPatch) -> None:
    assert client.post("/register", data={"username": "nocsrf", "password": "validpass123"}).status_code == 400
    monkeypatch.delenv("SECRET_KEY", raising=False)
    with pytest.raises(RuntimeError, match="SECRET_KEY"):
        load_config(testing=False)


def test_create_search_filter_edit_return_and_authorization(flask_app) -> None:
    c1 = flask_app.test_client()
    _register_and_login(c1, "alice_1")
    csrf1 = _csrf(c1.get("/items/new").data)
    created = c1.post(
        "/items/new",
        data={
            "csrf_token": csrf1,
            "kind": "lost",
            "title": "Blue Calculator",
            "category": "electronics",
            "description": "Casio fx-991ES left in Hall B",
            "item_date": "2026-12-01",
            "location": "Hall B",
        },
        follow_redirects=True,
    )
    assert b"Blue Calculator" in created.data

    # Search and filter
    assert b"Blue Calculator" in c1.get("/?q=Casio&kind=lost&category=electronics&status=open").data
    assert b"Blue Calculator" not in c1.get("/?kind=found").data

    # User B cannot edit, mark returned, or delete User A's post
    c2 = flask_app.test_client()
    _register_and_login(c2, "bob_2")
    csrf2 = _csrf(c2.get("/items/new").data)
    assert c2.get("/items/1/edit").status_code == 403
    assert c2.post("/items/1/return", data={"csrf_token": csrf2}).status_code == 403
    assert c2.post("/items/1/delete", data={"csrf_token": csrf2}).status_code == 403

    # Owner marks returned and deletes
    c1_csrf = _csrf(c1.get("/items/1/edit").data)
    c1.post("/items/1/return", data={"csrf_token": c1_csrf})
    assert b"RETURNED" in c1.get("/?status=returned").data
    c1.post("/items/1/delete", data={"csrf_token": c1_csrf})
    assert b"No matching items found" in c1.get("/").data
