# AI Collaboration Log — Study Planner

- **Planning (`REQUIREMENTS.md`, `DESIGN.md`):** Drafted functional/security requirements and SQLite schema before writing application code.
- **Security & Auth (`security.py`, `auth.py`):** AI drafted CSRF token checking, `LoginRateLimiter`, and `werkzeug.security` hashing; I verified via `pytest` that missing CSRF returns `400`, wrong credentials return generic `"Invalid username or password"`, and 5 failures trigger `429`.
- **Ownership & Edge Cases (`tasks.py`, `tests/test_tasks.py`):** Verified cross-user `toggle`/`delete` returns `403`, missing tasks return `404`, and `SECRET_KEY` missing in prod raises `RuntimeError`.
- **Deployment:** Created `Dockerfile`, `Procfile`, `render.yaml`, and `DEPLOY.md`; live cloud deployment is marked **PENDING (needs human)** because no hosting credentials exist in this environment.
