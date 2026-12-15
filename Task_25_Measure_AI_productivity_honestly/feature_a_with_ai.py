"""Validate a list of email addresses (AI-assisted sample)."""

import re

EMAIL_RE = re.compile(r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$")


def validate_emails(emails: list[str]) -> tuple[list[str], list[str]]:
    """Split emails into (valid, invalid) lists."""
    valid: list[str] = []
    invalid: list[str] = []
    for raw in emails:
        cleaned = raw.strip()
        if EMAIL_RE.match(cleaned):
            valid.append(cleaned)
        else:
            invalid.append(raw)
    return valid, invalid
