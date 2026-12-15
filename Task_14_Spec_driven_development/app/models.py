"""Data access and streak helpers for Habit Tracker API."""

from datetime import date, timedelta
import sqlite3
from typing import Any


def calculate_streak(checkin_dates: list[str], today: date | None = None) -> int:
    """Compute consecutive check-in days ending today or yesterday."""
    ref_day = today or date.today()
    date_set = set(checkin_dates)
    if ref_day.isoformat() in date_set:
        cursor = ref_day
    elif (ref_day - timedelta(days=1)).isoformat() in date_set:
        cursor = ref_day - timedelta(days=1)
    else:
        return 0

    streak = 0
    while cursor.isoformat() in date_set:
        streak += 1
        cursor -= timedelta(days=1)
    return streak


def get_habit_checkins(conn: sqlite3.Connection, habit_id: int) -> list[str]:
    """Return sorted ISO check-in dates for a habit."""
    rows = conn.execute(
        "SELECT checkin_date FROM checkins WHERE habit_id = ? ORDER BY checkin_date ASC",
        (habit_id,),
    ).fetchall()
    return [row["checkin_date"] for row in rows]


def serialize_habit(
    conn: sqlite3.Connection, row: sqlite3.Row, include_checkins: bool = False
) -> dict[str, Any]:
    """Convert a habit database row into API response dictionary."""
    dates = get_habit_checkins(conn, row["id"])
    payload: dict[str, Any] = {
        "id": row["id"],
        "name": row["name"],
        "created_at": row["created_at"],
        "current_streak": calculate_streak(dates),
    }
    if include_checkins:
        payload["checkins"] = dates
    return payload
