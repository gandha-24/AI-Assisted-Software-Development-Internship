Done means the "Book Catalogue" Flask + SQLite app has a planned, incrementally built, diff-reviewed search-and-filter feature (`GET /books/search` and HTML UI) with 20 passing `pytest` tests and verified fresh-clone setup.

## What this does

Book Catalogue stores 40 made-up books in SQLite (`app/seed.py`) and serves a web UI at `/`, full list at `GET /books`, single item at `GET /books/<id>`, and multi-parameter search/filtering/sorting/pagination at `GET /books/search`.

> **Plan, Diffs, and Review Mapping:** The Antigravity agent first wrote [`docs/PLAN.md`](./docs/PLAN.md) before any feature code, then implemented one small step per commit while saving each commit's patch into [`docs/diffs/`](./docs/diffs/) and reviewing every diff in [`docs/REVIEW_NOTES.md`](./docs/REVIEW_NOTES.md).

## How to run it

From the repository root in Windows PowerShell (after cloning):

```powershell
cd Task_13_Build_a_full_feature_with_an_agent
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest -v
python -m app.seed
python run.py
```

Open `http://127.0.0.1:5000/` in your browser, or query the search endpoint from PowerShell:

```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:5000/books/search?genre=Technology&min_rating=4.5&sort=rating&order=desc"
```

## Output evidence

Real terminal output from `pytest -v`, `python -m app.seed`, and a live `GET /books/search` request is saved in [`docs/output.txt`](./docs/output.txt).

## How I used AI

- The AI agent in **Antigravity** drafted the baseline Book Catalogue app (`app/db.py`, `app/seed.py`, `app/app.py`), `docs/PLAN.md`, the 6 incremental search feature commits, `tests/test_search.py`, and the documentation.
- I verified every commit by running `pytest` before committing, exporting each commit diff to `docs/diffs/step_01`–`step_06`, catching an unescaped `LIKE` wildcard bug (`q=%` returning all 40 books instead of `0`) during review, adding a failing test first, fixing it with `ESCAPE '\'`, and testing a live Flask server and fresh clone.

## Key decisions

- Separated baseline (`test_baseline.py`) from feature code (`app/search.py`, `test_search.py`) so baseline endpoints stayed intact.
- Used `ALLOWED_SORT_COLUMNS` and `ALLOWED_ORDERS` allowlists for `ORDER BY` (which SQLite cannot parameterise with `?`) and `?` placeholders for every filter value.
- Escaped `\`, `%`, and `_` in `q` with `ESCAPE '\'` so literal punctuation in search queries cannot act as SQL `LIKE` wildcards.
- Built table cells in JavaScript via `document.createElement` and `textContent` instead of `innerHTML` to avoid DOM XSS.

## What I learned

<!-- Edit in your own words before submitting -->

- Writing `docs/PLAN.md` before coding kept each feature commit small, focused, and easy to verify.
- Exporting and reading actual `git show` diffs caught a real `LIKE` wildcard bug (`q=%` matching all 40 rows) that happy-path tests missed.
- SQLite `?` placeholders protect values in `WHERE` and `LIMIT`, but `ORDER BY` column names and directions still require strict allowlist mapping.
- Returning clear HTTP `400` JSON errors for bad query parameters (`nan`, `year_min > year_max`, bad `sort`) keeps both API callers and the HTML UI predictable.
- Checking a live server call alongside `pytest` confirms seeding, routing, and JSON serialization all work together on a fresh setup.

## One thing I would do differently next time

Add a dedicated `tests/test_search.py` case for `%` and `_` wildcards right in Step 1's test plan instead of catching it later during diff review.

## Done Checklist

- [x] Baseline app in `app/` with `books` table, 40-book seed script (`app/seed.py`), `GET /books`, `GET /books/<id>`, HTML `/`, and baseline tests
- [x] [`docs/PLAN.md`](./docs/PLAN.md) committed before feature implementation
- [x] Feature built in small commits with 6 saved patches in [`docs/diffs/`](./docs/diffs/)
- [x] Parameterised SQL, whitelisted sort columns, HTTP `400` validation errors, and HTML search/filter UI wired to `/books/search`
- [x] [`docs/REVIEW_NOTES.md`](./docs/REVIEW_NOTES.md) documents diff reviews, real wildcard fix, summary, and plan vs. result
- [x] 20 `pytest` tests pass, output saved to [`docs/output.txt`](./docs/output.txt), and fresh-clone check passes
