"""Tag management for saved notes."""

from __future__ import annotations

import json
import logging
from pathlib import Path

logger = logging.getLogger(__name__)


def add_tag(storage_path: Path, note_id: int, tag: str) -> bool:
    """Attach a normalized tag to an existing note.

    Args:
        storage_path: Path to the notes JSON file.
        note_id: Target note identifier.
        tag: Non-empty tag label.

    Returns:
        True if the note was found and updated, False otherwise.

    Raises:
        ValueError: If tag is empty after stripping whitespace.
    """
    clean_tag = tag.strip().lower()
    if not clean_tag:
        raise ValueError("Tag cannot be empty")
    if not storage_path.exists():
        return False
    notes = json.loads(storage_path.read_text(encoding="utf-8"))
    for note in notes:
        if note.get("note_id") == note_id:
            tags = note.setdefault("tags", [])
            if clean_tag not in tags:
                tags.append(clean_tag)
            storage_path.write_text(json.dumps(notes, indent=2), encoding="utf-8")
            logger.info("Added tag '%s' to note %d", clean_tag, note_id)
            return True
    return False
