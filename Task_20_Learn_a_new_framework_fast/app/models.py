"""Pydantic models for the Reading List API."""

from __future__ import annotations

from pydantic import BaseModel, Field, field_validator


class BookCreate(BaseModel):
    """Request payload for creating a book."""

    title: str = Field(..., min_length=1, max_length=120)
    author: str = Field(..., min_length=1, max_length=80)
    year: int = Field(..., ge=1450, le=2026)
    status: str = Field(default="to-read", pattern="^(to-read|reading|finished)$")

    @field_validator("title", "author")
    @classmethod
    def strip_non_empty(cls, value: str) -> str:
        """Trim surrounding whitespace and reject blank strings."""
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("must not be blank")
        return cleaned


class BookUpdate(BaseModel):
    """Request payload for updating a book."""

    title: str | None = Field(default=None, min_length=1, max_length=120)
    author: str | None = Field(default=None, min_length=1, max_length=80)
    year: int | None = Field(default=None, ge=1450, le=2026)
    status: str | None = Field(default=None, pattern="^(to-read|reading|finished)$")


class BookRead(BaseModel):
    """Response model for a stored book."""

    id: int
    title: str
    author: str
    year: int
    status: str
