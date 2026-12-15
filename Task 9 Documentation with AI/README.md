Done means `bookshelf_api` has verified Google-style docstrings, accurate API docs, an AI inaccuracy log correcting every draft error, and a verified fresh-clone setup script.

## What this does

`bookshelf_api` is a minimal Flask REST API for managing made-up books in memory via `GET /books`, `GET /books/<id>`, `POST /books`, and `DELETE /books/<id>`, with strict JSON validation and 11 `pytest` tests.

> **Folder Naming Note:** Followed the existing `Task 3`–`Task 7` folder convention in the repository root (`Task 9`).

## How to run it

From a fresh clone in Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest -v
python run.py
```

The server listens on `http://127.0.0.1:5000` by default (configurable with `BOOKSHELF_HOST` and `PORT`; see [`.env.example`](./.env.example)).

To test an endpoint in a second PowerShell window while `run.py` is running:

```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:5000/books" -Method Get
```

To verify a clean clone automatically:

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\verify_fresh_setup.ps1
```

## Documentation & Review Files

- **Raw AI Draft (for comparison):** [`docs/ai_draft_README.md`](./docs/ai_draft_README.md)
- **Inaccuracy Log (7 mistakes caught):** [`docs/inaccuracy_log.md`](./docs/inaccuracy_log.md)
- **Verified API Reference:** [`docs/API.md`](./docs/API.md)

## Screenshot

Real terminal output from running `scripts/verify_fresh_setup.ps1` (cloning into a temporary folder, installing dependencies in a fresh `.venv`, passing all 11 `pytest` tests, starting `run.py`, and hitting `GET /books`) is saved in [`docs/output.txt`](./docs/output.txt).

## How I used AI

- AI generated the initial `bookshelf_api` skeleton, `pytest` cases, and a deliberately unverified first-draft README (`docs/ai_draft_README.md`).
- I ran the code and live HTTP requests (`Invoke-RestMethod`) to catch 7 inaccuracies in the AI draft (wrong port, missing venv/pip setup, outdated `FLASK_ENV`, wrong entrypoint `app.py`, nonexistent `PUT` route, and wrong `POST`/`DELETE` status codes), wrote [`docs/inaccuracy_log.md`](./docs/inaccuracy_log.md), verified every example in [`docs/API.md`](./docs/API.md), and tested a full fresh-clone script.

## What I learned

<!-- Edit in your own words before submitting -->

- AI-generated READMEs often invent plausible-sounding ports (`8000`), entrypoints (`app.py`), and HTTP status codes (`204`) that do not match the actual code.
- Testing every documented command from a brand-new clone quickly catches missing steps such as virtual environment creation and `pip install -r requirements.txt`.
- Deprecated Flask settings like `FLASK_ENV=development` and bash `export` syntax break on Windows PowerShell and Flask 3.x unless checked against real execution.
- Writing Google-style docstrings for every function forces you to verify parameter types, return values, and error cases.
- Running live `Invoke-RestMethod` requests against the running server confirms the exact JSON shape and status codes before publishing API docs.

## Done Checklist

- [x] `bookshelf_api` implements `GET /books`, `GET /books/<id>`, `POST /books`, `DELETE /books/<id>` with validation
- [x] Google-style docstrings added to every function
- [x] 11 `pytest` tests pass
- [x] [`docs/ai_draft_README.md`](./docs/ai_draft_README.md) contains 7 documented AI inaccuracies logged in [`docs/inaccuracy_log.md`](./docs/inaccuracy_log.md)
- [x] [`docs/API.md`](./docs/API.md) documents all endpoints with verified PowerShell examples
- [x] [`scripts/verify_fresh_setup.ps1`](./scripts/verify_fresh_setup.ps1) ran end to end and output saved to [`docs/output.txt`](./docs/output.txt)
