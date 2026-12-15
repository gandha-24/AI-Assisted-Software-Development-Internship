"""Security verification tests for secure_version/app.py."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from secure_version.app import create_app


@pytest.fixture()
def secure_client(monkeypatch):
    monkeypatch.setenv("SECRET_KEY", "test-only-random-secret-value-001")
    app = create_app(":memory:")
    app.config["TESTING"] = True
    client = app.test_client()
    client.post("/register", json={"username": "alice_demo", "password": "StrongPass!123"})
    return client, app


def test_sql_injection_blocked(secure_client) -> None:
    client, _ = secure_client
    r1 = client.post("/login", json={"username": "' OR '1'='1' --", "password": ""})
    assert r1.status_code in (400, 401)

    r2 = client.post("/login", json={"username": "alice_demo", "password": "' OR '1'='1"})
    assert r2.status_code == 401


def test_passwords_are_salted_hashed_in_db(secure_client) -> None:
    client, app = secure_client
    conn = app.config["DB_CONN"]
    row = conn.execute(
        "SELECT password_hash FROM users WHERE username = ?", ("alice_demo",)
    ).fetchone()
    assert row is not None
    assert row[0] != "StrongPass!123"
    assert row[0].startswith(("scrypt:", "pbkdf2:"))

    ok_login = client.post("/login", json={"username": "alice_demo", "password": "StrongPass!123"})
    assert ok_login.status_code == 200


@pytest.mark.parametrize(
    "payload",
    [
        {"username": "", "password": "StrongPass!123"},
        {"username": "ab", "password": "StrongPass!123"},
        {"username": "u" * 31, "password": "StrongPass!123"},
        {"username": "bad-user!", "password": "StrongPass!123"},
        {"username": "valid_user", "password": "short"},
        {"username": "valid_user", "password": "p" * 129},
    ],
)
def test_input_validation_rejects_empty_oversized_and_invalid_chars(secure_client, payload) -> None:
    client, _ = secure_client
    resp = client.post("/register", json=payload)
    assert resp.status_code == 400


def test_requires_json_content_type(secure_client) -> None:
    client, _ = secure_client
    r_reg = client.post("/register", data="username=a", content_type="text/plain")
    r_login = client.post("/login", data="username=a", content_type="text/plain")
    assert r_reg.status_code == 400
    assert r_login.status_code == 400


def test_missing_secret_key_raises_error_and_debug_is_off(monkeypatch, secure_client) -> None:
    _, app = secure_client
    assert app.debug is False

    monkeypatch.delenv("SECRET_KEY", raising=False)
    with pytest.raises(RuntimeError, match="SECRET_KEY"):
        create_app(":memory:")


def test_generic_login_error_prevents_enumeration(secure_client) -> None:
    client, _ = secure_client
    r_missing = client.post(
        "/login", json={"username": "unknown_user", "password": "SomePassword!123"}
    )
    r_wrong_pw = client.post(
        "/login", json={"username": "alice_demo", "password": "WrongPassword!123"}
    )
    assert r_missing.status_code == 401
    assert r_wrong_pw.status_code == 401
    assert r_missing.get_json() == {"error": "Invalid username or password"}
    assert r_wrong_pw.get_json() == {"error": "Invalid username or password"}


def test_brute_force_lockout_triggers(secure_client) -> None:
    client, _ = secure_client
    for _ in range(5):
        resp = client.post(
            "/login", json={"username": "alice_demo", "password": "WrongPassword!123"}
        )
        assert resp.status_code == 401

    locked_resp = client.post(
        "/login", json={"username": "alice_demo", "password": "StrongPass!123"}
    )
    assert locked_resp.status_code == 429
    assert "Too many failed login attempts" in locked_resp.get_json()["error"]


def test_session_cookie_flags_configured(monkeypatch, secure_client) -> None:
    client, app = secure_client
    assert app.config["SESSION_COOKIE_HTTPONLY"] is True
    assert app.config["SESSION_COOKIE_SAMESITE"] == "Lax"
    assert app.config["SESSION_COOKIE_SECURE"] is False

    resp = client.post(
        "/login", json={"username": "alice_demo", "password": "StrongPass!123"}
    )
    assert resp.status_code == 200
    set_cookie = resp.headers.get("Set-Cookie", "")
    assert "HttpOnly" in set_cookie
    assert "SameSite=Lax" in set_cookie

    monkeypatch.setenv("SESSION_COOKIE_SECURE", "true")
    secure_prod_app = create_app(":memory:")
    assert secure_prod_app.config["SESSION_COOKIE_SECURE"] is True


def test_home_serves_html_login_form(secure_client) -> None:
    client, _ = secure_client
    resp = client.get("/")
    assert resp.status_code == 200
    html = resp.get_data(as_text=True)
    assert "<form id=\"login-form\">" in html
    assert "fetch(\"/login\"" in html
