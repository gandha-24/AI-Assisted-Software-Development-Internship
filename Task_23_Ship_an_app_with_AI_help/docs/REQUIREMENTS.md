# Study Planner — Requirements

## Functional Requirements
- **FR-01:** Users can register a new account (username 3–30 alphanumeric/underscore chars, password 10–128 chars).
- **FR-02:** Users can log in and log out via session cookies.
- **FR-03:** Authenticated users can create study tasks (title, due date `YYYY-MM-DD`, priority `low|medium|high`).
- **FR-04:** Authenticated users can view only their own tasks, toggle completion, and delete their own tasks.
- **FR-05:** Accessing or modifying another user's task returns `403` or `404` (never leaks data).
- **FR-06:** `GET /health` returns `200 {"status": "ok"}` for deployment health checks.

## Non-Functional & Security Requirements
- **NFR-01:** Passwords hashed with `werkzeug.security` (`scrypt`/`pbkdf2`).
- **NFR-02:** Parameterized SQLite queries everywhere.
- **NFR-03:** CSRF token required on all state-changing `POST` forms.
- **NFR-04:** In-memory login rate limiter (max 5 failed attempts per username/IP window).
- **NFR-05:** `SECRET_KEY` loaded from environment in production (startup fails if missing when not in testing mode).
- **NFR-06:** Security headers (`X-Content-Type-Options: nosniff`, `X-Frame-Options: DENY`, `Content-Security-Policy`).
- **NFR-07:** Responsive HTML/CSS UI and `>= 80%` pytest coverage.
