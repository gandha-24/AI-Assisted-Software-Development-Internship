"""Unit and API tests for the Flask bookshelf_api application."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from bookshelf_api import create_app


@pytest.fixture()
def client():
    """Create a Flask test client backed by a fresh app instance."""
    app = create_app()
    app.config["TESTING"] = True
    return app.test_client()


def test_list_books_returns_seed_data(client) -> None:
    response = client.get("/books")
    assert response.status_code == 200
    data = response.get_json()
    assert len(data["books"]) == 2
    assert data["books"][0]["title"] == "Clean Foundations"


def test_get_single_book_success_and_not_found(client) -> None:
    ok_resp = client.get("/books/1")
    assert ok_resp.status_code == 200
    assert ok_resp.get_json()["author"] == "Author A"

    missing_resp = client.get("/books/999")
    assert missing_resp.status_code == 404
    assert missing_resp.get_json()["error"] == "Book not found."


def test_create_book_success(client) -> None:
    response = client.post(
        "/books",
        json={"title": "Practical Debugging", "author": "Author C", "year": 2025},
    )
    assert response.status_code == 201
    created = response.get_json()
    assert created["id"] == 3
    assert created["title"] == "Practical Debugging"

    list_resp = client.get("/books")
    assert len(list_resp.get_json()["books"]) == 3


@pytest.mark.parametrize(
    "payload",
    [
        {"title": "", "author": "Author C", "year": 2025},
        {"title": "Valid", "author": "   ", "year": 2025},
        {"title": "Valid", "author": "Author C", "year": "2025"},
        {"title": "Valid", "author": "Author C", "year": True},
        {"title": "Valid", "author": "Author C", "year": 1200},
        {"author": "Author C", "year": 2025},
    ],
)
def test_create_book_validation_errors(client, payload) -> None:
    response = client.post("/books", json=payload)
    assert response.status_code == 400
    assert "error" in response.get_json()


def test_create_book_requires_json_content_type(client) -> None:
    response = client.post("/books", data="plain text", content_type="text/plain")
    assert response.status_code == 400
    assert response.get_json()["error"] == "Content-Type must be application/json."


def test_delete_book_success_and_not_found(client) -> None:
    del_resp = client.delete("/books/1")
    assert del_resp.status_code == 200
    assert del_resp.get_json() == {"deleted": 1}

    after_resp = client.get("/books/1")
    assert after_resp.status_code == 404

    missing_resp = client.delete("/books/1")
    assert missing_resp.status_code == 404
