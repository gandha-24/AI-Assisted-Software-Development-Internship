"""Authentication, rate-limiting, and cookie tests."""

from __future__ import annotations

from tests.conftest import extract_csrf


def test_register_login_logout_flow(client) -> None:
    reg_page = client.get("/register")
    csrf = extract_csrf(reg_page.data)
    res = client.post(
        "/register",
        data={"csrf_token": csrf, "username": "alice_1", "password": "strongpassword123"},
        follow_redirects=False,
    )
    assert res.status_code == 302

    login_page = client.get("/login")
    csrf = extract_csrf(login_page.data)
    res = client.post(
        "/login",
        data={"csrf_token": csrf, "username": "alice_1", "password": "strongpassword123"},
        follow_redirects=True,
    )
    assert res.status_code == 200
    assert b"My Study Tasks" in res.data

    logout_csrf = extract_csrf(res.data)
    out = client.post("/logout", data={"csrf_token": logout_csrf}, follow_redirects=False)
    assert out.status_code == 302


def test_duplicate_username_and_bad_validation_rejected(client) -> None:
    csrf = extract_csrf(client.get("/register").data)
    assert (
        client.post(
            "/register",
            data={"csrf_token": csrf, "username": "ab", "password": "short"},
        ).status_code
        == 400
    )
    assert (
        client.post(
            "/register",
            data={"csrf_token": csrf, "username": "bob_2", "password": "validpassword123"},
        ).status_code
        == 302
    )
    csrf2 = extract_csrf(client.get("/register").data)
    dup = client.post(
        "/register",
        data={"csrf_token": csrf2, "username": "bob_2", "password": "validpassword123"},
    )
    assert dup.status_code == 409


def test_login_rate_limiter_blocks_after_five_failures(client) -> None:
    csrf = extract_csrf(client.get("/register").data)
    client.post(
        "/register",
        data={"csrf_token": csrf, "username": "carol_3", "password": "validpassword123"},
    )
    login_csrf = extract_csrf(client.get("/login").data)
    for _ in range(5):
        r = client.post(
            "/login",
            data={"csrf_token": login_csrf, "username": "carol_3", "password": "wrongpassword"},
        )
        assert r.status_code == 401
    blocked = client.post(
        "/login",
        data={"csrf_token": login_csrf, "username": "carol_3", "password": "validpassword123"},
    )
    assert blocked.status_code == 429
