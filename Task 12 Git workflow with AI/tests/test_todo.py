"""Core tests for todo_cli."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from todo_cli.cli import main


def test_add_and_list_todo(tmp_path: Path, capsys) -> None:
    db = tmp_path / "todos.json"
    assert main(["--db", str(db), "add", "Review Git branch"]) == 0
    assert main(["--db", str(db), "list"]) == 0
    out = capsys.readouterr().out
    assert "Added #1: Review Git branch" in out
    assert "1. [Pending] Review Git branch" in out


def test_empty_title_rejected(tmp_path: Path, capsys) -> None:
    db = tmp_path / "todos.json"
    assert main(["--db", str(db), "add", "   "]) == 1
    assert "cannot be empty" in capsys.readouterr().out


def test_done_and_delete_todo(tmp_path: Path, capsys) -> None:
    db = tmp_path / "todos.json"
    main(["--db", str(db), "add", "Write PR notes"])
    assert main(["--db", str(db), "done", "1"]) == 0
    assert main(["--db", str(db), "list"]) == 0
    assert main(["--db", str(db), "delete", "1"]) == 0
    assert main(["--db", str(db), "list"]) == 0
    out = capsys.readouterr().out
    assert "1. [Done] Write PR notes" in out
    assert "Deleted #1: Write PR notes" in out
    assert "No tasks found." in out


def test_missing_id_returns_error(tmp_path: Path, capsys) -> None:
    db = tmp_path / "todos.json"
    assert main(["--db", str(db), "done", "99"]) == 1
    assert "not found" in capsys.readouterr().out


def test_add_with_priority_and_filter_list(tmp_path: Path, capsys) -> None:
    db = tmp_path / "todos.json"
    assert main(["--db", str(db), "add", "Fix bug", "--priority", "HIGH"]) == 0
    assert main(["--db", str(db), "add", "Clean desk", "--priority", "low"]) == 0
    assert main(["--db", str(db), "list", "--priority", "high"]) == 0
    out = capsys.readouterr().out
    assert "1. [Pending] Fix bug (priority: high)" in out
    assert "Clean desk" not in out.splitlines()[-1]


def test_invalid_priority_rejected(tmp_path: Path, capsys) -> None:
    db = tmp_path / "todos.json"
    assert main(["--db", str(db), "add", "Task A", "--priority", "urgent"]) == 1
    assert "Invalid priority" in capsys.readouterr().out

    assert main(["--db", str(db), "list", "--priority", "critical"]) == 1
    assert "Invalid priority" in capsys.readouterr().out


def test_search_command_case_insensitive_and_empty_query(tmp_path: Path, capsys) -> None:
    db = tmp_path / "todos.json"
    main(["--db", str(db), "add", "Prepare Python Demo", "--priority", "high"])
    main(["--db", str(db), "add", "Write SQL Notes", "--priority", "low"])
    capsys.readouterr()

    assert main(["--db", str(db), "search", "python"]) == 0
    found_out = capsys.readouterr().out
    assert "Prepare Python Demo" in found_out
    assert "Write SQL Notes" not in found_out

    assert main(["--db", str(db), "search", "nonexistent"]) == 0
    assert "No tasks found." in capsys.readouterr().out

    assert main(["--db", str(db), "search", "   "]) == 1
    assert "Search query cannot be empty." in capsys.readouterr().out
