"""SQLite database helpers and FastAPI dependency for Reading List API."""

from __future__ import annotations

import os
import sqlite3
from collections.abc import Iterator
from pathlib import Path

DEFAULT_DB_PATH = Path(os.getenv("READING_LIST_DB", "reading_list.db"))


def get_db_path() -> Path:
    """Return the active SQLite database path."""
    return Path(os.getenv("READING_LIST_DB", str(DEFAULT_DB_PATH)))


def init_db(db_path: Path | None = None) -> None:
    """Create the books table if it does not already exist."""
    path = db_path or get_db_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(path) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS books (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                author TEXT NOT NULL,
                year INTEGER NOT NULL,
                status TEXT NOT NULL DEFAULT 'to-read'
            )
            """
        )
        conn.commit()


def get_db() -> Iterator[sqlite3.Connection]:
    """Yield a SQLite connection per request and close it afterwards."""
    conn = sqlite3.connect(get_db_path(), check_same_thread=False)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
    finally:
        conn.close()
