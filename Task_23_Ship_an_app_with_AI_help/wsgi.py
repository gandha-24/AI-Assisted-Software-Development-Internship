"""WSGI entry point for gunicorn."""

from study_planner import create_app

app = create_app()
