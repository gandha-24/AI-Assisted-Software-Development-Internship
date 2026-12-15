"""Compare Python and JavaScript outputs across shared/test_cases.json."""

import json
from pathlib import Path
import subprocess
import sys

BASE_DIR = Path(__file__).resolve().parent
PY_APP = BASE_DIR / "python" / "app.py"
JS_APP = BASE_DIR / "javascript" / "app.js"
CASES_FILE = BASE_DIR / "shared" / "test_cases.json"


def run_compare(cases_path: Path = CASES_FILE) -> tuple[int, str]:
    """Execute both Python and Node implementations and format a comparison table."""
    py_proc = subprocess.run(
        [sys.executable, str(PY_APP), str(cases_path)],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
    )
    js_proc = subprocess.run(
        ["node", str(JS_APP), str(cases_path)],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
    )

    py_rows = {row["id"]: row for row in json.loads(py_proc.stdout)}
    js_rows = {row["id"]: row for row in json.loads(js_proc.stdout)}
    cases = json.loads(cases_path.read_text(encoding="utf-8"))

    lines = [
        "| Case | Function | Python Output | JS Output | Match |",
        "| :--- | :--- | :--- | :--- | :---: |",
    ]
    mismatches = 0
    for case in cases:
        cid = case["id"]
        fn_name = case["fn"]
        p = py_rows[cid]
        j = js_rows[cid]

        if p["ok"] != j["ok"]:
            matched = False
        elif p["ok"]:
            matched = p["result"] == j["result"]
        else:
            # For invalid inputs, both must reject (ok=False).
            matched = True

        if not matched:
            mismatches += 1

        p_str = json.dumps(p["result"] if p["ok"] else f"ERR: {p['error']}", ensure_ascii=False)
        try:
            j_str = json.dumps(j["result"] if j["ok"] else f"ERR: {j['error']}", ensure_ascii=False)
            j_str.encode("utf-8")
        except UnicodeEncodeError:
            j_str = json.dumps(j["result"] if j["ok"] else f"ERR: {j['error']}", ensure_ascii=True)
        lines.append(f"| {cid} | {fn_name} | `{p_str}` | `{j_str}` | {'YES' if matched else 'NO'} |")

    lines.append("")
    lines.append(f"Total cases: {len(cases)} | Matches: {len(cases) - mismatches} | Mismatches: {mismatches}")
    return mismatches, "\n".join(lines)


if __name__ == "__main__":
    diff_count, table = run_compare()
    print(table)
    raise SystemExit(1 if diff_count > 0 else 0)
