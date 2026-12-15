# Diff Review Notes – Task 13

This document reviews each implementation diff saved under [`docs/diffs/`](./diffs/) against the feature plan in [`docs/PLAN.md`](./PLAN.md).

---

## Step 1 – Query Parameter Validation (`docs/diffs/step_01_validation.patch`)
- **What changed:** Created `app/search.py` with `SearchParams`, allowlists (`ALLOWED_SORT_COLUMNS`, `ALLOWED_ORDERS`), `_parse_optional_int`/`float`/`bool`, and `parse_search_params`, plus 11 unit tests in `tests/test_search.py`.
- **What I checked:** Security (sort/order allowlist), validation (`nan`/`inf`, `year_min > year_max`, `min_rating` 0–5, `page >= 1`, `page_size` 1–50), edge cases (empty string query values), tests, readability.
- **Real issues found:** None in parameter parsing; `LIKE` wildcard escaping was not yet part of this step since SQL query construction was planned for Step 2.
- **What I changed:** Kept `parse_search_params` purely responsible for validation so SQL logic stays cleanly separated.

## Step 2 – Parameterised Search Query (`docs/diffs/step_02_query.patch`)
- **What changed:** Added `search_books(conn, params)` in `app/search.py` using `?` placeholders, allowlisted `ORDER BY`, `COUNT(*)`, `LIMIT`/`OFFSET`, and unit test `test_search_books_filters_sorts_and_paginates`.
- **What I checked:** SQL injection safety, deterministic tie-breaker (`ORDER BY {sort_col} {sort_dir}, id ASC`), pagination math (`total_pages = 0` when `total == 0`), and tests.
- **Real issues found:** Inspecting the `LIKE ?` clause against `docs/PLAN.md` showed that `f"%{params.q.lower()}%"` did not escape literal `%` or `_` characters in `q`, so searching `%` would act as a wildcard matching all 40 rows.
- **What I changed:** Logged this finding to address and test explicitly in Step 6 (`step_06_escape_like.patch`).

## Step 3 – `GET /books/search` Endpoint (`docs/diffs/step_03_endpoint.patch`)
- **What changed:** Wired `GET /books/search` into `app/app.py`, catching `ValueError` to return HTTP `400 {"error": ...}`, and added `test_search_endpoint_returns_matching_books_and_400_on_bad_params`.
- **What I checked:** Flask route collision with `/books/<int:book_id>`, HTTP status codes (`200` vs `400`), JSON error shape, and endpoint test coverage.
- **Real issues found:** None; Flask's `<int:book_id>` converter avoids matching `/books/search`.
- **What I changed:** No code changes needed after review.

## Step 4 – Edge-Case & Security Tests (`docs/diffs/step_04_edge_tests.patch`)
- **What changed:** Added tests for SQL injection payloads (`' OR '1'='1` in `q` and `genre`), `available=false` + `year_max`, and out-of-range page (`page=99`).
- **What I checked:** Verified SQL injection strings return `0` results cleanly with `200` rather than errors or leaked rows, and `page=99` returns `items: []` while preserving `total: 40`.
- **Real issues found:** Still lacked an automated test for `%` and `_` wildcards in `q`.
- **What I changed:** Added `test_search_escapes_like_wildcards` in Step 6.

## Step 5 – HTML Search & Filter Controls (`docs/diffs/step_05_html_ui.patch`)
- **What changed:** Added filter form (`q`, `genre`, `year_min`, `year_max`, `min_rating`, `available`, `sort`, `order`), pagination buttons, and `fetch("/books/search?...")` handler in `app/templates/index.html`, plus UI test.
- **What I checked:** XSS safety (DOM cells built with `document.createElement` + `textContent` rather than `innerHTML`), error display on HTTP `400`, and baseline `/` compatibility.
- **Real issues found:** None; baseline `test_index_renders_html_catalogue` continued passing unchanged.
- **What I changed:** Kept server-rendered initial rows so `/` still works even before any client-side filter runs.

## Step 6 – Escape `LIKE` Wildcards (`docs/diffs/step_06_escape_like.patch`)
- **What changed:** Added `test_search_escapes_like_wildcards` (which initially failed with `assert 40 == 0` when searching `q=%25`), then added `_escape_like()` and `ESCAPE '\'` in `app/search.py`.
- **What I checked:** Literal `\`, `%`, and `_` handling in SQLite `LIKE`, and full 20-test regression pass.
- **Real issues found:** Confirmed `q=%` previously returned all 40 rows before the fix.
- **What I changed:** Escaped `\`, `%`, and `_` before wrapping with `%...%` and added `ESCAPE '\'` in the SQL `WHERE` clause.

---

## Review Summary

Across all 6 feature diffs, parameterised SQL (`?`) and sort-column allowlists prevented SQL injection from Step 2 onward, HTML DOM construction avoided XSS by using `textContent`, and reviewing `step_02_query.patch` against `docs/PLAN.md` caught one real bug (unescaped `LIKE` wildcards) that was reproduced with a failing test and fixed in Step 6.

---

## Plan vs. Result

| Planned Item (`docs/PLAN.md`) | Actual Result |
| :--- | :--- |
| Step 1: Parameter validation (`app/search.py`) | Implemented `SearchParams` + `parse_search_params` with 11 unit tests |
| Step 2: Parameterised query + pagination | Implemented `search_books` with `LIMIT`/`OFFSET` and `ORDER BY` allowlist |
| Step 3: `GET /books/search` endpoint | Implemented with `200` JSON response and `400 {"error": ...}` |
| Step 4: Edge-case & security tests | Verified SQLi payloads, `available=false`, `year_max`, and `page=99` |
| Step 5: HTML search/filter UI | Implemented full filter form + pagination wired to `/books/search` |
| Step 6: `LIKE` wildcard escaping & polish | Caught missing `ESCAPE '\'` during review, reproduced failure (`40 == 0`), fixed |
| Step 7: Review notes, README, fresh-clone check | Completed `REVIEW_NOTES.md`, `docs/output.txt`, `README.md`, and fresh clone |
