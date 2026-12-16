Done = a complete "Campus Lost and Found" Flask + SQLite web app is specified, built, security-hardened, tested at 89% coverage, and packaged for deployment.
Result = 4/4 pytest tests passing (89% coverage in `docs/output.txt`), real Playwright screenshots captured (`docs/screenshots/`), deployment status **not deployed yet** (`Docker build: not verified`, daemon not running).

## What this does
- Implements user registration, login/logout (`werkzeug.security`), CSRF protection, and generic login errors.
- Lets users post lost/found items, search and filter by keyword/kind/category/status, mark items as returned, and edit/delete only their own posts (`403` otherwise).
- Exposes `GET /health`, security headers, `Dockerfile`, `Procfile`, `render.yaml`, and `scripts/smoke_test.ps1`.

## How to run it
From `Task_30_Capstone_AI_assisted_product` in PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest -v --cov=app --cov-report=term-missing
$env:SECRET_KEY = "local-dev-only-secret-key"
python -m flask --app wsgi:app run --port 8000
```

## Architecture & Output Evidence
- Architecture & Mermaid diagram: [`docs/ARCHITECTURE.md`](./docs/ARCHITECTURE.md)
- Requirements: [`docs/REQUIREMENTS.md`](./docs/REQUIREMENTS.md)
- Real test & coverage output (`4 passed`, `89%`): [`docs/output.txt`](./docs/output.txt)
- Screenshots: `docs/screenshots/login.png`, `docs/screenshots/list.png`, `docs/screenshots/new_item.png`

## Human step (exact instructions)
1. Deploy to Render (or another host) using [`DEPLOY.md`](./DEPLOY.md) and verify with `.\scripts\smoke_test.ps1 -Url "<live-url>"`.
2. Update the deployment status above with your live URL.
3. Record the 2-minute demo using [`docs/DEMO_VIDEO.md`](./docs/DEMO_VIDEO.md) and paste the link there.

## How I used AI
<!-- Draft written from real work; edit in your own words before submitting -->
- The Antigravity AI agent drafted `REQUIREMENTS.md`, `ARCHITECTURE.md`, the Flask `app/` package, Jinja2 templates, pytest suite, and deployment configs.
- See [`docs/RESPONSIBLE_AI_USE.md`](./docs/RESPONSIBLE_AI_USE.md) for the full component-by-component review and real session issues found.

## Key decisions
<!-- Draft written from real work; edit in your own words before submitting -->
1. **Server-rendered Jinja2 templates instead of a separate SPA frontend:**
   - *Alternative:* Build a React/Vite frontend talking to JSON endpoints.
   - *Trade-off:* Keeps the project compact, easy to test with Flask `test_client`, and deployable as a single `gunicorn` service.
2. **Enforce `SECRET_KEY` via environment variable outside `TESTING`:**
   - *Alternative:* Fall back to a hardcoded development secret.
   - *Trade-off:* Prevents accidental production deployment with an insecure default key.

## What I learned
<!-- Draft written from real work; edit in your own words before submitting -->
- Writing `REQUIREMENTS.md` and `ARCHITECTURE.md` before coding keeps routes, schema, and security boundaries clean.
- Ownership checks (`403`) and CSRF tests (`400`) catch authorization and form-forging bugs immediately.
- Verifying `docker info` before claiming a Docker build keeps documentation honest when the local daemon isn't running.

## One thing I would do differently next time
<!-- Draft written from real work; edit in your own words before submitting -->
Add pagination to the main board so large item lists stay fast.

## Checklist
- [x] `docs/REQUIREMENTS.md` and `docs/ARCHITECTURE.md` written before code
- [x] Flask app factory, env config, parameterized SQL, security headers, `/health`
- [x] `pytest-cov` real coverage measured (`4 passed`, `89%`, `docs/output.txt`)
- [x] `Dockerfile`, `Procfile`, `render.yaml`, `DEPLOY.md`, `scripts/smoke_test.ps1`
- [x] `docs/RESPONSIBLE_AI_USE.md` and `docs/DEMO_VIDEO.md` completed
- [x] Fresh-clone verification passed
- [ ] Deployed to live URL & demo video recorded — **PENDING (needs human)**
