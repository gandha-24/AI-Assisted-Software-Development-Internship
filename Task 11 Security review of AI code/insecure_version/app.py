# INTENTIONALLY INSECURE - FOR LEARNING ONLY - DO NOT DEPLOY

import sqlite3
from flask import Flask, jsonify, request


def create_app(db_path: str = "insecure_users.db") -> Flask:
    app = Flask(__name__)
    app.config["SECRET_KEY"] = "hardcoded-dev-secret-123"
    conn = sqlite3.connect(db_path, check_same_thread=False)
    conn.execute(
        "CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY AUTOINCREMENT, username TEXT UNIQUE, password TEXT)"
    )
    conn.commit()
    app.config["DB_CONN"] = conn

    @app.post("/register")
    def register():
        data = request.get_json(silent=True) or {}
        username = data.get("username", "")
        password = data.get("password", "")
        # Insecure: f-string SQL and plain-text password storage, no validation.
        query = f"INSERT INTO users (username, password) VALUES ('{username}', '{password}')"
        try:
            conn.execute(query)
            conn.commit()
        except sqlite3.IntegrityError:
            return jsonify({"error": "Username already exists"}), 400
        return jsonify({"message": "Registered", "username": username}), 201

    @app.post("/login")
    def login():
        data = request.get_json(silent=True) or {}
        username = data.get("username", "")
        password = data.get("password", "")
        # Insecure: f-string SQL enables "' OR '1'='1" login bypass without password.
        row = conn.execute(
            f"SELECT id, username FROM users WHERE username = '{username}' AND password = '{password}'"
        ).fetchone()
        if row is not None:
            return jsonify({"message": "Logged in", "username": row[1]}), 200

        # Insecure: user enumeration leaks whether the username exists.
        user_row = conn.execute(
            f"SELECT id FROM users WHERE username = '{username}'"
        ).fetchone()
        if user_row is None:
            return jsonify({"error": "User not found"}), 401
        return jsonify({"error": "Wrong password"}), 401

    return app


if __name__ == "__main__":
    create_app().run(debug=True)
