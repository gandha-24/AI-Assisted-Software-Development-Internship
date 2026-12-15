"""Security helpers: CSRF tokens, rate limiting, and input validation."""

from __future__ import annotations

import hmac
import re
import secrets
import time
from collections import defaultdict
from datetime import date

from flask import abort, request, session

USERNAME_RE = re.compile(r"^[A-Za-z0-9_]{3,30}$")
VALID_PRIORITIES = {"low", "medium", "high"}


def get_csrf_token() -> str:
    """Return or generate a per-session CSRF token."""
    token = session.get("_csrf_token")
    if not token:
        token = secrets.token_urlsafe(32)
        session["_csrf_token"] = token
    return token


def verify_csrf_token() -> None:
    """Abort with 400 if a POST form lacks a valid CSRF token."""
    expected = session.get("_csrf_token")
    provided = request.form.get("csrf_token", "")
    if not expected or not provided or not hmac.compare_digest(expected, provided):
        abort(400, description="Invalid or missing CSRF token")


class LoginRateLimiter:
    """Simple in-memory sliding-window rate limiter for login attempts."""

    def __init__(self, max_attempts: int = 5, window_seconds: int = 300) -> None:
        self.max_attempts = max_attempts
        self.window_seconds = window_seconds
        self._failures: dict[str, list[float]] = defaultdict(list)

    def _prune(self, key: str, now: float) -> list[float]:
        cutoff = now - self.window_seconds
        recent = [ts for ts in self._failures[key] if ts > cutoff]
        self._failures[key] = recent
        return recent

    def is_blocked(self, key: str) -> bool:
        """Return True if key has reached max failed attempts in the current window."""
        return len(self._prune(key, time.monotonic())) >= self.max_attempts

    def record_failure(self, key: str) -> None:
        """Record a failed login attempt."""
        now = time.monotonic()
        self._prune(key, now)
        self._failures[key].append(now)

    def reset(self, key: str) -> None:
        """Clear recorded failures after a successful login."""
        self._failures.pop(key, None)


def validate_username(username: str) -> str:
    """Validate username format (3-30 alphanumeric/underscore chars)."""
    clean = username.strip()
    if not USERNAME_RE.match(clean):
        raise ValueError("Username must be 3-30 characters (letters, numbers, underscore)")
    return clean


def validate_password(password: str) -> str:
    """Validate password length (10-128 chars)."""
    if not (10 <= len(password) <= 128):
        raise ValueError("Password must be between 10 and 128 characters")
    return password


def validate_task_input(title: str, due_date: str, priority: str) -> tuple[str, str, str]:
    """Validate task creation fields."""
    clean_title = title.strip()
    if not (1 <= len(clean_title) <= 100):
        raise ValueError("Task title must be 1-100 characters")
    try:
        date.fromisoformat(due_date.strip())
    except ValueError as exc:
        raise ValueError("Due date must be YYYY-MM-DD") from exc
    clean_priority = priority.strip().lower()
    if clean_priority not in VALID_PRIORITIES:
        raise ValueError("Priority must be low, medium, or high")
    return clean_title, due_date.strip(), clean_priority
