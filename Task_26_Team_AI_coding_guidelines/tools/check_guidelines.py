"""Scan commit message and PR description files for AI disclosure and secrets."""

from __future__ import annotations

import re
import sys
from pathlib import Path

SECRET_PATTERNS = [
    re.compile(r"(?i)(api[_-]?key|secret[_-]?key|password|token)\s*[:=]\s*['\"]?[A-Za-z0-9_\-]{8,}"),
    re.compile(r"sk-[A-Za-z0-9]{16,}"),
    re.compile(r"ghp_[A-Za-z0-9]{20,}"),
]

DISCLOSURE_RE = re.compile(r"(?im)^(ai-assisted:|co-authored-by:)")


def check_text(text: str, require_disclosure: bool = True) -> list[str]:
    """Return a list of compliance errors found in commit/PR text."""
    errors: list[str] = []
    if require_disclosure and not DISCLOSURE_RE.search(text):
        errors.append("Missing required AI-disclosure line (AI-assisted: or Co-authored-by:)")
    for pat in SECRET_PATTERNS:
        if pat.search(text):
            errors.append(f"Potential secret detected matching pattern: {pat.pattern}")
    return errors


def check_files(commit_file: Path, pr_file: Path) -> list[str]:
    """Validate both commit message file and PR description file."""
    errors: list[str] = []
    errors.extend(f"commit: {e}" for e in check_text(commit_file.read_text(encoding="utf-8"), require_disclosure=False))
    errors.extend(f"pr: {e}" for e in check_text(pr_file.read_text(encoding="utf-8"), require_disclosure=True))
    return errors


def main(argv: list[str] | None = None) -> int:
    args = argv if argv is not None else sys.argv[1:]
    if len(args) != 2:
        print("Usage: check_guidelines.py <commit_msg_file> <pr_description_file>")
        return 2
    errs = check_files(Path(args[0]), Path(args[1]))
    if errs:
        for err in errs:
            print(f"FAIL: {err}")
        return 1
    print("PASS: Guidelines check passed (AI disclosure present, no secrets found)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
