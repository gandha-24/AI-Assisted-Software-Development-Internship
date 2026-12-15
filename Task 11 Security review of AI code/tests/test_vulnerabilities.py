"""Tests demonstrating real vulnerabilities in insecure_version/app.py."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from insecure_version.app import create_app


@pytest.fixture()
def insecure_client():
    app = create_app(":memory:")
    app.config["TESTING"] = True
    client = app.test_client()
    client.post("/register", json={"username": "alice_demo", "password": "DemoPass!123"})
    return client, app.config["DB_CONN"]


def test_sql_injection_logs_in_without_password(insecure_client) -> None:
    client, _ = insecure_client
    response = client.post(
        "/login",
        json={"username": "' OR '1'='1' --", "password": ""},
    )
    assert response.status_code == 200
    assert response.get_json()["message"] == "Logged in"

    # Also succeeds with "' OR '1'='1" in password field without knowing real password.
    response2 = client.post(
        "/login",
        json={"username": "alice_demo", "password": "' OR '1'='1"},
    )
    assert response2.status_code == 200


def test_database_stores_plaintext_passwords(insecure_client) -> None:
    _, conn = insecure_client
    row = conn.execute(
        "SELECT password FROM users WHERE username = ?", ("alice_demo",)
    ).fetchone()
    assert row is not None
    assert row[0] == "DemoPass!123"


def test_empty_and_oversized_input_accepted(insecure_client) -> None:
    client, _ = insecure_client
    empty_resp = client.post("/register", json={"username": "", "password": ""})
    assert empty_resp.status_code == 201

    huge_resp = client.post(
        "/register",
        json={"username": "u" * 500, "password": "p" * 500},
    )
    assert huge_resp.status_code == 201


def test_user_enumeration_via_different_error_messages(insecure_client) -> None:
    client, _ = insecure_client
    missing_resp = client.post("/login", json={"username": "nobody", "password": "x"})
    wrong_pw_resp = client.post("/login", json={"username": "alice_demo", "password": "wrong"})
    assert missing_resp.get_json()["error"] == "User not found"
    assert wrong_pw_resp.get_json()["error"] == "Wrong password"
