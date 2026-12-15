"""Custom domain exceptions for Reading List API."""

from __future__ import annotations


class BookNotFoundError(Exception):
    """Raised when a requested book ID does not exist."""

    def __init__(self, book_id: int) -> None:
        self.book_id = book_id
        super().__init__(f"Book {book_id} not found")
