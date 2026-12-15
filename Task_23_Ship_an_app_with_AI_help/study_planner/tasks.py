"""Study tasks blueprint with per-user ownership checks."""

from __future__ import annotations

from functools import wraps

from flask import Blueprint, abort, flash, redirect, render_template, request, session, url_for

from study_planner.db import get_db
from study_planner.security import validate_task_input, verify_csrf_token

tasks_bp = Blueprint("tasks", __name__)


def login_required(view):
    """Redirect unauthenticated visitors to /login."""

    @wraps(view)
    def wrapped(*args, **kwargs):
        if "user_id" not in session:
            return redirect(url_for("auth.login"))
        return view(*args, **kwargs)

    return wrapped


@tasks_bp.route("/", methods=["GET"])
@login_required
def index():
    """Display the authenticated user's study tasks."""
    db = get_db()
    rows = db.execute(
        "SELECT id, title, due_date, priority, completed FROM tasks WHERE user_id = ? ORDER BY completed, due_date, id",
        (session["user_id"],),
    ).fetchall()
    return render_template("index.html", tasks=rows)


@tasks_bp.route("/tasks/create", methods=["POST"])
@login_required
def create_task():
    """Create a new study task for the current user."""
    verify_csrf_token()
    try:
        title, due_date, priority = validate_task_input(
            request.form.get("title", ""),
            request.form.get("due_date", ""),
            request.form.get("priority", "medium"),
        )
    except ValueError as exc:
        flash(str(exc), "error")
        return redirect(url_for("tasks.index")), 400

    db = get_db()
    db.execute(
        "INSERT INTO tasks (user_id, title, due_date, priority) VALUES (?, ?, ?, ?)",
        (session["user_id"], title, due_date, priority),
    )
    db.commit()
    flash("Task added", "success")
    return redirect(url_for("tasks.index"))


@tasks_bp.route("/tasks/<int:task_id>/toggle", methods=["POST"])
@login_required
def toggle_task(task_id: int):
    """Toggle completed state for a task owned by the current user."""
    verify_csrf_token()
    db = get_db()
    task = db.execute("SELECT id, user_id, completed FROM tasks WHERE id = ?", (task_id,)).fetchone()
    if task is None:
        abort(404)
    if task["user_id"] != session["user_id"]:
        abort(403)
    new_state = 0 if task["completed"] else 1
    db.execute("UPDATE tasks SET completed = ? WHERE id = ?", (new_state, task_id))
    db.commit()
    return redirect(url_for("tasks.index"))


@tasks_bp.route("/tasks/<int:task_id>/delete", methods=["POST"])
@login_required
def delete_task(task_id: int):
    """Delete a task owned by the current user."""
    verify_csrf_token()
    db = get_db()
    task = db.execute("SELECT id, user_id FROM tasks WHERE id = ?", (task_id,)).fetchone()
    if task is None:
        abort(404)
    if task["user_id"] != session["user_id"]:
        abort(403)
    db.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
    db.commit()
    return redirect(url_for("tasks.index"))
