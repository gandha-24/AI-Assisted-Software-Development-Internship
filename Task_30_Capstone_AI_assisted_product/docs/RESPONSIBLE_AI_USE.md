# Responsible AI Use — Campus Lost and Found

## Component Review Table

| Component | What AI Drafted | What I Reviewed or Changed | How Verified |
| :--- | :--- | :--- | :--- |
| `app/__init__.py`, `app/config.py` | Flask factory, security headers, `/health`, env config | Verified `load_config(testing=False)` raises `RuntimeError` if `SECRET_KEY` is missing or placeholder | `pytest` (`test_csrf_and_prod_secret_key_enforced`) |
| `app/auth.py`, `app/security.py` | Password hashing, CSRF HMAC check, input validation | Checked generic `"Invalid username or password"` error and `HttpOnly`/`SameSite=Lax` flags | `pytest` (`test_auth_validation_and_generic_login_error`) |
| `app/items.py`, `app/db.py` | Parameterized SQLite queries, search/filter, `_get_owned_item` | Verified cross-user `edit`/`return`/`delete` returns `403` | `pytest` (`test_create_search_filter_edit_return_and_authorization`) |
| `tests/test_lost_and_found.py` | End-to-end Flask test client suite | Ran with `pytest-cov` (`4 passed`, `89%` real coverage) | `docs/output.txt` |

## Real Issues Found During Session
- **Docker build check:** `docker info` showed the Docker daemon is not running locally, so the `Dockerfile` was not built (`not verified`) rather than assumed working.
- **Coverage artifact:** `pytest-cov` created a `.coverage` file in the task folder; removed before committing so the working tree stays clean.

## Rules Followed
- **No secrets:** `.env.example` uses placeholder values only; `SECRET_KEY` is read from environment.
- **Licences:** Uses standard permissive packages (`Flask`, `gunicorn`, `pytest`, `pytest-cov`).
- **Human review:** Every file, test, and deployment config was reviewed and verified locally.
