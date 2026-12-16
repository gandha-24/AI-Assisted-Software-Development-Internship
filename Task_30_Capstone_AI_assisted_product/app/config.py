"""Environment configuration for Campus Lost and Found."""

from __future__ import annotations

import os
from dataclasses import dataclass


@dataclass(frozen=True)
class AppConfig:
    secret_key: str
    database_path: str
    session_cookie_secure: bool


def load_config(testing: bool = False) -> AppConfig:
    """Load config from environment; fail if SECRET_KEY is missing in production."""
    secret = os.getenv("SECRET_KEY", "").strip()
    if not secret or secret == "replace-with-random-secret-key":
        if testing:
            secret = "test-only-secret-key-not-for-prod"
        else:
            raise RuntimeError("SECRET_KEY environment variable must be set")
    return AppConfig(
        secret_key=secret,
        database_path=os.getenv("DATABASE_PATH", "lost_and_found.db"),
        session_cookie_secure=os.getenv("SESSION_COOKIE_SECURE", "false").lower() == "true",
    )
