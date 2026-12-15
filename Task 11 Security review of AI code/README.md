Done means an intentionally insecure AI-draft Flask login backend has its SQL injection, plain-text password, and validation flaws demonstrated by tests, each flaw is fixed one commit at a time in `secure_version/app.py`, and all security tests prove the attacks now fail.

## What this does

This repository compares [`insecure_version/app.py`](./insecure_version/app.py) (an unreviewed AI-style prototype) against [`secure_version/app.py`](./secure_version/app.py), hardened step by step across parameterised SQL, salted `scrypt` password hashing, strict input validation, environment-based secrets, generic auth errors, brute-force lockout, secure session cookies, and a root HTML login form (`GET /`).

> **Folder Naming Note:** Followed the existing `Task 3`–`Task 7` folder convention; folder was renamed to `Task 11 Security review of AI code`.

## How to run it

From a fresh clone in Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest -v
```

To run the secure login web app locally on `http://127.0.0.1:5000/`:

```powershell
$env:SECRET_KEY = "replace-with-a-random-local-secret"
$env:SESSION_COOKIE_SECURE = "false"
python -m secure_version.app
```

See [`.env.example`](./.env.example) for required environment variables (`SECRET_KEY` must be set or the app raises `RuntimeError`).

## Screenshot

Real terminal output running both `tests/test_vulnerabilities.py` (showing exploits succeeding on the insecure app) and `tests/test_secure_app.py` (showing attacks failing on `secure_version/app.py`), plus a live `GET /` check, is saved in [`docs/output.txt`](./docs/output.txt).

## Security Review

Full vulnerability analysis, OWASP Top 10 (2021) mapping, reviewer checklist, and explanation of why AI code requires security review are in [`SECURITY_REVIEW.md`](./SECURITY_REVIEW.md).

## How I used AI

- AI generated the intentionally insecure draft (`insecure_version/app.py`), initial test scaffolding, and remediation code snippets.
- I manually executed the exploit payloads (`' OR '1'='1' --`, plain-text DB inspection, empty/500-char registrations, and user-enumeration checks) to confirm real failures, applied and tested one security fix per commit in `secure_version/app.py`, and verified `GET /` against a running Flask server.

## What I learned

<!-- Edit in your own words before submitting -->

- AI prototypes often skip security basics—using f-string SQL and plain-text passwords—even though normal happy-path tests still pass.
- Testing with actual exploit inputs (`' OR '1'='1' --`) quickly reveals whether SQL injection really works or is blocked.
- Returning `"User not found"` vs. `"Wrong password"` leaks valid usernames; returning a single generic message closes that gap cleanly.
- Input validation must check both minimum/maximum lengths and `Content-Type: application/json`, not just catch empty strings.
- Failing fast when `SECRET_KEY` is missing from environment variables is much safer than falling back to a hardcoded default string.
- Adding an in-memory brute-force counter prevents unlimited guessing while keeping tests fast and deterministic.

## Done Checklist

- [x] [`insecure_version/app.py`](./insecure_version/app.py) marked `INTENTIONALLY INSECURE - FOR LEARNING ONLY - DO NOT DEPLOY`
- [x] [`tests/test_vulnerabilities.py`](./tests/test_vulnerabilities.py) demonstrates SQL injection, plain-text passwords, missing validation, and user enumeration (4/4 passing against insecure app)
- [x] [`secure_version/app.py`](./secure_version/app.py) fixes 7 security issues in separate commits plus HTML login form at `/` (14/14 passing in `tests/test_secure_app.py`)
- [x] [`SECURITY_REVIEW.md`](./SECURITY_REVIEW.md) maps every finding to OWASP Top 10 (2021) with checklist
- [x] Output captured in [`docs/output.txt`](./docs/output.txt)
- [x] Fresh-clone setup and `pytest -v` verification passed
