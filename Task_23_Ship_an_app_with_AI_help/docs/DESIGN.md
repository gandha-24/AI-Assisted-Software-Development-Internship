# Study Planner — Architecture & Design

## Package Layout
- `study_planner/__init__.py` — `create_app(test_config=None)` Flask application factory, security headers, `/health`.
- `study_planner/config.py` — Environment-driven configuration (`SECRET_KEY`, `DATABASE_PATH`, cookie flags).
- `study_planner/db.py` — SQLite connection management and schema (`users`, `tasks`).
- `study_planner/security.py` — CSRF token generation/validation and login rate limiter.
- `study_planner/auth.py` — `/register`, `/login`, `/logout` blueprint.
- `study_planner/tasks.py` — `/`, `/tasks/create`, `/tasks/<id>/toggle`, `/tasks/<id>/delete` blueprint.
- `study_planner/templates/` & `study_planner/static/` — Responsive Jinja2 templates and CSS.

## Data Model
- `users(id INTEGER PRIMARY KEY, username TEXT UNIQUE NOT NULL, password_hash TEXT NOT NULL, created_at TEXT NOT NULL)`
- `tasks(id INTEGER PRIMARY KEY, user_id INTEGER NOT NULL, title TEXT NOT NULL, due_date TEXT NOT NULL, priority TEXT NOT NULL, completed INTEGER NOT NULL DEFAULT 0, FOREIGN KEY(user_id) REFERENCES users(id))`
