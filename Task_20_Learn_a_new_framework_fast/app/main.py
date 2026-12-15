"""Reading List API built with FastAPI, Pydantic v2, and SQLite."""

from __future__ import annotations

import sqlite3
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from typing import Annotated

from fastapi import Depends, FastAPI, Query, Request, Response, status
from fastapi.responses import JSONResponse

from app.db import get_db, init_db
from app.errors import BookNotFoundError
from app.models import BookCreate, BookRead, BookUpdate


@asynccontextmanager
async def lifespan(_app: FastAPI) -> AsyncIterator[None]:
    """Initialize SQLite schema at application startup."""
    init_db()
    yield


app = FastAPI(title="Reading List API", version="1.0.0", lifespan=lifespan)

DbDep = Annotated[sqlite3.Connection, Depends(get_db)]


@app.exception_handler(BookNotFoundError)
async def book_not_found_handler(_request: Request, exc: BookNotFoundError) -> JSONResponse:
    """Return a structured 404 JSON payload when a book is missing."""
    return JSONResponse(
        status_code=status.HTTP_404_NOT_FOUND,
        content={"error": "not_found", "detail": str(exc), "book_id": exc.book_id},
    )


@app.get("/health")
def health() -> dict[str, str]:
    """Return service health status."""
    return {"status": "ok"}


@app.get("/books", response_model=list[BookRead])
def list_books(
    db: DbDep,
    status_filter: Annotated[str | None, Query(alias="status")] = None,
) -> list[BookRead]:
    """List books, optionally filtered by reading status."""
    if status_filter is not None:
        rows = db.execute(
            "SELECT id, title, author, year, status FROM books WHERE status = ? ORDER BY id",
            (status_filter,),
        ).fetchall()
    else:
        rows = db.execute("SELECT id, title, author, year, status FROM books ORDER BY id").fetchall()
    return [BookRead(**dict(row)) for row in rows]


@app.post("/books", response_model=BookRead, status_code=status.HTTP_201_CREATED)
def create_book(payload: BookCreate, db: DbDep) -> BookRead:
    """Create a new book entry."""
    cur = db.execute(
        "INSERT INTO books (title, author, year, status) VALUES (?, ?, ?, ?)",
        (payload.title, payload.author, payload.year, payload.status),
    )
    db.commit()
    row = db.execute(
        "SELECT id, title, author, year, status FROM books WHERE id = ?",
        (cur.lastrowid,),
    ).fetchone()
    return BookRead(**dict(row))


@app.get("/books/{book_id}", response_model=BookRead)
def get_book(book_id: int, db: DbDep) -> BookRead:
    """Fetch a single book by ID."""
    row = db.execute(
        "SELECT id, title, author, year, status FROM books WHERE id = ?",
        (book_id,),
    ).fetchone()
    if row is None:
        raise BookNotFoundError(book_id)
    return BookRead(**dict(row))


@app.patch("/books/{book_id}", response_model=BookRead)
def update_book(book_id: int, payload: BookUpdate, db: DbDep) -> BookRead:
    """Update one or more fields of an existing book."""
    existing = db.execute(
        "SELECT id, title, author, year, status FROM books WHERE id = ?",
        (book_id,),
    ).fetchone()
    if existing is None:
        raise BookNotFoundError(book_id)
    updates = payload.model_dump(exclude_unset=True)
    merged = {**dict(existing), **updates}
    db.execute(
        "UPDATE books SET title = ?, author = ?, year = ?, status = ? WHERE id = ?",
        (merged["title"], merged["author"], merged["year"], merged["status"], book_id),
    )
    db.commit()
    return BookRead(**merged)


@app.delete("/books/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_book(book_id: int, db: DbDep) -> Response:
    """Delete a book by ID."""
    cur = db.execute("DELETE FROM books WHERE id = ?", (book_id,))
    db.commit()
    if cur.rowcount == 0:
        raise BookNotFoundError(book_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
