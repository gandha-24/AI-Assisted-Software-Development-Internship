"""Build shop.db from db/schema.sql and db/seed.sql."""

from pathlib import Path
import sqlite3

BASE_DIR = Path(__file__).resolve().parent
DEFAULT_DB = BASE_DIR / "shop.db"


def build_database(db_path: Path = DEFAULT_DB) -> Path:
    """Create and seed the SQLite online shop database."""
    schema_sql = (BASE_DIR / "db" / "schema.sql").read_text(encoding="utf-8")
    seed_sql = (BASE_DIR / "db" / "seed.sql").read_text(encoding="utf-8")

    conn = sqlite3.connect(str(db_path))
    try:
        conn.executescript(schema_sql)
        conn.executescript(seed_sql)
        conn.commit()
    finally:
        conn.close()
    return db_path


if __name__ == "__main__":
    path = build_database()
    print(f"Built database at {path}")
