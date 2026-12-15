"""Flask application factory for Study Planner."""

from __future__ import annotations

from typing import Any

from flask import Flask, jsonify

from study_planner.auth import auth_bp
from study_planner.config import load_config
from study_planner.db import close_db, init_db
from study_planner.security import get_csrf_token
from study_planner.tasks import tasks_bp


def create_app(test_config: dict[str, Any] | None = None) -> Flask:
    """Create and configure the Study Planner Flask application."""
    app = Flask(__name__)
    testing = bool(test_config and test_config.get("TESTING"))
    cfg = load_config(testing=testing)

    app.config.update(
        SECRET_KEY=cfg.secret_key,
        DATABASE_PATH=cfg.database_path,
        SESSION_COOKIE_HTTPONLY=True,
        SESSION_COOKIE_SAMESITE="Lax",
        SESSION_COOKIE_SECURE=cfg.session_cookie_secure,
    )
    if test_config:
        app.config.update(test_config)

    init_db(app.config["DATABASE_PATH"])
    app.teardown_appcontext(close_db)

    @app.context_processor
    def inject_csrf() -> dict[str, Any]:
        return {"csrf_token": get_csrf_token}

    @app.after_request
    def add_security_headers(response):
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-Frame-Options"] = "DENY"
        response.headers["Content-Security-Policy"] = "default-src 'self'"
        return response

    @app.get("/health")
    def health():
        return jsonify({"status": "ok"}), 200

    app.register_blueprint(auth_bp)
    app.register_blueprint(tasks_bp)
    return app
