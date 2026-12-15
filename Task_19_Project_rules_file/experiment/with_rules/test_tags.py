"""Tests for experiment.with_rules.tags."""

import json
from pathlib import Path

import pytest

from experiment.with_rules.tags import add_tag


def test_add_tag_updates_note(tmp_path: Path) -> None:
    db = tmp_path / "notes.json"
    db.write_text(json.dumps([{"note_id": 1, "title": "A", "body": "B"}]), encoding="utf-8")
    assert add_tag(db, 1, " Work ") is True
    saved = json.loads(db.read_text(encoding="utf-8"))
    assert saved[0]["tags"] == ["work"]


def test_add_tag_empty_raises(tmp_path: Path) -> None:
    db = tmp_path / "notes.json"
    with pytest.raises(ValueError, match="empty"):
        add_tag(db, 1, "  ")
