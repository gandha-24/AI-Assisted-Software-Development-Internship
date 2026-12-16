"""Lost & Found items blueprint with search, filters, and ownership checks."""

from __future__ import annotations

from datetime import datetime, timezone
from functools import wraps

from flask import Blueprint, abort, flash, redirect, render_template, request, session, url_for

from app.db import get_db
from app.security import validate_item, verify_csrf_token

items_bp = Blueprint("items", __name__)


def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if "user_id" not in session:
            return redirect(url_for("auth.login"))
        return view(*args, **kwargs)

    return wrapped


@items_bp.route("/", methods=["GET"])
def list_items():
    q = request.args.get("q", "").strip()
    kind = request.args.get("kind", "").strip().lower()
    category = request.args.get("category", "").strip().lower()
    status = request.args.get("status", "").strip().lower()

    sql = (
        "SELECT items.*, users.username FROM items "
        "JOIN users ON users.id = items.user_id WHERE 1=1"
    )
    params: list[str] = []
    if q:
        sql += " AND (LOWER(items.title) LIKE ? OR LOWER(items.description) LIKE ? OR LOWER(items.location) LIKE ?)"
        like = f"%{q.lower()}%"
        params.extend([like, like, like])
    if kind in {"lost", "found"}:
        sql += " AND items.kind = ?"
        params.append(kind)
    if category:
        sql += " AND items.category = ?"
        params.append(category)
    if status in {"open", "returned"}:
        sql += " AND items.status = ?"
        params.append(status)
    sql += " ORDER BY items.status ASC, items.id DESC"

    rows = get_db().execute(sql, params).fetchall()
    return render_template("index.html", items=rows, q=q, kind=kind, category=category, status=status)


@items_bp.route("/items/new", methods=["GET", "POST"])
@login_required
def create_item():
    if request.method == "POST":
        verify_csrf_token()
        try:
            data = validate_item(
                request.form.get("kind", ""),
                request.form.get("title", ""),
                request.form.get("category", ""),
                request.form.get("description", ""),
                request.form.get("item_date", ""),
                request.form.get("location", ""),
            )
        except ValueError as exc:
            flash(str(exc), "error")
            return render_template("item_form.html", item=None), 400

        db = get_db()
        db.execute(
            """
            INSERT INTO items (user_id, kind, title, category, description, item_date, location, status, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, 'open', ?)
            """,
            (
                session["user_id"],
                data["kind"],
                data["title"],
                data["category"],
                data["description"],
                data["item_date"],
                data["location"],
                datetime.now(timezone.utc).isoformat(),
            ),
        )
        db.commit()
        flash("Item posted", "success")
        return redirect(url_for("items.list_items"))
    return render_template("item_form.html", item=None)


def _get_owned_item(item_id: int):
    row = get_db().execute("SELECT * FROM items WHERE id = ?", (item_id,)).fetchone()
    if row is None:
        abort(404)
    if row["user_id"] != session["user_id"]:
        abort(403)
    return row


@items_bp.route("/items/<int:item_id>/edit", methods=["GET", "POST"])
@login_required
def edit_item(item_id: int):
    item = _get_owned_item(item_id)
    if request.method == "POST":
        verify_csrf_token()
        try:
            data = validate_item(
                request.form.get("kind", ""),
                request.form.get("title", ""),
                request.form.get("category", ""),
                request.form.get("description", ""),
                request.form.get("item_date", ""),
                request.form.get("location", ""),
            )
        except ValueError as exc:
            flash(str(exc), "error")
            return render_template("item_form.html", item=item), 400

        db = get_db()
        db.execute(
            """
            UPDATE items SET kind = ?, title = ?, category = ?, description = ?, item_date = ?, location = ?
            WHERE id = ?
            """,
            (
                data["kind"],
                data["title"],
                data["category"],
                data["description"],
                data["item_date"],
                data["location"],
                item_id,
            ),
        )
        db.commit()
        flash("Item updated", "success")
        return redirect(url_for("items.list_items"))
    return render_template("item_form.html", item=item)


@items_bp.route("/items/<int:item_id>/return", methods=["POST"])
@login_required
def mark_returned(item_id: int):
    verify_csrf_token()
    _get_owned_item(item_id)
    db = get_db()
    db.execute("UPDATE items SET status = 'returned' WHERE id = ?", (item_id,))
    db.commit()
    return redirect(url_for("items.list_items"))


@items_bp.route("/items/<int:item_id>/delete", methods=["POST"])
@login_required
def delete_item(item_id: int):
    verify_csrf_token()
    _get_owned_item(item_id)
    db = get_db()
    db.execute("DELETE FROM items WHERE id = ?", (item_id,))
    db.commit()
    return redirect(url_for("items.list_items"))
