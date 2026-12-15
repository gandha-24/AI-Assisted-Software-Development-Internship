"""Tests for sample_project.notes."""

from pathlib import Path

import pytest

from sample_project.notes import add_note, delete_note, list_notes


def test_add_and_list_notes(tmp_path: Path) -> None:
    db = tmp_path / "notes.json"
    created = add_note(db, "Groceries", "Milk and bread")
    assert created.note_id == 1
    assert created.title == "Groceries"

    notes = list_notes(db)
    assert len(notes) == 1
    assert notes[0].body == "Milk and bread"


def test_add_empty_title_raises(tmp_path: Path) -> None:
    db = tmp_path / "notes.json"
    with pytest.raises(ValueError, match="empty"):
        add_note(db, "   ", "Body")


def test_delete_note(tmp_path: Path) -> None:
    db = tmp_path / "notes.json"
    n1 = add_note(db, "First", "A")
    add_note(db, "Second", "B")
    assert delete_note(db, n1.note_id) is True
    assert delete_note(db, 999) is False
    remaining = list_notes(db)
    assert [n.title for n in remaining] == ["Second"]
