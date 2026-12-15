"""Study tasks CRUD and cross-user authorization tests."""

from __future__ import annotations

from tests.conftest import extract_csrf


def _register_and_login(client, username: str, password: str = "validpassword123") -> str:
    csrf = extract_csrf(client.get("/register").data)
    client.post("/register", data={"csrf_token": csrf, "username": username, "password": password})
    l_csrf = extract_csrf(client.get("/login").data)
    page = client.post(
        "/login",
        data={"csrf_token": l_csrf, "username": username, "password": password},
        follow_redirects=True,
    )
    return extract_csrf(page.data)


def test_create_toggle_delete_own_task(client) -> None:
    csrf = _register_and_login(client, "user_a")
    res = client.post(
        "/tasks/create",
        data={"csrf_token": csrf, "title": "Read Ch 3", "due_date": "2026-11-01", "priority": "high"},
        follow_redirects=True,
    )
    assert res.status_code == 200
    assert b"Read Ch 3" in res.data

    t_csrf = extract_csrf(res.data)
    toggled = client.post("/tasks/1/toggle", data={"csrf_token": t_csrf}, follow_redirects=True)
    assert toggled.status_code == 200
    assert b"Undo" in toggled.data

    d_csrf = extract_csrf(toggled.data)
    deleted = client.post("/tasks/1/delete", data={"csrf_token": d_csrf}, follow_redirects=True)
    assert deleted.status_code == 200
    assert b"No study tasks yet" in deleted.data


def test_cross_user_task_access_returns_403(app) -> None:
    c1 = app.test_client()
    csrf1 = _register_and_login(c1, "owner_1")
    c1.post(
        "/tasks/create",
        data={"csrf_token": csrf1, "title": "Private note", "due_date": "2026-11-02", "priority": "low"},
    )

    c2 = app.test_client()
    csrf2 = _register_and_login(c2, "other_2")
    assert c2.post("/tasks/1/toggle", data={"csrf_token": csrf2}).status_code == 403
    assert c2.post("/tasks/1/delete", data={"csrf_token": csrf2}).status_code == 403
    assert c2.post("/tasks/999/delete", data={"csrf_token": csrf2}).status_code == 404


def test_invalid_task_input_returns_400(client) -> None:
    csrf = _register_and_login(client, "user_b")
    res = client.post(
        "/tasks/create",
        data={"csrf_token": csrf, "title": "   ", "due_date": "not-a-date", "priority": "urgent"},
    )
    assert res.status_code == 400
