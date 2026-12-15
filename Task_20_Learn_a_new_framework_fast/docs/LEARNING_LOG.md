# FastAPI Learning Log

## Official Documentation Verified
- FastAPI Lifespan Events (`@asynccontextmanager` + `lifespan=lifespan`, replacing deprecated `@app.on_event("startup")`): https://fastapi.tiangolo.com/advanced/events/
- FastAPI Handling Errors (`@app.exception_handler(...)` + `JSONResponse`): https://fastapi.tiangolo.com/tutorial/handling-errors/
- FastAPI Body Fields (`pydantic.Field` constraints inside `BaseModel` vs `fastapi.Body`): https://fastapi.tiangolo.com/tutorial/body-fields/

## Concept-by-Concept Notes
1. **Minimal `/health` & `TestClient`:** FastAPI routes return dicts that serialize to JSON automatically. Testing with `with TestClient(app) as client:` triggers lifespan startup/shutdown.
2. **Pydantic v2 Validation (`app/models.py`):** `Field(min_length=..., ge=..., le=..., pattern=...)` plus `@field_validator` rejects whitespace-only titles with HTTP `422 Unprocessable Entity` automatically.
3. **Dependencies (`app/db.py`):** `yield` dependencies (`get_db`) open a SQLite connection per request and close it in `finally:`, injected via `Annotated[sqlite3.Connection, Depends(get_db)]`.
4. **Lifespan (`app/main.py`):** `@asynccontextmanager` runs `init_db()` before `yield` on startup; older `@app.on_event("startup")` is deprecated in official FastAPI docs.
5. **Custom Error Handler (`app/errors.py`):** Raising `BookNotFoundError` is caught globally by `@app.exception_handler(BookNotFoundError)` and returns a consistent JSON 404 body.

## What AI Taught Well vs Had to Check or Fix

| Topic | What AI Taught Well | What I Had to Check or Fix |
| :--- | :--- | :--- |
| `lifespan` context manager | Cleanly showed `asynccontextmanager` + `with TestClient(app)` | Checked official FastAPI docs to confirm `@app.on_event` is deprecated |
| Pydantic v2 `Field` | Generated `ge`/`le`/`pattern` constraints accurately | Had to add `@field_validator` for whitespace-only `"   "` strings because `min_length=1` accepts spaces |
| `TestClient` + `httpx` | Scaffolded `TestClient` tests quickly | Observed `StarletteDeprecationWarning: Using httpx with starlette.testclient is deprecated; install httpx2 instead` when running pytest |
| `pytest` module imports | Wrote clean `from app.main import app` imports | Fresh-clone bare `pytest -v` needed `pyproject.toml` (`pythonpath = ["."]`) so `app` imports without `python -m pytest` |
