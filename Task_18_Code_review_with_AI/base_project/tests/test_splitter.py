"""Baseline tests for the expense splitter library."""

import sqlite3
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))

from base_project.splitter import add_expense, calculate_balances, create_group
from base_project.storage import delete_expense_row, init_storage, save_expense_row


def test_split_even_and_odd_cents() -> None:
    grp = create_group("Trip", ["Member A", "Member B", "Member C"])
    add_expense(grp, "Member A", 10.00, "Snacks")
    balances = calculate_balances(grp)
    assert round(sum(balances.values()), 2) == 0.0
    assert balances["Member A"] == 6.66


def test_invalid_inputs_rejected() -> None:
    with pytest.raises(ValueError):
        create_group("", ["A", "B"])
    grp = create_group("Lunch", ["A", "B"])
    with pytest.raises(ValueError):
        add_expense(grp, "A", -5.0)


def test_storage_crud() -> None:
    conn = sqlite3.connect(":memory:")
    init_storage(conn)
    row_id = save_expense_row(conn, "Trip", "Member A", 1500)
    assert row_id == 1
    delete_expense_row(conn, row_id)
    assert conn.execute("SELECT COUNT(*) FROM expenses").fetchone()[0] == 0
