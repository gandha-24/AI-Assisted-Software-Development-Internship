"""Command-line interface for the note keeper."""

from __future__ import annotations

import argparse
import logging
from pathlib import Path

from sample_project.notes import add_note, delete_note, list_notes

DEFAULT_DB = Path("notes_data.json")


def build_parser() -> argparse.ArgumentParser:
    """Create the CLI argument parser.

    Returns:
        Configured ArgumentParser instance.
    """
    parser = argparse.ArgumentParser(description="Simple note keeper CLI")
    parser.add_argument("--db", type=Path, default=DEFAULT_DB, help="Path to notes JSON file")
    sub = parser.add_subparsers(dest="command", required=True)

    add_cmd = sub.add_parser("add", help="Add a note")
    add_cmd.add_argument("title")
    add_cmd.add_argument("body", nargs="?", default="")

    sub.add_parser("list", help="List all notes")

    del_cmd = sub.add_parser("delete", help="Delete a note by ID")
    del_cmd.add_argument("note_id", type=int)
    return parser


def main(argv: list[str] | None = None) -> int:
    """Run the note keeper CLI.

    Args:
        argv: Optional argument list for testing.

    Returns:
        Exit code (0 on success, 1 on error).
    """
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
    args = build_parser().parse_args(argv)
    if args.command == "add":
        try:
            note = add_note(args.db, args.title, args.body)
        except ValueError as exc:
            logging.error("%s", exc)
            return 1
        logging.info("Created note #%d", note.note_id)
        return 0
    if args.command == "list":
        for note in list_notes(args.db):
            logging.info("[%d] %s: %s", note.note_id, note.title, note.body)
        return 0
    if args.command == "delete":
        removed = delete_note(args.db, args.note_id)
        if not removed:
            logging.warning("Note #%d not found", args.note_id)
            return 1
        return 0
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
