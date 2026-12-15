Done = a framework I have not used (FastAPI) is learned with AI as tutor, a small app is built, and a learning log shows what AI taught well and what needed checking in the official docs.
Result = Reading List API built with FastAPI, Pydantic v2, SQLite, `lifespan`, `Depends`, custom exception handler, and `/docs`, with 5/5 `TestClient` pytest tests passing.

## What this does
- Implements a Reading List CRUD API (`GET /health`, `GET /books`, `POST /books`, `GET /books/{id}`, `PATCH /books/{id}`, `DELETE /books/{id}`) backed by SQLite (`app/db.py`).
- Validates payloads with Pydantic v2 (`app/models.py`), handles missing books via `@app.exception_handler(BookNotFoundError)` (`app/errors.py`), and initializes the schema in `lifespan` (`app/main.py`).
- Exposes interactive Swagger UI at `/docs` and OpenAPI JSON at `/openapi.json`.

## How to run it
From `Task_20_Learn_a_new_framework_fast` in PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest -v
uvicorn app.main:app --reload
```

Then open `http://127.0.0.1:8000/docs` in a browser.

## Output evidence
Real `pytest -v` output is saved in [`docs/output.txt`](./docs/output.txt).

## FastAPI vs Flask (10-line comparison)
1. FastAPI validates request bodies and query params automatically via Pydantic; Flask requires manual checks or extra libraries.
2. FastAPI generates `/docs` (Swagger UI) and `/openapi.json` out of the box; Flask needs extensions like Flasgger.
3. FastAPI uses `Depends(...)` with `yield` for clean per-request resource setup/teardown; Flask uses `g` and `@app.teardown_appcontext`.
4. FastAPI supports `async def` handlers natively on ASGI (`uvicorn`); Flask is WSGI-first (sync by default).
5. Flask is simpler for server-rendered HTML templates (Jinja2); FastAPI shines for typed JSON APIs.

## How I used AI
- The Antigravity AI agent acted as FastAPI tutor and drafted the initial `/health` app, Pydantic models, SQLite dependency, routes, and `TestClient` tests.
- I verified `lifespan`, `Field`, and `@app.exception_handler` against official FastAPI documentation, added whitespace trimming via `@field_validator`, and recorded real observations (including the `httpx2` `StarletteDeprecationWarning`) in [`docs/LEARNING_LOG.md`](./docs/LEARNING_LOG.md).

## Key decisions
1. **Raw `sqlite3` with `Depends(get_db)` instead of SQLModel/SQLAlchemy:**
   - *Alternative:* Use SQLModel ORM.
   - *Trade-off:* Keeps dependencies minimal and makes SQL + connection lifecycle transparent while learning FastAPI's dependency injection.
2. **Custom `BookNotFoundError` + `@app.exception_handler` instead of repeating `HTTPException(404)`:**
   - *Alternative:* Raise `HTTPException(status_code=404)` in each route.
   - *Trade-off:* Centralizes the 404 JSON format (`{"error": "not_found", ...}`) in one place.

## What I learned
<!-- Edit in your own words before submitting -->
- `min_length=1` in Pydantic `Field` still allows `"   "`, so a `@field_validator` is needed for blank strings.
- `TestClient(app)` must be used as a `with` context manager so `lifespan` startup/shutdown actually runs during tests.
- FastAPI's official docs replaced `@app.on_event("startup")` with `@asynccontextmanager` `lifespan`.
- Running `pytest -v` directly in a fresh clone requires `pythonpath = ["."]` in `pyproject.toml`.
- `starlette.testclient` currently emits a `StarletteDeprecationWarning` about `httpx` vs `httpx2`.

## One thing I would do differently next time
Add pagination (`limit` and `offset` query params) to `GET /books` and test `uvicorn` startup in a brief smoke script.

## Checklist
- [x] Minimal `/health` endpoint built first
- [x] Reading List CRUD with Pydantic v2 validation, SQLite, `Depends`, `lifespan`, custom error handler, and `/docs`
- [x] `TestClient` pytest tests (including invalid input `422` and `404`) passing
- [x] Official FastAPI docs verified in `docs/LEARNING_LOG.md`
- [x] `FastAPI vs Flask` comparison included in README
- [x] Fresh-clone verification passed
