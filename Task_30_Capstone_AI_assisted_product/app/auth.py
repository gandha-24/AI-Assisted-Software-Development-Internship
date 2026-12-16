"""Authentication blueprint for Campus Lost and Found."""

from __future__ import annotations

import sqlite3
from datetime import datetime, timezone

from flask import Blueprint, flash, redirect, render_template, request, session, url_for
from werkzeug.security import check_password_hash, generate_password_hash

from app.db import get_db
from app.security import validate_password, validate_username, verify_csrf_token

auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/register", methods=["GET", "POST"])
def register():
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
                (username, generate_password_hash(password), datetime.now(timezone.utc).isoformat()),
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
    if request.method == "POST":
        verify_csrf_token()
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        db = get_db()
        user = db.execute(
            "SELECT id, username, password_hash FROM users WHERE username = ?",
            (username,),
        ).fetchone()
        if user is None or not check_password_hash(user["password_hash"], password):
            flash("Invalid username or password", "error")
            return render_template("login.html"), 401

        session.clear()
        session["user_id"] = user["id"]
        session["username"] = user["username"]
        return redirect(url_for("items.list_items"))
    return render_template("login.html")


@auth_bp.route("/logout", methods=["POST"])
def logout():
    verify_csrf_token()
    session.clear()
    return redirect(url_for("items.list_items"))
