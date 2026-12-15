"""Environment-driven configuration for Study Planner."""

from __future__ import annotations

import os
from dataclasses import dataclass


@dataclass(frozen=True)
class AppConfig:
    """Runtime configuration values."""

    secret_key: str
    database_path: str
    session_cookie_secure: bool


def load_config(testing: bool = False) -> AppConfig:
    """Load configuration from environment variables.

    Raises:
        RuntimeError: If SECRET_KEY is missing or placeholder in non-testing mode.
    """
    secret = os.getenv("SECRET_KEY", "").strip()
    if not secret or secret == "replace-with-32-byte-random-hex":
        if testing:
            secret = "test-only-secret-key-not-for-prod"
        else:
            raise RuntimeError("SECRET_KEY environment variable must be set")

    return AppConfig(
        secret_key=secret,
        database_path=os.getenv("DATABASE_PATH", "study_planner.db"),
        session_cookie_secure=os.getenv("SESSION_COOKIE_SECURE", "false").lower() == "true",
    )
