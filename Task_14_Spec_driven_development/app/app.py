"""Flask Habit Tracker API."""

from datetime import date, datetime
from pathlib import Path
import re
import sqlite3

from flask import Flask, Response, jsonify, request

from app.db import DEFAULT_DB_PATH, get_connection, init_db
from app.models import calculate_streak, get_habit_checkins, serialize_habit

MAX_HABITS = 20
MAX_NAME_LEN = 50
STRICT_DATE_PATTERN = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def create_app(db_path: Path | str = DEFAULT_DB_PATH) -> Flask:
    """Create and configure the Habit Tracker Flask app."""
    app = Flask(__name__)
    conn = get_connection(db_path)
    init_db(conn)
    app.config["DB_CONN"] = conn

    @app.post("/habits")
    def create_habit() -> tuple[Response, int]:
        if not request.is_json:
            return jsonify({"error": "Request must be JSON.", "code": "INVALID_JSON"}), 400
        payload = request.get_json(silent=True)
        if not isinstance(payload, dict):
            return jsonify({"error": "Request body must be a JSON object.", "code": "INVALID_JSON"}), 400

        name = payload.get("name")
        if not isinstance(name, str):
            return jsonify({"error": "Habit name must be a string.", "code": "INVALID_NAME"}), 400
        clean_name = name.strip()
        if not clean_name or len(clean_name) > MAX_NAME_LEN:
            return jsonify({"error": "Habit name must be 1 to 50 characters.", "code": "INVALID_NAME"}), 400

        count = conn.execute("SELECT COUNT(*) FROM habits").fetchone()[0]
        if count >= MAX_HABITS:
            return jsonify({"error": "Maximum of 20 habits reached.", "code": "MAX_HABITS_REACHED"}), 400

        existing = conn.execute(
            "SELECT id FROM habits WHERE LOWER(name) = LOWER(?)", (clean_name,)
        ).fetchone()
        if existing is not None:
            return jsonify({"error": "Habit already exists.", "code": "DUPLICATE_HABIT"}), 409

        today_str = date.today().isoformat()
        try:
            cursor = conn.execute(
                "INSERT INTO habits (name, created_at) VALUES (?, ?)",
                (clean_name, today_str),
            )
            conn.commit()
        except sqlite3.IntegrityError:
            return jsonify({"error": "Habit already exists.", "code": "DUPLICATE_HABIT"}), 409

        row = conn.execute("SELECT * FROM habits WHERE id = ?", (cursor.lastrowid,)).fetchone()
        return jsonify(serialize_habit(conn, row)), 201

    @app.get("/habits")
    def list_habits() -> tuple[Response, int]:
        rows = conn.execute("SELECT * FROM habits ORDER BY id ASC").fetchall()
        habits = [serialize_habit(conn, row) for row in rows]
        return jsonify({"habits": habits, "count": len(habits)}), 200

    @app.get("/habits/<int:habit_id>")
    def get_habit(habit_id: int) -> tuple[Response, int]:
        row = conn.execute("SELECT * FROM habits WHERE id = ?", (habit_id,)).fetchone()
        if row is None:
            return jsonify({"error": "Habit not found.", "code": "HABIT_NOT_FOUND"}), 404
        return jsonify(serialize_habit(conn, row, include_checkins=True)), 200

    @app.delete("/habits/<int:habit_id>")
    def delete_habit(habit_id: int) -> tuple[Response, int]:
        row = conn.execute("SELECT * FROM habits WHERE id = ?", (habit_id,)).fetchone()
        if row is None:
            return jsonify({"error": "Habit not found.", "code": "HABIT_NOT_FOUND"}), 404
        conn.execute("DELETE FROM habits WHERE id = ?", (habit_id,))
        conn.commit()
        return jsonify({"deleted": habit_id}), 200

    @app.post("/habits/<int:habit_id>/checkins")
    def create_checkin(habit_id: int) -> tuple[Response, int]:
        habit = conn.execute("SELECT * FROM habits WHERE id = ?", (habit_id,)).fetchone()
        if habit is None:
            return jsonify({"error": "Habit not found.", "code": "HABIT_NOT_FOUND"}), 404

        if request.data and not request.is_json:
            return jsonify({"error": "Request must be JSON.", "code": "INVALID_JSON"}), 400
        payload = request.get_json(silent=True) if request.is_json else {}
        if payload is None:
            return jsonify({"error": "Invalid JSON body.", "code": "INVALID_JSON"}), 400
        if not isinstance(payload, dict):
            return jsonify({"error": "Request body must be a JSON object.", "code": "INVALID_JSON"}), 400

        raw_date = payload.get("date")
        if raw_date is None:
            checkin_date = date.today().isoformat()
        else:
            if not isinstance(raw_date, str) or not STRICT_DATE_PATTERN.match(raw_date):
                return jsonify({"error": "Date must be YYYY-MM-DD.", "code": "INVALID_DATE"}), 400
            try:
                parsed = datetime.strptime(raw_date, "%Y-%m-%d").date()
            except ValueError:
                return jsonify({"error": "Date must be YYYY-MM-DD.", "code": "INVALID_DATE"}), 400
            if parsed > date.today():
                return jsonify({"error": "Future check-in dates are not allowed.", "code": "FUTURE_DATE"}), 400
            checkin_date = parsed.isoformat()

        try:
            conn.execute(
                "INSERT INTO checkins (habit_id, checkin_date) VALUES (?, ?)",
                (habit_id, checkin_date),
            )
            conn.commit()
        except sqlite3.IntegrityError:
            return jsonify({"error": "Already checked in for this date.", "code": "DUPLICATE_CHECKIN"}), 409

        dates = get_habit_checkins(conn, habit_id)
        return (
            jsonify(
                {
                    "habit_id": habit_id,
                    "date": checkin_date,
                    "current_streak": calculate_streak(dates),
                }
            ),
            201,
        )

    return app
