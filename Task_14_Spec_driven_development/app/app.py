"""Flask Habit Tracker API."""

from datetime import date
from pathlib import Path
import sqlite3

from flask import Flask, Response, jsonify, request

from app.db import DEFAULT_DB_PATH, get_connection, init_db
from app.models import serialize_habit

MAX_HABITS = 20
MAX_NAME_LEN = 50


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

    return app
