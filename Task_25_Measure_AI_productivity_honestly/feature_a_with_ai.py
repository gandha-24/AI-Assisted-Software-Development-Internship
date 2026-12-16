"""AI-written contact record validator implementing SPEC.md."""

from __future__ import annotations

import re

NAME_RE = re.compile(r"^[A-Za-z][A-Za-z\s'-]{1,59}$")
EMAIL_RE = re.compile(r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$")
PHONE_RE = re.compile(r"^\+?\d{10,15}$")


def _normalize_phone(raw_phone: str) -> str:
    return re.sub(r"[\s\-()]", "", raw_phone.strip())


def validate_contacts(
    records: list[dict[str, str]],
) -> tuple[list[dict[str, str]], list[dict[str, object]]]:
    """Validate and normalize contact records according to SPEC.md."""
    valid: list[dict[str, str]] = []
    invalid: list[dict[str, object]] = []
    seen_emails: set[str] = set()

    for idx, rec in enumerate(records):
        if not isinstance(rec, dict) or not {"name", "email", "phone"}.issubset(rec):
            invalid.append({"index": idx, "reason": "Missing required contact keys"})
            continue

        name = str(rec["name"]).strip()
        email = str(rec["email"]).strip().lower()
        phone = _normalize_phone(str(rec["phone"]))

        if not (2 <= len(name) <= 60) or not NAME_RE.match(name):
            invalid.append({"index": idx, "reason": "Invalid name"})
        elif not EMAIL_RE.match(email):
            invalid.append({"index": idx, "reason": "Invalid email"})
        elif email in seen_emails:
            invalid.append({"index": idx, "reason": "Duplicate email"})
        elif not PHONE_RE.match(phone):
            invalid.append({"index": idx, "reason": "Invalid phone"})
        else:
            seen_emails.add(email)
            valid.append({"name": name, "email": email, "phone": phone})

    return valid, invalid
