"""Offline changelog generator from `git log --oneline` text."""

import os
import sys
from collections import defaultdict
from pathlib import Path


def build_changelog(lines: list[str]) -> str:
    """Group commit lines by feat/fix/docs/other prefixes."""
    groups: dict[str, list[str]] = defaultdict(list)
    for raw in lines:
        line = raw.strip()
        if not line:
            continue
        msg = line.split(" ", 1)[1] if " " in line else line
        prefix = msg.split(":", 1)[0].lower() if ":" in msg else "other"
        bucket = prefix if prefix in {"feat", "fix", "docs"} else "other"
        groups[bucket].append(f"- {line}")

    # Optional AI summarization placeholder (offline by default):
    # api_key = os.getenv("OPENAI_API_KEY")
    # if api_key: ... call LLM to rewrite grouped bullets for release notes ...
    _ = os.getenv("OPENAI_API_KEY")

    sections = []
    for key, title in [("feat", "Features"), ("fix", "Fixes"), ("docs", "Docs"), ("other", "Other")]:
        if groups[key]:
            sections.append(f"## {title}\n" + "\n".join(groups[key]))
    return "\n\n".join(sections)


if __name__ == "__main__":
    src = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("sample_git_log.txt")
    print(build_changelog(src.read_text(encoding="utf-8").splitlines()))
