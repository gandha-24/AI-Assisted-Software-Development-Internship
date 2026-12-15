"""Tests for experiment.with_rules.exporter."""

import json
from pathlib import Path

from experiment.with_rules.exporter import export_notes


def test_export_notes_copies_records(tmp_path: Path) -> None:
    src = tmp_path / "notes.json"
    dst = tmp_path / "out" / "export.json"
    src.write_text(json.dumps([{"note_id": 1, "title": "A", "body": "B"}]), encoding="utf-8")
    assert export_notes(src, dst) == 1
    assert dst.exists()


def test_export_notes_missing_source_returns_zero(tmp_path: Path) -> None:
    assert export_notes(tmp_path / "missing.json", tmp_path / "out.json") == 0
