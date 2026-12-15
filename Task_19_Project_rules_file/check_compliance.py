"""Mechanical compliance checker for AGENTS.md Python rules."""

from __future__ import annotations

import ast
import re
import sys
from dataclasses import dataclass
from pathlib import Path

SECRET_PATTERN = re.compile(r"(?i)\b(api_key|secret_key|password|token)\s*=\s*['\"][^'\"]{4,}['\"]")


@dataclass
class FileReport:
    """Compliance check result for a single Python file."""

    path: str
    checks: dict[str, bool]
    issues: list[str]

    @property
    def score(self) -> int:
        """Return number of passed checks."""
        return sum(1 for passed in self.checks.values() if passed)

    @property
    def total(self) -> int:
        """Return total number of checks."""
        return len(self.checks)


def _is_test_file(path: Path) -> bool:
    return path.name.startswith("test_") or path.name == "__init__.py"


def check_file(path: Path, all_test_names: set[str] | None = None) -> FileReport:
    """Check a single Python file against AGENTS.md rules.

    Args:
        path: Path to the Python file.
        all_test_names: Set of test filenames in the scanned folder.

    Returns:
        FileReport with boolean check results and issue descriptions.
    """
    source = path.read_text(encoding="utf-8")
    tree = ast.parse(source, filename=str(path))
    issues: list[str] = []

    funcs = [
        node
        for node in ast.walk(tree)
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
    ]

    missing_types = []
    for fn in funcs:
        params = [a for a in fn.args.args if a.arg not in ("self", "cls")]
        if any(a.annotation is None for a in params) or fn.returns is None:
            missing_types.append(fn.name)
    type_hints_ok = len(missing_types) == 0
    if not type_hints_ok:
        issues.append(f"Missing type hints in: {', '.join(missing_types)}")

    missing_docs = []
    if ast.get_docstring(tree) is None:
        missing_docs.append("<module>")
    for fn in funcs:
        if ast.get_docstring(fn) is None:
            missing_docs.append(fn.name)
    docstrings_ok = len(missing_docs) == 0
    if not docstrings_ok:
        issues.append(f"Missing docstrings in: {', '.join(missing_docs)}")

    has_print = any(
        isinstance(node, ast.Call)
        and isinstance(node.func, ast.Name)
        and node.func.id == "print"
        for node in ast.walk(tree)
    )
    no_print_ok = not has_print
    if not no_print_ok:
        issues.append("Uses print() instead of logging")

    has_bare_except = any(
        isinstance(node, ast.ExceptHandler) and node.type is None
        for node in ast.walk(tree)
    )
    no_bare_except_ok = not has_bare_except
    if not no_bare_except_ok:
        issues.append("Uses bare except:")

    has_eval_exec = any(
        isinstance(node, ast.Call)
        and isinstance(node.func, ast.Name)
        and node.func.id in ("eval", "exec")
        for node in ast.walk(tree)
    )
    no_eval_exec_ok = not has_eval_exec
    if not no_eval_exec_ok:
        issues.append("Uses eval() or exec()")

    has_secret = bool(SECRET_PATTERN.search(source))
    no_secrets_ok = not has_secret
    if not no_secrets_ok:
        issues.append("Possible hardcoded secret literal")

    uses_os_path = "os.path" in source
    pathlib_ok = not uses_os_path
    if not pathlib_ok:
        issues.append("Uses os.path instead of pathlib.Path")

    if all_test_names is None:
        test_ok = True
    else:
        expected = f"test_{path.stem}.py"
        test_ok = expected in all_test_names
        if not test_ok:
            issues.append(f"Missing matching test file {expected}")

    checks = {
        "type_hints": type_hints_ok,
        "docstrings": docstrings_ok,
        "no_print": no_print_ok,
        "no_bare_except": no_bare_except_ok,
        "no_eval_exec": no_eval_exec_ok,
        "no_secrets": no_secrets_ok,
        "pathlib_not_os_path": pathlib_ok,
        "test_file_exists": test_ok,
    }
    return FileReport(path=str(path), checks=checks, issues=issues)


def check_folder(folder: Path) -> list[FileReport]:
    """Check all non-test Python modules in a folder.

    Args:
        folder: Root folder to scan recursively.

    Returns:
        List of FileReport objects sorted by path.
    """
    py_files = sorted(p for p in folder.rglob("*.py") if ".venv" not in p.parts)
    test_names = {p.name for p in py_files if p.name.startswith("test_")}
    reports = []
    for path in py_files:
        if _is_test_file(path):
            continue
        reports.append(check_file(path, all_test_names=test_names))
    return reports


def format_reports(reports: list[FileReport]) -> str:
    """Format compliance reports as a Markdown table.

    Args:
        reports: List of FileReport items.

    Returns:
        Markdown table string.
    """
    lines = [
        "| File | Score | Type Hints | Docstrings | No print() | No bare except | No eval/exec | No secrets | pathlib | Test exists |",
        "| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |",
    ]
    mark = lambda ok: "PASS" if ok else "FAIL"
    for r in reports:
        c = r.checks
        lines.append(
            f"| `{r.path}` | {r.score}/{r.total} | {mark(c['type_hints'])} | {mark(c['docstrings'])} "
            f"| {mark(c['no_print'])} | {mark(c['no_bare_except'])} | {mark(c['no_eval_exec'])} "
            f"| {mark(c['no_secrets'])} | {mark(c['pathlib_not_os_path'])} | {mark(c['test_file_exists'])} |"
        )
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    """CLI entry point for compliance checker.

    Args:
        argv: Optional list of target paths.

    Returns:
        0 if all checks pass, 1 if any check fails.
    """
    targets = argv if argv is not None else sys.argv[1:]
    if not targets:
        targets = ["sample_project"]
    all_reports: list[FileReport] = []
    for t in targets:
        p = Path(t)
        if p.is_file():
            all_reports.append(check_file(p))
        else:
            all_reports.extend(check_folder(p))
    print(format_reports(all_reports))
    return 0 if all(r.score == r.total for r in all_reports) else 1


if __name__ == "__main__":
    raise SystemExit(main())
