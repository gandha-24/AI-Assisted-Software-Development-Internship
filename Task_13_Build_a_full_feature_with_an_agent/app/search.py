"""Search parameter validation and SQL query helpers for Book Catalogue."""

from dataclasses import dataclass
import math
import sqlite3
from typing import Any, Mapping

ALLOWED_SORT_COLUMNS: dict[str, str] = {
    "title": "title",
    "year": "year",
    "rating": "rating",
}
ALLOWED_ORDERS: dict[str, str] = {"asc": "ASC", "desc": "DESC"}

MIN_YEAR = 1450
MAX_YEAR = 2100
MAX_PAGE_SIZE = 50


@dataclass(frozen=True)
class SearchParams:
    """Validated search parameters for GET /books/search."""

    q: str
    genre: str
    year_min: int | None
    year_max: int | None
    min_rating: float | None
    available: bool | None
    sort: str
    order: str
    page: int
    page_size: int


def _parse_optional_int(raw: str | None, name: str) -> int | None:
    if raw is None or raw.strip() == "":
        return None
    try:
        return int(raw.strip())
    except ValueError as exc:
        raise ValueError(f"Parameter '{name}' must be an integer.") from exc


def _parse_optional_float(raw: str | None, name: str) -> float | None:
    if raw is None or raw.strip() == "":
        return None
    try:
        value = float(raw.strip())
    except ValueError as exc:
        raise ValueError(f"Parameter '{name}' must be a number.") from exc
    if math.isnan(value) or math.isinf(value):
        raise ValueError(f"Parameter '{name}' must be a finite number.")
    return value


def _parse_optional_bool(raw: str | None, name: str) -> bool | None:
    if raw is None or raw.strip() == "":
        return None
    normalized = raw.strip().lower()
    if normalized in ("true", "1"):
        return True
    if normalized in ("false", "0"):
        return False
    raise ValueError(f"Parameter '{name}' must be true, false, 1, or 0.")


def parse_search_params(args: Mapping[str, str]) -> SearchParams:
    """Parse and validate query string parameters for book search."""
    q = (args.get("q") or "").strip()
    if len(q) > 100:
        raise ValueError("Parameter 'q' must be at most 100 characters.")

    genre = (args.get("genre") or "").strip()
    if len(genre) > 50:
        raise ValueError("Parameter 'genre' must be at most 50 characters.")

    year_min = _parse_optional_int(args.get("year_min"), "year_min")
    year_max = _parse_optional_int(args.get("year_max"), "year_max")
    if year_min is not None and (year_min < MIN_YEAR or year_min > MAX_YEAR):
        raise ValueError(f"Parameter 'year_min' must be between {MIN_YEAR} and {MAX_YEAR}.")
    if year_max is not None and (year_max < MIN_YEAR or year_max > MAX_YEAR):
        raise ValueError(f"Parameter 'year_max' must be between {MIN_YEAR} and {MAX_YEAR}.")
    if year_min is not None and year_max is not None and year_min > year_max:
        raise ValueError("Parameter 'year_min' cannot be greater than 'year_max'.")

    min_rating = _parse_optional_float(args.get("min_rating"), "min_rating")
    if min_rating is not None and (min_rating < 0.0 or min_rating > 5.0):
        raise ValueError("Parameter 'min_rating' must be between 0.0 and 5.0.")

    available = _parse_optional_bool(args.get("available"), "available")

    sort_raw = (args.get("sort") or "title").strip().lower()
    if sort_raw not in ALLOWED_SORT_COLUMNS:
        raise ValueError("Parameter 'sort' must be one of: title, year, rating.")

    order_raw = (args.get("order") or "asc").strip().lower()
    if order_raw not in ALLOWED_ORDERS:
        raise ValueError("Parameter 'order' must be 'asc' or 'desc'.")

    page = _parse_optional_int(args.get("page"), "page")
    if page is None:
        page = 1
    if page < 1:
        raise ValueError("Parameter 'page' must be at least 1.")

    page_size = _parse_optional_int(args.get("page_size"), "page_size")
    if page_size is None:
        page_size = 10
    if page_size < 1 or page_size > MAX_PAGE_SIZE:
        raise ValueError(f"Parameter 'page_size' must be between 1 and {MAX_PAGE_SIZE}.")

    return SearchParams(
        q=q,
        genre=genre,
        year_min=year_min,
        year_max=year_max,
        min_rating=min_rating,
        available=available,
        sort=sort_raw,
        order=order_raw,
        page=page,
        page_size=page_size,
    )


def _escape_like(text: str) -> str:
    """Escape LIKE wildcards (\\, %, _) so literal queries stay literal."""
    return text.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_")


def search_books(conn: sqlite3.Connection, params: SearchParams) -> dict[str, Any]:
    """Run a parameterised filtered, sorted, and paginated query against books."""
    conditions: list[str] = []
    values: list[Any] = []

    if params.q:
        pattern = f"%{_escape_like(params.q.lower())}%"
        conditions.append(
            "(LOWER(title) LIKE ? ESCAPE '\\' OR LOWER(author) LIKE ? ESCAPE '\\')"
        )
        values.extend([pattern, pattern])

    if params.genre:
        conditions.append("LOWER(genre) = ?")
        values.append(params.genre.lower())

    if params.year_min is not None:
        conditions.append("year >= ?")
        values.append(params.year_min)

    if params.year_max is not None:
        conditions.append("year <= ?")
        values.append(params.year_max)

    if params.min_rating is not None:
        conditions.append("rating >= ?")
        values.append(params.min_rating)

    if params.available is not None:
        conditions.append("available = ?")
        values.append(1 if params.available else 0)

    where_clause = f"WHERE {' AND '.join(conditions)}" if conditions else ""
    sort_col = ALLOWED_SORT_COLUMNS[params.sort]
    sort_dir = ALLOWED_ORDERS[params.order]

    total = conn.execute(
        f"SELECT COUNT(*) FROM books {where_clause}",
        values,
    ).fetchone()[0]

    offset = (params.page - 1) * params.page_size
    rows = conn.execute(
        f"""
        SELECT id, title, author, genre, year, rating, available
        FROM books
        {where_clause}
        ORDER BY {sort_col} {sort_dir}, id ASC
        LIMIT ? OFFSET ?
        """,
        [*values, params.page_size, offset],
    ).fetchall()

    items = [
        {
            "id": row["id"],
            "title": row["title"],
            "author": row["author"],
            "genre": row["genre"],
            "year": row["year"],
            "rating": row["rating"],
            "available": bool(row["available"]),
        }
        for row in rows
    ]
    total_pages = math.ceil(total / params.page_size) if total > 0 else 0
    return {
        "items": items,
        "total": total,
        "page": params.page,
        "page_size": params.page_size,
        "total_pages": total_pages,
    }
