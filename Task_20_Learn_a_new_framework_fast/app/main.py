"""Minimal FastAPI application with /health endpoint."""

from fastapi import FastAPI

app = FastAPI(title="Reading List API", version="0.1.0")


@app.get("/health")
def health() -> dict[str, str]:
    """Return service health status."""
    return {"status": "ok"}
