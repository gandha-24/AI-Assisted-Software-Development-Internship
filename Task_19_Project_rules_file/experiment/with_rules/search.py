"""Keyword search over saved notes."""

from __future__ import annotations

import json
import logging
from pathlib import Path
from typing import Any

logger = logging.getLogger(__name__)


def search_notes(storage_path: Path, keyword: str) -> list[dict[str, Any]]:
    """Search notes whose title or body contains keyword (case-insensitive).

    Args:
        storage_path: Path to the notes JSON file.
        keyword: Non-empty search term.

    Returns:
        Matching note dictionaries.

    Raises:
        ValueError: If keyword is empty or whitespace-only.
    """
    term = keyword.strip().lower()
    if not term:
        raise ValueError("Search keyword cannot be empty")
    if not storage_path.exists():
        return []
    notes: list[dict[str, Any]] = json.loads(storage_path.read_text(encoding="utf-8"))
    matches = [
        note
        for note in notes
        if term in str(note.get("title", "")).lower()
        or term in str(note.get("body", "")).lower()
    ]
    logger.info("Found %d matching notes for '%s'", len(matches), term)
    return matches
