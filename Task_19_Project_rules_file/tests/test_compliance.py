"""Tests for check_compliance.py."""

from pathlib import Path

from check_compliance import check_file, check_folder


def test_compliant_file_scores_full(tmp_path: Path) -> None:
    mod = tmp_path / "good.py"
    mod.write_text(
        '"""Good module."""\n\n'
        "from pathlib import Path\n\n"
        "def greet(name: str) -> str:\n"
        '    """Return greeting."""\n'
        '    return f"Hi {name}"\n',
        encoding="utf-8",
    )
    (tmp_path / "test_good.py").write_text("def test_ok() -> None:\n    assert True\n", encoding="utf-8")
    reports = check_folder(tmp_path)
    assert len(reports) == 1
    assert reports[0].score == reports[0].total
    assert reports[0].issues == []


def test_non_compliant_file_flags_violations(tmp_path: Path) -> None:
    bad = tmp_path / "bad.py"
    bad.write_text(
        "import os\n"
        'API_KEY = "supersecret123"\n'
        "def f(x):\n"
        "    try:\n"
        "        print(os.path.join('a', x))\n"
        "        eval('1+1')\n"
        "    except:\n"
        "        pass\n",
        encoding="utf-8",
    )
    report = check_file(bad, all_test_names=set())
    assert report.checks["type_hints"] is False
    assert report.checks["docstrings"] is False
    assert report.checks["no_print"] is False
    assert report.checks["no_bare_except"] is False
    assert report.checks["no_eval_exec"] is False
    assert report.checks["no_secrets"] is False
    assert report.checks["pathlib_not_os_path"] is False
    assert report.checks["test_file_exists"] is False
    assert report.score == 0
