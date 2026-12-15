"""Baseline tests for the Book Catalogue app."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from app.app import create_app


@pytest.fixture()
def client():
    app = create_app(":memory:")
    app.config["TESTING"] = True
    return app.test_client()


def test_list_books_returns_40_seeded_books(client) -> None:
    resp = client.get("/books")
    assert resp.status_code == 200
    data = resp.get_json()
    assert len(data["books"]) == 40
    assert data["books"][0]["title"] == "Echoes of Harbor Town"


def test_get_book_by_id_and_not_found(client) -> None:
    resp = client.get("/books/1")
    assert resp.status_code == 200
    assert resp.get_json()["genre"] == "Fiction"

    missing = client.get("/books/9999")
    assert missing.status_code == 404
    assert missing.get_json() == {"error": "Book not found."}


def test_index_renders_html_catalogue(client) -> None:
    resp = client.get("/")
    assert resp.status_code == 200
    html = resp.get_data(as_text=True)
    assert "Book Catalogue" in html
    assert "Echoes of Harbor Town" in html
