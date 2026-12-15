# Feature Plan – Book Catalogue Search with Filters

## Goal

Add a fast, safe, paginated `GET /books/search` API endpoint and wire interactive search/filter controls into the HTML Book Catalogue page without breaking the existing `GET /books`, `GET /books/<id>`, or `/` baseline behaviour.

---

## User Stories

1. **As a reader**, I want to search books by a partial title or author name (`q`) so I can find titles quickly.
2. **As a reader**, I want to filter books by `genre`, publication year range (`year_min`, `year_max`), minimum rating (`min_rating`), and availability (`available`) so I only see books I can borrow.
3. **As a reader**, I want to sort matching books by `title`, `year`, or `rating` in `asc` or `desc` order.
4. **As a user**, I want paginated results (`page`, `page_size`) so large catalogues stay easy to browse.
5. **As a developer**, I want invalid query parameters to fail with HTTP `400` and a clear JSON error instead of causing SQL errors or crashes.

---

## Proposed Implementation Steps (7 Small, Testable Steps)

1. **Step 1 – Query Parameter Validation (`app/search.py`):** Parse and validate `q`, `genre`, `year_min`, `year_max`, `min_rating`, `available`, `sort`, `order`, `page`, and `page_size`; write unit tests for valid and invalid inputs.
2. **Step 2 – Parameterised SQL Query Builder (`app/search.py`):** Build dynamic `WHERE`, whitelisted `ORDER BY`, `LIMIT`/`OFFSET`, and `COUNT(*)` queries using `?` placeholders; test filtering, sorting, and pagination against SQLite.
3. **Step 3 – Flask Endpoint `GET /books/search` (`app/app.py`):** Wire `parse_search_params` + `search_books` into `/books/search`, returning `200` JSON or `400 {"error": "..."}`; add endpoint tests.
4. **Step 4 – Edge-Case & Security Tests (`tests/test_search.py`):** Verify SQL injection payloads in `q`/`genre`, invalid `sort`/`order`, `year_min > year_max`, `min_rating` bounds (`0.0`–`5.0`), and `LIKE` wildcard characters (`%`, `_`).
5. **Step 5 – HTML Search & Filter UI (`app/templates/index.html`):** Add search box, genre dropdown/input, year range, min rating, availability checkbox, sort/order selectors, and pagination controls wired via `fetch("/books/search?...")`.
6. **Step 6 – Diff Review Polish & Edge Fixes:** Inspect all generated patches (`docs/diffs/`) and fix any real validation, `LIKE`-escaping, or UI issues discovered during review.
7. **Step 7 – Documentation & Fresh-Clone Verification:** Record `docs/REVIEW_NOTES.md`, capture `docs/output.txt`, write `README.md`, and verify from a fresh git clone.

---

## API Design: `GET /books/search`

### Query Parameters

| Parameter | Type | Default | Validation Rules |
| :--- | :--- | :--- | :--- |
| `q` | string | `""` | Optional substring matched case-insensitively against `title` or `author` (max 100 chars) |
| `genre` | string | `""` | Optional case-insensitive exact genre match (max 50 chars) |
| `year_min` | integer | `None` | Optional integer (`1450`–`2100`); must be `<= year_max` when both provided |
| `year_max` | integer | `None` | Optional integer (`1450`–`2100`); must be `>= year_min` when both provided |
| `min_rating` | float | `None` | Optional finite float between `0.0` and `5.0` inclusive |
| `available` | boolean string | `None` | Optional; accepts `"true"`, `"false"`, `"1"`, `"0"` (case-insensitive) |
| `sort` | string | `"title"` | Must be in whitelist: `title`, `year`, `rating` |
| `order` | string | `"asc"` | Must be `asc` or `desc` (case-insensitive) |
| `page` | integer | `1` | Integer `>= 1` |
| `page_size` | integer | `10` | Integer between `1` and `50` inclusive |

### Success Response (`200 OK`)

```json
{
  "items": [
    {
      "id": 14,
      "title": "Debugging Without Panic",
      "author": "Author Fourteen",
      "genre": "Technology",
      "year": 2025,
      "rating": 4.9,
      "available": true
    }
  ],
  "total": 1,
  "page": 1,
  "page_size": 10,
  "total_pages": 1
}
```

### Error Response (`400 Bad Request`)

```json
{
  "error": "Parameter 'sort' must be one of: title, year, rating."
}
```

---

## Risks & Mitigations

- **SQL Injection via `sort`, `order`, or filter values:** Use `?` parameter placeholders for every user value and map `sort` / `order` strictly through an allowlist dictionary (`ALLOWED_SORT_COLUMNS`) rather than interpolating query parameters into SQL.
- **Bad or out-of-range query parameters:** Validate integers, floats (`nan`/`inf`), booleans, and min/max bounds before touching SQLite, returning HTTP `400` with a clear message.
- **LIKE wildcard edge cases & performance:** Escape `%` and `_` in `q` (using `ESCAPE '\'`) so literal search characters do not act as wildcards, and keep pagination (`LIMIT`/`OFFSET`) bounded (`page_size <= 50`).
