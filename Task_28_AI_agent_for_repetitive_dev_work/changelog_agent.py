"""Offline changelog generator with --since, --output, --dry-run, and review banner."""

from __future__ import annotations

import argparse
import os
import sys
from collections import defaultdict
from pathlib import Path

REVIEW_BANNER = (
    "> **REVIEW REQUIRED:** This changelog was auto-generated from commit prefixes.\n"
    "> - [ ] Verify every bullet matches user-facing PR intent\n"
    "> - [ ] Remove internal/WIP commits and deduplicate repeated entries\n"
    "> - [ ] Confirm version header and release date before publishing\n"
)


def parse_commit_lines(lines: list[str], since: str | None = None) -> dict[str, list[str]]:
    """Group commit lines into feat, fix, docs, and other buckets."""
    groups: dict[str, list[str]] = defaultdict(list)
    for raw in lines:
        line = raw.strip()
        if not line:
            continue
        if " " not in line:
            groups["other"].append(f"- {line}")
            continue
        sha, msg = line.split(" ", 1)
        if since and sha.startswith(since):
            break
        msg = msg.strip()
        prefix = msg.split(":", 1)[0].strip().lower() if ":" in msg else "other"
        bucket = prefix if prefix in {"feat", "fix", "docs"} else "other"
        groups[bucket].append(f"- {sha} {msg}")
    return groups


def build_changelog(lines: list[str], since: str | None = None) -> str:
    """Render a draft CHANGELOG markdown document with a human review banner."""
    groups = parse_commit_lines(lines, since=since)
    sections = ["# Changelog (Draft)", "", REVIEW_BANNER.rstrip()]
    for key, title in [("feat", "Features"), ("fix", "Fixes"), ("docs", "Docs"), ("other", "Other")]:
        if groups[key]:
            sections.append(f"## {title}\n" + "\n".join(groups[key]))
    if len(sections) == 3:
        sections.append("_No commits found._")
    return "\n\n".join(sections) + "\n"


def format_ai_dry_run_payload(draft: str) -> str:
    """Return what would be sent to an optional AI summarizer (without calling any API)."""
    api_key_set = bool(os.getenv("OPENAI_API_KEY"))
    return (
        f"[DRY-RUN] AI summarizer disabled by default (OPENAI_API_KEY set={api_key_set}).\n"
        f"[DRY-RUN] Would send {len(draft)} chars:\n{draft}"
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Generate draft CHANGELOG from git log lines")
    parser.add_argument("log_file", nargs="?", default="sample_git_log.txt")
    parser.add_argument("--since", default=None, help="Stop before commits starting with this SHA")
    parser.add_argument("--output", default="CHANGELOG_DRAFT.md", help="Output markdown path")
    parser.add_argument("--dry-run", action="store_true", help="Print optional AI payload without writing")
    args = parser.parse_args(argv)

    lines = Path(args.log_file).read_text(encoding="utf-8").splitlines()
    draft = build_changelog(lines, since=args.since)
    if args.dry_run:
        print(format_ai_dry_run_payload(draft))
        return 0

    Path(args.output).write_text(draft, encoding="utf-8")
    print(f"Wrote {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
