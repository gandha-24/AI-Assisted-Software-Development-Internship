"""CSRF protection and input validation for Campus Lost and Found."""

from __future__ import annotations

import hmac
import re
import secrets
from datetime import date

from flask import abort, request, session

USERNAME_RE = re.compile(r"^[A-Za-z0-9_]{3,30}$")
VALID_KINDS = {"lost", "found"}
VALID_CATEGORIES = {"electronics", "books", "id_card", "accessories", "other"}


def get_csrf_token() -> str:
    token = session.get("_csrf_token")
    if not token:
        token = secrets.token_urlsafe(32)
        session["_csrf_token"] = token
    return token


def verify_csrf_token() -> None:
    expected = session.get("_csrf_token")
    provided = request.form.get("csrf_token", "")
    if not expected or not provided or not hmac.compare_digest(expected, provided):
        abort(400, description="Invalid or missing CSRF token")


def validate_username(username: str) -> str:
    clean = username.strip()
    if not USERNAME_RE.match(clean):
        raise ValueError("Username must be 3-30 letters, digits, or underscore")
    return clean


def validate_password(password: str) -> str:
    if not (10 <= len(password) <= 128):
        raise ValueError("Password must be 10-128 characters")
    return password


def validate_item(
    kind: str,
    title: str,
    category: str,
    description: str,
    item_date: str,
    location: str,
) -> dict[str, str]:
    clean_kind = kind.strip().lower()
    if clean_kind not in VALID_KINDS:
        raise ValueError("Kind must be lost or found")
    clean_title = title.strip()
    if not (2 <= len(clean_title) <= 80):
        raise ValueError("Title must be 2-80 characters")
    clean_cat = category.strip().lower()
    if clean_cat not in VALID_CATEGORIES:
        raise ValueError("Invalid category")
    clean_desc = description.strip()
    if not (4 <= len(clean_desc) <= 400):
        raise ValueError("Description must be 4-400 characters")
    try:
        date.fromisoformat(item_date.strip())
    except ValueError as exc:
        raise ValueError("Date must be YYYY-MM-DD") from exc
    clean_loc = location.strip()
    if not (2 <= len(clean_loc) <= 80):
        raise ValueError("Location must be 2-80 characters")
    return {
        "kind": clean_kind,
        "title": clean_title,
        "category": clean_cat,
        "description": clean_desc,
        "item_date": item_date.strip(),
        "location": clean_loc,
    }
