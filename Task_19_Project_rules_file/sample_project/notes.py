"""Core note storage and management for the note keeper CLI."""

from __future__ import annotations

import json
import logging
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path

logger = logging.getLogger(__name__)


@dataclass
class Note:
    """Represents a single text note."""

    note_id: int
    title: str
    body: str
    created_at: str


def load_notes(storage_path: Path) -> list[Note]:
    """Load all notes from a JSON file.

    Args:
        storage_path: Path to the JSON storage file.

    Returns:
        List of Note objects. Returns an empty list if the file does not exist.
    """
    if not storage_path.exists():
        return []
    raw = json.loads(storage_path.read_text(encoding="utf-8"))
    return [Note(**item) for item in raw]


def save_notes(storage_path: Path, notes: list[Note]) -> None:
    """Persist notes to a JSON file.

    Args:
        storage_path: Destination JSON file path.
        notes: Notes to serialize.
    """
    storage_path.parent.mkdir(parents=True, exist_ok=True)
    payload = [asdict(note) for note in notes]
    storage_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")


def add_note(storage_path: Path, title: str, body: str) -> Note:
    """Create and save a new note.

    Args:
        storage_path: Path to the JSON storage file.
        title: Non-empty note title.
        body: Note content.

    Returns:
        The newly created Note.

    Raises:
        ValueError: If title is empty or whitespace-only.
    """
    clean_title = title.strip()
    if not clean_title:
        raise ValueError("Note title cannot be empty")
    notes = load_notes(storage_path)
    next_id = max((n.note_id for n in notes), default=0) + 1
    note = Note(
        note_id=next_id,
        title=clean_title,
        body=body.strip(),
        created_at=datetime.now(timezone.utc).isoformat(),
    )
    notes.append(note)
    save_notes(storage_path, notes)
    logger.info("Added note %d: %s", note.note_id, note.title)
    return note


def list_notes(storage_path: Path) -> list[Note]:
    """Return all saved notes in creation order.

    Args:
        storage_path: Path to the JSON storage file.

    Returns:
        List of saved Note instances.
    """
    return load_notes(storage_path)


def delete_note(storage_path: Path, note_id: int) -> bool:
    """Delete a note by its ID.

    Args:
        storage_path: Path to the JSON storage file.
        note_id: Identifier of the note to delete.

    Returns:
        True if a note was removed, False otherwise.
    """
    notes = load_notes(storage_path)
    remaining = [n for n in notes if n.note_id != note_id]
    if len(remaining) == len(notes):
        return False
    save_notes(storage_path, remaining)
    logger.info("Deleted note %d", note_id)
    return True
