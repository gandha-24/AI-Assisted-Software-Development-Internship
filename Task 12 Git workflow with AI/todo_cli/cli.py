"""Command-line todo manager backed by JSON file storage."""

import argparse
import json
from pathlib import Path
from typing import Any

DEFAULT_DB_PATH = Path("todos.json")
VALID_PRIORITIES = ("low", "medium", "high")


def validate_priority(priority: str) -> str:
    """Validate and normalize priority to low, medium, or high."""
    normalized = priority.strip().lower()
    if normalized not in VALID_PRIORITIES:
        allowed = ", ".join(VALID_PRIORITIES)
        raise ValueError(f"Invalid priority '{priority}'. Choose from: {allowed}.")
    return normalized


def load_todos(db_path: Path = DEFAULT_DB_PATH) -> list[dict[str, Any]]:
    """Load todo items from JSON storage."""
    if not db_path.exists():
        return []
    try:
        data = json.loads(db_path.read_text(encoding="utf-8"))
        return data if isinstance(data, list) else []
    except (json.JSONDecodeError, OSError):
        return []


def save_todos(todos: list[dict[str, Any]], db_path: Path = DEFAULT_DB_PATH) -> None:
    """Persist todo items to JSON storage."""
    db_path.write_text(json.dumps(todos, indent=2), encoding="utf-8")


def add_todo(
    title: str, priority: str = "medium", db_path: Path = DEFAULT_DB_PATH
) -> dict[str, Any]:
    """Add a new todo item with a priority level and persist it."""
    clean_title = title.strip()
    if not clean_title:
        raise ValueError("Task title cannot be empty.")
    valid_priority = validate_priority(priority)
    todos = load_todos(db_path)
    next_id = max((item["id"] for item in todos), default=0) + 1
    item = {
        "id": next_id,
        "title": clean_title,
        "priority": valid_priority,
        "done": False,
    }
    todos.append(item)
    save_todos(todos, db_path)
    return item


def list_todos(
    priority: str | None = None, db_path: Path = DEFAULT_DB_PATH
) -> list[dict[str, Any]]:
    """Return saved todo items, optionally filtered by priority."""
    todos = load_todos(db_path)
    if priority is None:
        return todos
    target = validate_priority(priority)
    return [item for item in todos if item.get("priority", "medium") == target]


def search_todos(query: str, db_path: Path = DEFAULT_DB_PATH) -> list[dict[str, Any]]:
    """Return todo items whose title contains the query (case-insensitive)."""
    clean_query = query.strip().lower()
    if not clean_query:
        raise ValueError("Search query cannot be empty.")
    todos = load_todos(db_path)
    return [item for item in todos if clean_query in item["title"].lower()]


def mark_done(todo_id: int, db_path: Path = DEFAULT_DB_PATH) -> dict[str, Any]:
    """Mark a todo item as completed by ID."""
    todos = load_todos(db_path)
    for item in todos:
        if item["id"] == todo_id:
            item["done"] = True
            save_todos(todos, db_path)
            return item
    raise KeyError(f"Todo #{todo_id} not found.")


def delete_todo(todo_id: int, db_path: Path = DEFAULT_DB_PATH) -> dict[str, Any]:
    """Delete a todo item by ID."""
    todos = load_todos(db_path)
    for idx, item in enumerate(todos):
        if item["id"] == todo_id:
            removed = todos.pop(idx)
            save_todos(todos, db_path)
            return removed
    raise KeyError(f"Todo #{todo_id} not found.")


def format_todos(todos: list[dict[str, Any]]) -> str:
    """Format todo items for terminal display."""
    if not todos:
        return "No tasks found."
    lines = []
    for item in todos:
        marker = "Done" if item["done"] else "Pending"
        priority = item.get("priority", "medium")
        lines.append(f"{item['id']}. [{marker}] {item['title']} (priority: {priority})")
    return "\n".join(lines)


def build_parser() -> argparse.ArgumentParser:
    """Build the CLI argument parser."""
    parser = argparse.ArgumentParser(prog="todo_cli", description="Simple JSON-backed todo CLI.")
    parser.add_argument("--db", type=Path, default=DEFAULT_DB_PATH, help="Path to JSON storage file.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    add_p = subparsers.add_parser("add", help="Add a new task")
    add_p.add_argument("title", help="Task title")
    add_p.add_argument(
        "--priority",
        default="medium",
        help="Task priority (low, medium, high)",
    )

    list_p = subparsers.add_parser("list", help="List all tasks")
    list_p.add_argument(
        "--priority",
        default=None,
        help="Filter listed tasks by priority (low, medium, high)",
    )

    done_p = subparsers.add_parser("done", help="Mark a task completed")
    done_p.add_argument("id", type=int, help="Task ID")

    del_p = subparsers.add_parser("delete", help="Delete a task")
    del_p.add_argument("id", type=int, help="Task ID")

    search_p = subparsers.add_parser("search", help="Search tasks by title keyword")
    search_p.add_argument("query", help="Keyword to search for")
    return parser


def main(argv: list[str] | None = None) -> int:
    """CLI entry point."""
    args = build_parser().parse_args(argv)
    try:
        if args.command == "add":
            item = add_todo(args.title, priority=args.priority, db_path=args.db)
            print(f"Added #{item['id']}: {item['title']} [{item['priority']}]")
        elif args.command == "list":
            print(format_todos(list_todos(priority=args.priority, db_path=args.db)))
        elif args.command == "done":
            item = mark_done(args.id, db_path=args.db)
            print(f"Completed #{item['id']}: {item['title']}")
        elif args.command == "delete":
            item = delete_todo(args.id, db_path=args.db)
            print(f"Deleted #{item['id']}: {item['title']}")
        elif args.command == "search":
            matches = search_todos(args.query, db_path=args.db)
            print(format_todos(matches))
    except (ValueError, KeyError) as exc:
        print(f"Error: {exc}")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
