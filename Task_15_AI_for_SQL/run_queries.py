"""Execute all SQL queries in queries/ against shop.db and print JSON results."""

import json
from pathlib import Path
import sqlite3
from typing import Any

from build_db import DEFAULT_DB, build_database

BASE_DIR = Path(__file__).resolve().parent
QUERIES_DIR = BASE_DIR / "queries"


def execute_query_file(conn: sqlite3.Connection, sql_path: Path) -> list[dict[str, Any]]:
    """Run one SQL file and return rows as dictionaries."""
    sql = sql_path.read_text(encoding="utf-8")
    cursor = conn.execute(sql)
    columns = [col[0] for col in cursor.description]
    return [dict(zip(columns, row)) for row in cursor.fetchall()]


def run_all_queries(db_path: Path = DEFAULT_DB) -> dict[str, list[dict[str, Any]]]:
    """Build shop.db if needed and run every query file in sorted order."""
    if not db_path.exists():
        build_database(db_path)

    conn = sqlite3.connect(str(db_path))
    results: dict[str, list[dict[str, Any]]] = {}
    try:
        for sql_path in sorted(QUERIES_DIR.glob("*.sql")):
            key = f"q{sql_path.name[:2]}"
            results[key] = execute_query_file(conn, sql_path)
    finally:
        conn.close()
    return results


if __name__ == "__main__":
    all_results = run_all_queries()
    for key, rows in all_results.items():
        print(f"=== {key} ({len(rows)} rows) ===")
        print(json.dumps(rows, indent=2))
