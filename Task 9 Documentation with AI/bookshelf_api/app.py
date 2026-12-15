"""Flask application for managing a small made-up bookshelf."""

from typing import Any

from flask import Flask, Response, jsonify, request

MIN_PUBLICATION_YEAR = 1450
MAX_PUBLICATION_YEAR = 2100


def get_seed_books() -> list[dict[str, Any]]:
    """Return a fresh list of made-up starter books.

    Returns:
        list[dict[str, Any]]: Initial fictional book records with id, title,
        author, and year fields.
    """
    return [
        {
            "id": 1,
            "title": "Clean Foundations",
            "author": "Author A",
            "year": 2022,
        },
        {
            "id": 2,
            "title": "Testing First Steps",
            "author": "Author B",
            "year": 2024,
        },
    ]


def validate_book_payload(payload: Any) -> tuple[dict[str, Any] | None, str | None]:
    """Validate incoming JSON fields for creating a book.

    Args:
        payload (Any): Parsed JSON request body from the client.

    Returns:
        tuple[dict[str, Any] | None, str | None]: A normalized dictionary with
        ``title``, ``author``, and ``year`` if valid, or ``(None, error_message)``
        if validation fails.
    """
    if not isinstance(payload, dict):
        return None, "Request body must be a JSON object."

    title = payload.get("title")
    author = payload.get("author")
    year = payload.get("year")

    if not isinstance(title, str) or not title.strip():
        return None, "Field 'title' must be a non-empty string."

    if not isinstance(author, str) or not author.strip():
        return None, "Field 'author' must be a non-empty string."

    if isinstance(year, bool) or not isinstance(year, int):
        return None, "Field 'year' must be an integer."

    if year < MIN_PUBLICATION_YEAR or year > MAX_PUBLICATION_YEAR:
        return (
            None,
            f"Field 'year' must be between {MIN_PUBLICATION_YEAR} and {MAX_PUBLICATION_YEAR}.",
        )

    return {
        "title": title.strip(),
        "author": author.strip(),
        "year": year,
    }, None


def find_book_index(books: list[dict[str, Any]], book_id: int) -> int | None:
    """Find the list index of a book by its numeric ID.

    Args:
        books (list[dict[str, Any]]): Current in-memory list of books.
        book_id (int): Target book identifier.

    Returns:
        int | None: Zero-based index if found, otherwise ``None``.
    """
    for index, book in enumerate(books):
        if book["id"] == book_id:
            return index
    return None


def create_app() -> Flask:
    """Create and configure the Flask bookshelf application.

    Returns:
        Flask: Configured Flask application instance with isolated in-memory
        book storage.
    """
    app = Flask(__name__)
    books = get_seed_books()
    next_id = max((book["id"] for book in books), default=0) + 1

    @app.get("/books")
    def list_books() -> tuple[Response, int]:
        """Return all books currently stored in the bookshelf.

        Returns:
            tuple[Response, int]: JSON object containing ``books`` list and HTTP 200.
        """
        return jsonify({"books": books}), 200

    @app.get("/books/<int:book_id>")
    def get_book(book_id: int) -> tuple[Response, int]:
        """Return a single book by ID.

        Args:
            book_id (int): Numeric identifier of the requested book.

        Returns:
            tuple[Response, int]: Matching book JSON with HTTP 200, or an error
            JSON payload with HTTP 404 if not found.
        """
        index = find_book_index(books, book_id)
        if index is None:
            return jsonify({"error": "Book not found."}), 404
        return jsonify(books[index]), 200

    @app.post("/books")
    def create_book() -> tuple[Response, int]:
        """Validate input JSON and add a new book to the bookshelf.

        Returns:
            tuple[Response, int]: Created book JSON with HTTP 201, or validation
            error JSON with HTTP 400.
        """
        nonlocal next_id
        if not request.is_json:
            return jsonify({"error": "Content-Type must be application/json."}), 400

        payload = request.get_json(silent=True)
        validated, error = validate_book_payload(payload)
        if error is not None or validated is None:
            return jsonify({"error": error}), 400

        new_book = {"id": next_id, **validated}
        next_id += 1
        books.append(new_book)
        return jsonify(new_book), 201

    @app.delete("/books/<int:book_id>")
    def delete_book(book_id: int) -> tuple[Response, int]:
        """Delete a book by ID from the bookshelf.

        Args:
            book_id (int): Numeric identifier of the book to delete.

        Returns:
            tuple[Response, int]: JSON confirmation with HTTP 200, or an error
            JSON payload with HTTP 404 if not found.
        """
        index = find_book_index(books, book_id)
        if index is None:
            return jsonify({"error": "Book not found."}), 404
        removed = books.pop(index)
        return jsonify({"deleted": removed["id"]}), 200

    return app
