"""Flask application for the Book Catalogue baseline."""

from pathlib import Path
import sqlite3
from typing import Any

from flask import Flask, Response, jsonify, render_template, request

from app.db import DEFAULT_DB_PATH, get_connection, init_db
from app.search import parse_search_params, search_books
from app.seed import seed_books


def row_to_dict(row: sqlite3.Row) -> dict[str, Any]:
    """Convert a SQLite book row into a JSON-serializable dictionary."""
    return {
        "id": row["id"],
        "title": row["title"],
        "author": row["author"],
        "genre": row["genre"],
        "year": row["year"],
        "rating": row["rating"],
        "available": bool(row["available"]),
    }


def create_app(db_path: Path | str = DEFAULT_DB_PATH) -> Flask:
    """Create and configure the Flask Book Catalogue app."""
    app = Flask(__name__)
    conn = get_connection(db_path)
    init_db(conn)
    seed_books(conn)
    app.config["DB_CONN"] = conn

    @app.get("/")
    def index() -> tuple[str, int]:
        """Render the HTML Book Catalogue page."""
        rows = conn.execute("SELECT * FROM books ORDER BY id ASC").fetchall()
        books = [row_to_dict(r) for r in rows]
        return render_template("index.html", books=books), 200

    @app.get("/books")
    def list_books() -> tuple[Response, int]:
        """Return all books in the catalogue."""
        rows = conn.execute("SELECT * FROM books ORDER BY id ASC").fetchall()
        return jsonify({"books": [row_to_dict(r) for r in rows]}), 200

    @app.get("/books/search")
    def search_books_endpoint() -> tuple[Response, int]:
        """Search and filter books using validated query parameters."""
        try:
            params = parse_search_params(request.args)
        except ValueError as exc:
            return jsonify({"error": str(exc)}), 400
        return jsonify(search_books(conn, params)), 200

    @app.get("/books/<int:book_id>")
    def get_book(book_id: int) -> tuple[Response, int]:
        """Return a single book by ID or 404 JSON error."""
        row = conn.execute("SELECT * FROM books WHERE id = ?", (book_id,)).fetchone()
        if row is None:
            return jsonify({"error": "Book not found."}), 404
        return jsonify(row_to_dict(row)), 200

    return app
