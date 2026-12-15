"""Tests for experiment.with_rules.search."""

import json
from pathlib import Path

import pytest

from experiment.with_rules.search import search_notes


def test_search_notes_matches_title_and_body(tmp_path: Path) -> None:
    db = tmp_path / "notes.json"
    db.write_text(
        json.dumps([
            {"note_id": 1, "title": "Python Tips", "body": "Use pathlib"},
            {"note_id": 2, "title": "Lunch", "body": "Sandwich"},
        ]),
        encoding="utf-8",
    )
    matches = search_notes(db, "PATHLIB")
    assert len(matches) == 1
    assert matches[0]["note_id"] == 1


def test_search_notes_empty_keyword_raises(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="empty"):
        search_notes(tmp_path / "notes.json", "   ")
