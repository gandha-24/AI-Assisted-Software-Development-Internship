"""5 pytest tests for tools/check_guidelines.py."""

from pathlib import Path

from tools.check_guidelines import check_files, check_text, main


def test_valid_pr_with_disclosure_passes() -> None:
    assert check_text("Summary\nAI-assisted: drafted tests; reviewed by hand.\n") == []


def test_missing_disclosure_fails() -> None:
    errs = check_text("Summary\nUpdated login form.\n", require_disclosure=True)
    assert len(errs) == 1
    assert "AI-disclosure" in errs[0]


def test_secret_key_pattern_fails() -> None:
    errs = check_text("AI-assisted: none\napi_key=mysecretvalue1234\n")
    assert any("secret" in e.lower() for e in errs)


def test_github_token_pattern_fails() -> None:
    errs = check_text("AI-assisted: none\nghp_1234567890abcdefghij1234\n")
    assert any("secret" in e.lower() for e in errs)


def test_check_files_and_cli_exit_zero(tmp_path: Path) -> None:
    commit_f = tmp_path / "commit.txt"
    pr_f = tmp_path / "pr.txt"
    commit_f.write_text("Task 26: Update guidelines\n", encoding="utf-8")
    pr_f.write_text("AI-assisted: human reviewed\n", encoding="utf-8")
    assert check_files(commit_f, pr_f) == []
    assert main([str(commit_f), str(pr_f)]) == 0
