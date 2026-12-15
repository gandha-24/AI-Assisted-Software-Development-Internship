Done = a full multi-user Study Planner web app (Flask + SQLite) is designed, tested (>=80% coverage), security-hardened, and packaged for deployment.
Result = 10/10 pytest tests passing at **98% coverage** (`docs/output.txt`); **DEPLOYMENT: PENDING (needs human)** (live hosting credentials are not available here; see `DEPLOY.md`).

## What this does
- Implements user registration, login/logout (`werkzeug.security` password hashing), and per-user study task CRUD (`title`, `due_date`, `priority`, `completed`) with responsive HTML/CSS.
- Enforces CSRF tokens on all POST forms, sliding-window login rate limiting (`429`), strict per-user authorization (`403`/`404`), `HttpOnly`/`SameSite=Lax`/`Secure` session cookies, security headers, and `GET /health`.
- Includes `Dockerfile`, `Procfile`, `render.yaml`, `DEPLOY.md`, and `scripts/smoke_test.ps1`.

## How to run it
From `Task_23_Ship_an_app_with_AI_help` in PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest -v --cov=study_planner --cov-report=term-missing
$env:SECRET_KEY = "local-dev-only-secret-key"
python -m flask --app wsgi:app run --port 8000
```

## Output evidence
Real `pytest -v --cov=study_planner --cov-report=term-missing` output (10 passed, 98% coverage) is saved in [`docs/output.txt`](./docs/output.txt).

## How I used AI
- The Antigravity AI agent drafted `REQUIREMENTS.md`, `DESIGN.md`, the `study_planner/` Flask factory and blueprints, Jinja2 templates, pytest suite, and deployment configs.
- I verified every security control with automated tests (CSRF `400`, rate limit `429`, cross-user `403`, missing `SECRET_KEY` `RuntimeError`, security headers) and marked live cloud deployment **PENDING (needs human)**.

## Key decisions
See [`docs/DECISIONS.md`](./docs/DECISIONS.md) for trade-offs on custom CSRF vs `Flask-WTF`, in-memory rate limiting vs Redis, and failing fast on missing `SECRET_KEY`.

## What I learned
<!-- Edit in your own words before submitting -->
- Using `session.clear()` on login prevents session fixation, while `hmac.compare_digest` avoids timing leaks in CSRF checks.
- Testing `create_app({"TESTING": True, ...})` lets tests run without production `SECRET_KEY` while still verifying `load_config(testing=False)` fails fast.
- Cross-user authorization tests (`403` vs `404`) catch IDOR bugs early before an app ever ships.
- `gunicorn` is a Linux/POSIX WSGI server, so on Windows local runs use `flask --app wsgi:app run` while Docker/Render use `gunicorn`.
- High test coverage (98%) comes naturally when each security requirement has its own dedicated test.

## One thing I would do differently next time
Persist rate-limiter state in SQLite or Redis so limits survive restarts and multi-worker deployments.

## Checklist
- [x] `docs/REQUIREMENTS.md` and `docs/DESIGN.md` written before code
- [x] Flask app factory, env config (`SECRET_KEY` required in prod), SQLite schema
- [x] Password hashing, CSRF, rate limit, cookie flags, authorization (`403`/`404`), security headers, `/health`
- [x] `pytest-cov` >= 80% achieved (98% real measured, `docs/output.txt`)
- [x] `Dockerfile`, `Procfile`, `render.yaml`, `DEPLOY.md`, `scripts/smoke_test.ps1`
- [ ] Live cloud deployment — **PENDING (needs human)** (`DEPLOY.md`)
- [x] Fresh-clone verification passed
