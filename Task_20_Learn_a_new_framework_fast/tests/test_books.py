"""Tests for the Reading List API CRUD endpoints, validation, and error handling."""

from __future__ import annotations

from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from app.main import app


@pytest.fixture()
def client(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> TestClient:
    """Create a TestClient backed by an isolated temporary SQLite database."""
    db_file = tmp_path / "test_books.db"
    monkeypatch.setenv("READING_LIST_DB", str(db_file))
    with TestClient(app) as test_client:
        yield test_client


def test_create_and_list_books(client: TestClient) -> None:
    created = client.post(
        "/books",
        json={"title": "Clean Architecture", "author": "Author A", "year": 2017, "status": "reading"},
    )
    assert created.status_code == 201
    data = created.json()
    assert data["id"] == 1
    assert data["title"] == "Clean Architecture"

    listed = client.get("/books", params={"status": "reading"})
    assert listed.status_code == 200
    assert len(listed.json()) == 1


def test_get_update_delete_book(client: TestClient) -> None:
    created = client.post("/books", json={"title": "Dune", "author": "Author B", "year": 1965}).json()
    book_id = created["id"]

    fetched = client.get(f"/books/{book_id}")
    assert fetched.status_code == 200
    assert fetched.json()["status"] == "to-read"

    updated = client.patch(f"/books/{book_id}", json={"status": "finished"})
    assert updated.status_code == 200
    assert updated.json()["status"] == "finished"

    deleted = client.delete(f"/books/{book_id}")
    assert deleted.status_code == 204

    missing = client.get(f"/books/{book_id}")
    assert missing.status_code == 404
    assert missing.json()["error"] == "not_found"


def test_invalid_book_payload_returns_422(client: TestClient) -> None:
    bad = client.post("/books", json={"title": "   ", "author": "Author C", "year": 1200})
    assert bad.status_code == 422


def test_openapi_docs_available(client: TestClient) -> None:
    docs = client.get("/docs")
    assert docs.status_code == 200
    schema = client.get("/openapi.json")
    assert schema.status_code == 200
    assert "/books" in schema.json()["paths"]
