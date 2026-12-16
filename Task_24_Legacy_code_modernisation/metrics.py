"""Compute real before/after code metrics for legacy vs modern inventory_report.py."""

from __future__ import annotations

import ast
from pathlib import Path


def measure_file(path: Path) -> dict[str, object]:
    source = path.read_text(encoding="utf-8")
    tree = ast.parse(source)
    funcs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)]
    lengths = [((n.end_lineno or n.lineno) - n.lineno + 1) for n in funcs]
    typed = 0
    for fn in funcs:
        params = [a for a in fn.args.args if a.arg not in ("self", "cls")]
        if all(a.annotation is not None for a in params) and fn.returns is not None:
            typed += 1
    return {
        "file": str(path),
        "lines": len(source.splitlines()),
        "functions": len(funcs),
        "longest_function": max(lengths, default=0),
        "type_hint_coverage": f"{typed}/{len(funcs)}",
    }


def main() -> None:
    for p in [Path("legacy/inventory_report.py"), Path("modern/inventory_report.py")]:
        m = measure_file(p)
        print(
            f"{m['file']}: lines={m['lines']}, functions={m['functions']}, "
            f"longest_fn={m['longest_function']}, typed={m['type_hint_coverage']}"
        )


if __name__ == "__main__":
    main()
