"""Unit and endpoint tests for Book Catalogue search and filtering."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from app.db import get_connection, init_db
from app.search import parse_search_params, search_books
from app.seed import seed_books


def test_parse_search_params_defaults() -> None:
    params = parse_search_params({})
    assert params.q == ""
    assert params.genre == ""
    assert params.year_min is None
    assert params.year_max is None
    assert params.min_rating is None
    assert params.available is None
    assert params.sort == "title"
    assert params.order == "asc"
    assert params.page == 1
    assert params.page_size == 10


def test_parse_search_params_valid_values() -> None:
    params = parse_search_params(
        {
            "q": "  python ",
            "genre": "Technology",
            "year_min": "2020",
            "year_max": "2025",
            "min_rating": "4.5",
            "available": "true",
            "sort": "RATING",
            "order": "DESC",
            "page": "2",
            "page_size": "5",
        }
    )
    assert params.q == "python"
    assert params.available is True
    assert params.sort == "rating"
    assert params.order == "desc"
    assert params.page == 2
    assert params.page_size == 5


@pytest.mark.parametrize(
    "bad_args",
    [
        {"year_min": "abc"},
        {"year_min": "2024", "year_max": "2020"},
        {"min_rating": "5.5"},
        {"min_rating": "nan"},
        {"available": "maybe"},
        {"sort": "author; DROP TABLE books"},
        {"order": "random"},
        {"page": "0"},
        {"page_size": "100"},
    ],
)
def test_parse_search_params_rejects_invalid_inputs(bad_args) -> None:
    with pytest.raises(ValueError):
        parse_search_params(bad_args)


def test_search_books_filters_sorts_and_paginates() -> None:
    conn = get_connection(":memory:")
    init_db(conn)
    seed_books(conn)

    params = parse_search_params(
        {
            "genre": "technology",
            "available": "true",
            "min_rating": "4.5",
            "sort": "rating",
            "order": "desc",
            "page": "1",
            "page_size": "2",
        }
    )
    result = search_books(conn, params)
    assert result["total"] == 5
    assert result["total_pages"] == 3
    assert len(result["items"]) == 2
    assert result["items"][0]["rating"] >= result["items"][1]["rating"]
    assert all(b["genre"] == "Technology" and b["available"] for b in result["items"])
