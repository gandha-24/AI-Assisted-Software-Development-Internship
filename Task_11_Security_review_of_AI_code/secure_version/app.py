"""Secure Login & Registration Backend - incrementally hardened."""

import os
import re
import sqlite3
import time
from typing import Any

from flask import Flask, jsonify, render_template_string, request, session
from werkzeug.security import check_password_hash, generate_password_hash

USERNAME_PATTERN = re.compile(r"^[a-zA-Z0-9_]{3,30}$")
MIN_PASSWORD_LEN = 10
MAX_PASSWORD_LEN = 128
MAX_FAILED_ATTEMPTS = 5
LOCKOUT_SECONDS = 300


def validate_credentials(payload: Any) -> tuple[str | None, str | None, str | None]:
    """Validate username, password, and JSON payload shape."""
    if not isinstance(payload, dict):
        return None, None, "Request body must be a JSON object."

    username = payload.get("username")
    password = payload.get("password")

    if not isinstance(username, str) or not USERNAME_PATTERN.match(username):
        return (
            None,
            None,
            "Username must be 3-30 characters (letters, digits, underscores only).",
        )

    if (
        not isinstance(password, str)
        or len(password) < MIN_PASSWORD_LEN
        or len(password) > MAX_PASSWORD_LEN
    ):
        return None, None, "Password must be 10-128 characters long."

    return username, password, None


def create_app(db_path: str = "secure_users.db") -> Flask:
    secret_key = os.environ.get("SECRET_KEY", "").strip()
    if not secret_key:
        raise RuntimeError(
            "SECRET_KEY environment variable is required. See .env.example."
        )

    app = Flask(__name__)
    app.config["SECRET_KEY"] = secret_key
    app.config["DEBUG"] = False
    app.config["SESSION_COOKIE_HTTPONLY"] = True
    app.config["SESSION_COOKIE_SAMESITE"] = "Lax"
    app.config["SESSION_COOKIE_SECURE"] = (
        os.environ.get("SESSION_COOKIE_SECURE", "false").lower() == "true"
    )
    conn = sqlite3.connect(db_path, check_same_thread=False)
    conn.execute(
        "CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY AUTOINCREMENT, username TEXT UNIQUE, password_hash TEXT)"
    )
    conn.commit()
    app.config["DB_CONN"] = conn
    failed_attempts: dict[str, list[float]] = {}
    locked_until: dict[str, float] = {}

    @app.get("/")
    def index():
        return render_template_string(
            """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Secure Login Demo</title>
  <style>
    body { font-family: system-ui, sans-serif; max-width: 380px; margin: 3rem auto; padding: 0 1rem; }
    label { display: block; margin-top: 0.75rem; font-weight: 600; }
    input { width: 100%; padding: 0.5rem; margin-top: 0.25rem; box-sizing: border-box; }
    button { margin-top: 1rem; padding: 0.6rem 1.2rem; cursor: pointer; }
    #status { margin-top: 1rem; font-weight: 500; }
  </style>
</head>
<body>
  <h1>Login</h1>
  <form id="login-form">
    <label for="username">Username</label>
    <input id="username" name="username" type="text" required minlength="3" maxlength="30">
    <label for="password">Password</label>
    <input id="password" name="password" type="password" required minlength="10" maxlength="128">
    <button type="submit">Sign In</button>
  </form>
  <p id="status" role="status"></p>
  <script>
    document.getElementById("login-form").addEventListener("submit", async (e) => {
      e.preventDefault();
      const statusEl = document.getElementById("status");
      const resp = await fetch("/login", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          username: document.getElementById("username").value,
          password: document.getElementById("password").value
        })
      });
      const data = await resp.json();
      statusEl.textContent = resp.ok ? data.message + " (" + data.username + ")" : data.error;
    });
  </script>
</body>
</html>"""
        ), 200

    @app.post("/register")
    def register():
        if not request.is_json:
            return jsonify({"error": "Content-Type must be application/json."}), 400
        payload = request.get_json(silent=True)
        username, password, err = validate_credentials(payload)
        if err is not None or username is None or password is None:
            return jsonify({"error": err}), 400

        password_hash = generate_password_hash(password, method="scrypt")
        try:
            conn.execute(
                "INSERT INTO users (username, password_hash) VALUES (?, ?)",
                (username, password_hash),
            )
            conn.commit()
        except sqlite3.IntegrityError:
            return jsonify({"error": "Username already exists"}), 400
        return jsonify({"message": "Registered", "username": username}), 201

    @app.post("/login")
    def login():
        if not request.is_json:
            return jsonify({"error": "Content-Type must be application/json."}), 400
        payload = request.get_json(silent=True)
        if not isinstance(payload, dict):
            return jsonify({"error": "Request body must be a JSON object."}), 400

        username = payload.get("username", "")
        password = payload.get("password", "")
        if not isinstance(username, str) or not isinstance(password, str):
            return jsonify({"error": "Invalid input format."}), 400
        if not username or not password or len(username) > 30 or len(password) > MAX_PASSWORD_LEN:
            return jsonify({"error": "Invalid input length."}), 400

        now = time.monotonic()
        if locked_until.get(username, 0.0) > now:
            return (
                jsonify({"error": "Too many failed login attempts. Try again later."}),
                429,
            )

        row = conn.execute(
            "SELECT id, username, password_hash FROM users WHERE username = ?",
            (username,),
        ).fetchone()
        if row is None or not check_password_hash(row[2], password):
            recent = [
                ts for ts in failed_attempts.get(username, []) if now - ts < LOCKOUT_SECONDS
            ]
            recent.append(now)
            failed_attempts[username] = recent
            if len(recent) >= MAX_FAILED_ATTEMPTS:
                locked_until[username] = now + LOCKOUT_SECONDS
            return jsonify({"error": "Invalid username or password"}), 401

        failed_attempts.pop(username, None)
        locked_until.pop(username, None)
        session["username"] = row[1]
        return jsonify({"message": "Logged in", "username": row[1]}), 200

    return app


if __name__ == "__main__":
    create_app().run(host="127.0.0.1", port=5000, debug=False)
