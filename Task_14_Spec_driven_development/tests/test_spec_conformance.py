"""Spec conformance tests derived directly from SPEC.md (AC-01 to AC-22)."""

from datetime import date, timedelta
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from app.app import create_app


@pytest.fixture()
def client():
    app = create_app(":memory:")
    app.config["TESTING"] = True
    return app.test_client(), app.config["DB_CONN"]


def test_ac_01_create_habit_success(client) -> None:
    c, _ = client
    resp = c.post("/habits", json={"name": "Read"})
    assert resp.status_code == 201
    data = resp.get_json()
    assert data["id"] == 1
    assert data["name"] == "Read"
    assert data["created_at"] == date.today().isoformat()
    assert data["current_streak"] == 0


def test_ac_02_create_habit_trims_whitespace(client) -> None:
    c, _ = client
    resp = c.post("/habits", json={"name": "  Morning Walk  "})
    assert resp.status_code == 201
    assert resp.get_json()["name"] == "Morning Walk"


def test_ac_03_create_habit_boundary_lengths_1_and_50(client) -> None:
    c, _ = client
    r1 = c.post("/habits", json={"name": "X"})
    r50 = c.post("/habits", json={"name": "A" * 50})
    assert r1.status_code == 201
    assert r50.status_code == 201


def test_ac_04_create_habit_rejects_empty_and_over_50_chars(client) -> None:
    c, _ = client
    for bad_name in ("", "   ", "B" * 51, 123):
        resp = c.post("/habits", json={"name": bad_name})
        assert resp.status_code == 400
        assert resp.get_json()["code"] == "INVALID_NAME"


def test_ac_05_create_habit_rejects_non_json(client) -> None:
    c, _ = client
    resp = c.post("/habits", data="name=Read", content_type="text/plain")
    assert resp.status_code == 400
    assert resp.get_json()["code"] == "INVALID_JSON"


def test_ac_06_create_habit_rejects_case_insensitive_duplicate(client) -> None:
    c, _ = client
    assert c.post("/habits", json={"name": "Read"}).status_code == 201
    dup = c.post("/habits", json={"name": "  read  "})
    assert dup.status_code == 409
    assert dup.get_json()["code"] == "DUPLICATE_HABIT"


def test_ac_07_create_habit_enforces_max_20_habits(client) -> None:
    c, _ = client
    for i in range(20):
        assert c.post("/habits", json={"name": f"Habit {i + 1}"}).status_code == 201
    over = c.post("/habits", json={"name": "Habit 21"})
    assert over.status_code == 400
    assert over.get_json()["code"] == "MAX_HABITS_REACHED"


def test_ac_08_list_habits_returns_list_and_count(client) -> None:
    c, _ = client
    c.post("/habits", json={"name": "Drink Water"})
    resp = c.get("/habits")
    assert resp.status_code == 200
    data = resp.get_json()
    assert data["count"] == 1
    assert len(data["habits"]) == 1


def test_ac_09_get_habit_detail_includes_sorted_checkins(client) -> None:
    c, _ = client
    c.post("/habits", json={"name": "Stretch"})
    d_yest = (date.today() - timedelta(days=1)).isoformat()
    d_today = date.today().isoformat()
    c.post("/habits/1/checkins", json={"date": d_today})
    c.post("/habits/1/checkins", json={"date": d_yest})
    resp = c.get("/habits/1")
    assert resp.status_code == 200
    data = resp.get_json()
    assert data["checkins"] == [d_yest, d_today]
    assert data["current_streak"] == 2


def test_ac_10_get_nonexistent_habit_returns_404(client) -> None:
    c, _ = client
    resp = c.get("/habits/999")
    assert resp.status_code == 404
    assert resp.get_json()["code"] == "HABIT_NOT_FOUND"


def test_ac_11_checkin_with_date_returns_201(client) -> None:
    c, _ = client
    c.post("/habits", json={"name": "Journal"})
    today_str = date.today().isoformat()
    resp = c.post("/habits/1/checkins", json={"date": today_str})
    assert resp.status_code == 201
    assert resp.get_json() == {"habit_id": 1, "date": today_str, "current_streak": 1}


def test_ac_12_checkin_without_date_defaults_to_today(client) -> None:
    c, _ = client
    c.post("/habits", json={"name": "Meditate"})
    resp = c.post("/habits/1/checkins", json={})
    assert resp.status_code == 201
    assert resp.get_json()["date"] == date.today().isoformat()


def test_ac_13_checkin_nonexistent_habit_returns_404(client) -> None:
    c, _ = client
    resp = c.post("/habits/404/checkins", json={})
    assert resp.status_code == 404
    assert resp.get_json()["code"] == "HABIT_NOT_FOUND"


def test_ac_14_checkin_rejects_malformed_or_non_padded_dates(client) -> None:
    c, _ = client
    c.post("/habits", json={"name": "Walk"})
    for bad_date in ("2026-13-01", "15-12-2026", "2026-1-5", "today"):
        resp = c.post("/habits/1/checkins", json={"date": bad_date})
        assert resp.status_code == 400
        assert resp.get_json()["code"] == "INVALID_DATE"


def test_ac_15_checkin_rejects_future_date(client) -> None:
    c, _ = client
    c.post("/habits", json={"name": "Code"})
    tomorrow = (date.today() + timedelta(days=1)).isoformat()
    resp = c.post("/habits/1/checkins", json={"date": tomorrow})
    assert resp.status_code == 400
    assert resp.get_json()["code"] == "FUTURE_DATE"


def test_ac_16_checkin_rejects_duplicate_date(client) -> None:
    c, _ = client
    c.post("/habits", json={"name": "Run"})
    today_str = date.today().isoformat()
    assert c.post("/habits/1/checkins", json={"date": today_str}).status_code == 201
    dup = c.post("/habits/1/checkins", json={"date": today_str})
    assert dup.status_code == 409
    assert dup.get_json()["code"] == "DUPLICATE_CHECKIN"


def test_ac_17_streak_counts_consecutive_days_ending_today(client) -> None:
    c, _ = client
    c.post("/habits", json={"name": "Study"})
    for offset in (2, 1, 0):
        d = (date.today() - timedelta(days=offset)).isoformat()
        c.post("/habits/1/checkins", json={"date": d})
    assert c.get("/habits/1").get_json()["current_streak"] == 3


def test_ac_18_streak_alive_when_checked_in_yesterday_not_today(client) -> None:
    c, _ = client
    c.post("/habits", json={"name": "Read Notes"})
    for offset in (2, 1):
        d = (date.today() - timedelta(days=offset)).isoformat()
        c.post("/habits/1/checkins", json={"date": d})
    assert c.get("/habits/1").get_json()["current_streak"] == 2


def test_ac_19_streak_resets_across_gap_day(client) -> None:
    c, _ = client
    c.post("/habits", json={"name": "Practice"})
    c.post("/habits/1/checkins", json={"date": (date.today() - timedelta(days=3)).isoformat()})
    c.post("/habits/1/checkins", json={"date": date.today().isoformat()})
    assert c.get("/habits/1").get_json()["current_streak"] == 1


def test_ac_20_delete_habit_cascades_checkins(client) -> None:
    c, conn = client
    c.post("/habits", json={"name": "Temp Habit"})
    c.post("/habits/1/checkins", json={})
    resp = c.delete("/habits/1")
    assert resp.status_code == 200
    assert resp.get_json() == {"deleted": 1}
    assert conn.execute("SELECT COUNT(*) FROM checkins").fetchone()[0] == 0


def test_ac_21_delete_nonexistent_habit_returns_404_with_code(client) -> None:
    c, _ = client
    resp = c.delete("/habits/999")
    assert resp.status_code == 404
    assert resp.get_json()["code"] == "HABIT_NOT_FOUND"


def test_ac_22_error_responses_include_error_and_code_keys(client) -> None:
    c, _ = client
    for resp in (
        c.post("/habits", json={"name": ""}),
        c.get("/habits/999"),
        c.delete("/habits/999"),
    ):
        body = resp.get_json()
        assert "error" in body and "code" in body
