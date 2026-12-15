"""SQLite persistence helpers for expense groups."""

import os
import sqlite3
from typing import Any


def get_db_path() -> str:
    """Return configured database path or in-memory default."""
    return os.environ.get("EXPENSE_DB_PATH", ":memory:")


def init_storage(conn: sqlite3.Connection) -> None:
    """Create expenses table if missing."""
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            group_name TEXT NOT NULL,
            payer TEXT NOT NULL,
            amount_cents INTEGER NOT NULL
        )
        """
    )
    conn.commit()


def save_expense_row(
    conn: sqlite3.Connection, group_name: str, payer: str, amount_cents: int
) -> int:
    """Insert one expense row using parameterised SQL."""
    cur = conn.execute(
        "INSERT INTO expenses (group_name, payer, amount_cents) VALUES (?, ?, ?)",
        (group_name, payer, amount_cents),
    )
    conn.commit()
    return int(cur.lastrowid)


def delete_expense_row(conn: sqlite3.Connection, expense_id: int) -> None:
    """Delete an expense row by ID safely."""
    conn.execute("DELETE FROM expenses WHERE id = ?", (expense_id,))
    conn.commit()
