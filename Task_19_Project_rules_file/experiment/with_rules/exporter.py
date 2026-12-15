"""JSON export helper for saved notes."""

from __future__ import annotations

import json
import logging
from pathlib import Path

logger = logging.getLogger(__name__)


def export_notes(storage_path: Path, destination: Path) -> int:
    """Export all notes from storage to a JSON file.

    Args:
        storage_path: Source notes JSON file.
        destination: Target export JSON file.

    Returns:
        Number of exported notes.
    """
    if not storage_path.exists():
        logger.warning("Storage file %s does not exist", storage_path)
        return 0
    notes = json.loads(storage_path.read_text(encoding="utf-8"))
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(json.dumps(notes, indent=2), encoding="utf-8")
    logger.info("Exported %d notes to %s", len(notes), destination)
    return len(notes)
