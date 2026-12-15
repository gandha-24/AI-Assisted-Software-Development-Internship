"""Ensure no hardcoded API keys, tokens, or secrets exist in source files."""

from __future__ import annotations

import re
from pathlib import Path

SECRET_RE = re.compile(r"(?i)\b(api_key|secret_key|password|token)\s*=\s*['\"][^'\"]{6,}['\"]")


def test_no_hardcoded_secrets_in_python_sources() -> None:
    root = Path(__file__).resolve().parent.parent
    files = list((root / "weather").rglob("*.py")) + [root / "weather_cli.py"]
    for path in files:
        content = path.read_text(encoding="utf-8")
        assert not SECRET_RE.search(content), f"Possible hardcoded secret in {path}"
