"""Unit and endpoint tests for Book Catalogue search and filtering."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from app.app import create_app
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


def test_search_endpoint_returns_matching_books_and_400_on_bad_params() -> None:
    app = create_app(":memory:")
    app.config["TESTING"] = True
    client = app.test_client()

    ok_resp = client.get("/books/search?q=Author+Eight&year_min=2023&sort=year&order=desc")
    assert ok_resp.status_code == 200
    data = ok_resp.get_json()
    assert data["total"] == 3
    assert all(item["author"] == "Author Eight" and item["year"] >= 2023 for item in data["items"])

    bad_resp = client.get("/books/search?sort=drop_table")
    assert bad_resp.status_code == 400
    assert "error" in bad_resp.get_json()


def test_search_endpoint_sql_injection_payloads_treated_as_literal() -> None:
    app = create_app(":memory:")
    app.config["TESTING"] = True
    client = app.test_client()

    resp = client.get("/books/search?q=' OR '1'='1")
    assert resp.status_code == 200
    assert resp.get_json()["total"] == 0

    genre_resp = client.get("/books/search?genre=Fiction' OR '1'='1")
    assert genre_resp.status_code == 200
    assert genre_resp.get_json()["total"] == 0


def test_search_endpoint_available_false_year_max_and_page_beyond_end() -> None:
    app = create_app(":memory:")
    app.config["TESTING"] = True
    client = app.test_client()

    unavail = client.get("/books/search?available=false&year_max=2015")
    assert unavail.status_code == 200
    data = unavail.get_json()
    assert data["total"] > 0
    assert all((not b["available"]) and b["year"] <= 2015 for b in data["items"])

    empty_page = client.get("/books/search?page=99&page_size=10")
    assert empty_page.status_code == 200
    ep = empty_page.get_json()
    assert ep["total"] == 40
    assert ep["items"] == []


def test_index_contains_search_filter_controls_wired_to_api() -> None:
    app = create_app(":memory:")
    app.config["TESTING"] = True
    client = app.test_client()

    html = client.get("/").get_data(as_text=True)
    assert 'id="search-form"' in html
    assert 'fetch("/books/search?"' in html
    assert 'id="min-rating"' in html


def test_search_escapes_like_wildcards() -> None:
    app = create_app(":memory:")
    app.config["TESTING"] = True
    client = app.test_client()

    percent_resp = client.get("/books/search?q=%25")
    assert percent_resp.status_code == 200
    assert percent_resp.get_json()["total"] == 0

    underscore_resp = client.get("/books/search?q=_")
    assert underscore_resp.status_code == 200
    assert underscore_resp.get_json()["total"] == 0
