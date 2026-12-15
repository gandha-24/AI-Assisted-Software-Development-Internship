"""Authentication blueprint: register, login, logout."""

from __future__ import annotations

import sqlite3
from datetime import datetime, timezone

from flask import Blueprint, flash, redirect, render_template, request, session, url_for
from werkzeug.security import check_password_hash, generate_password_hash

from study_planner.db import get_db
from study_planner.security import (
    LoginRateLimiter,
    validate_password,
    validate_username,
    verify_csrf_token,
)

auth_bp = Blueprint("auth", __name__)
rate_limiter = LoginRateLimiter(max_attempts=5, window_seconds=300)


@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    """Register a new user account."""
    if request.method == "POST":
        verify_csrf_token()
        try:
            username = validate_username(request.form.get("username", ""))
            password = validate_password(request.form.get("password", ""))
        except ValueError as exc:
            flash(str(exc), "error")
            return render_template("register.html"), 400

        db = get_db()
        try:
            db.execute(
                "INSERT INTO users (username, password_hash, created_at) VALUES (?, ?, ?)",
                (
                    username,
                    generate_password_hash(password),
                    datetime.now(timezone.utc).isoformat(),
                ),
            )
            db.commit()
        except sqlite3.IntegrityError:
            flash("Username already taken", "error")
            return render_template("register.html"), 409

        flash("Account created. Please log in.", "success")
        return redirect(url_for("auth.login"))
    return render_template("register.html")


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    """Authenticate an existing user."""
    if request.method == "POST":
        verify_csrf_token()
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        limiter_key = f"{request.remote_addr or 'local'}:{username}"

        if rate_limiter.is_blocked(limiter_key):
            flash("Too many failed login attempts. Try again later.", "error")
            return render_template("login.html"), 429

        db = get_db()
        user = db.execute(
            "SELECT id, username, password_hash FROM users WHERE username = ?",
            (username,),
        ).fetchone()

        if user is None or not check_password_hash(user["password_hash"], password):
            rate_limiter.record_failure(limiter_key)
            flash("Invalid username or password", "error")
            return render_template("login.html"), 401

        rate_limiter.reset(limiter_key)
        session.clear()
        session["user_id"] = user["id"]
        session["username"] = user["username"]
        return redirect(url_for("tasks.index"))
    return render_template("login.html")


@auth_bp.route("/logout", methods=["POST"])
def logout():
    """Log out the current user."""
    verify_csrf_token()
    session.clear()
    return redirect(url_for("auth.login"))
