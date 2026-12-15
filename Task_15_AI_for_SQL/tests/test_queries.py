"""Tests comparing SQL query results against hand-checked JSON expectations."""

import json
from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from build_db import build_database
from run_queries import execute_query_file

BASE_DIR = Path(__file__).resolve().parent.parent
QUERIES_DIR = BASE_DIR / "queries"
EXPECTED_DIR = BASE_DIR / "expected"

QUERY_CASES = [
    (f"q{sql_path.name[:2]}", sql_path)
    for sql_path in sorted(QUERIES_DIR.glob("*.sql"))
]


@pytest.fixture(scope="module")
def shop_conn(tmp_path_factory):
    import sqlite3

    db_file = tmp_path_factory.mktemp("db") / "test_shop.db"
    build_database(db_file)
    conn = sqlite3.connect(str(db_file))
    yield conn
    conn.close()


@pytest.mark.parametrize("query_key,sql_path", QUERY_CASES, ids=[k for k, _ in QUERY_CASES])
def test_query_matches_hand_calculated_expected(shop_conn, query_key: str, sql_path: Path) -> None:
    expected = json.loads((EXPECTED_DIR / f"{query_key}.json").read_text(encoding="utf-8"))
    actual = execute_query_file(shop_conn, sql_path)
    assert actual == expected
