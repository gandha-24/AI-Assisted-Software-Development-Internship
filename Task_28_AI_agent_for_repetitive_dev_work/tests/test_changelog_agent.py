"""Pytest suite for changelog_agent.py."""

from pathlib import Path

from changelog_agent import build_changelog, main


def test_grouping_feat_fix_docs_other() -> None:
    lines = [
        "aaa1111 feat: add search",
        "bbb2222 fix: null guard",
        "ccc3333 docs: update readme",
        "ddd4444 chore: bump tool",
    ]
    out = build_changelog(lines)
    assert "## Features\n- aaa1111 feat: add search" in out
    assert "## Fixes\n- bbb2222 fix: null guard" in out
    assert "## Docs\n- ccc3333 docs: update readme" in out
    assert "## Other\n- ddd4444 chore: bump tool" in out
    assert "REVIEW REQUIRED" in out


def test_unknown_prefix_and_malformed_line() -> None:
    lines = ["malformed_no_space", "eee5555 weird: something"]
    out = build_changelog(lines)
    assert "- malformed_no_space" in out
    assert "- eee5555 weird: something" in out


def test_empty_input() -> None:
    out = build_changelog(["", "   "])
    assert "_No commits found._" in out


def test_since_and_output_and_dry_run(tmp_path: Path, capsys) -> None:
    log_f = tmp_path / "log.txt"
    out_f = tmp_path / "DRAFT.md"
    log_f.write_text("111 feat: new\n222 fix: old\n", encoding="utf-8")

    assert main([str(log_f), "--since", "222", "--output", str(out_f)]) == 0
    written = out_f.read_text(encoding="utf-8")
    assert "feat: new" in written
    assert "fix: old" not in written

    assert main([str(log_f), "--dry-run"]) == 0
    assert "[DRY-RUN]" in capsys.readouterr().out
