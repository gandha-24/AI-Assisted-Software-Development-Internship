"""Invoice and text utilities CLI in Python (reference implementation)."""

from datetime import date, datetime, timedelta
import json
import math
from pathlib import Path
import sys
from typing import Any


def int_div_mod(a: Any, b: Any) -> dict[str, int]:
    """Return floor integer quotient and remainder (Python // and %)."""
    if isinstance(a, bool) or isinstance(b, bool) or not isinstance(a, int) or not isinstance(b, int):
        raise ValueError("a and b must be integers.")
    if b == 0:
        raise ValueError("Divisor b cannot be zero.")
    return {"quotient": a // b, "remainder": a % b}


def round_half(value: Any) -> int:
    """Round a number using Python's round-half-to-even (banker's rounding)."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError("value must be a number.")
    if math.isnan(value) or math.isinf(value):
        raise ValueError("value must be finite.")
    return int(round(value))


def float_sum_format(a: Any, b: Any) -> dict[str, Any]:
    """Sum two floats and format to 2 decimal places."""
    if isinstance(a, bool) or isinstance(b, bool) or not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise ValueError("a and b must be numbers.")
    total = float(a) + float(b)
    if math.isnan(total) or math.isinf(total):
        raise ValueError("Inputs must be finite numbers.")
    return {"formatted": f"{total:.2f}", "rounded2": round(total, 2)}


def split_and_trim(text: Any, sep: Any = None) -> list[str]:
    """Split text by whitespace (if sep is None) or sep and trim non-empty tokens."""
    if not isinstance(text, str):
        raise ValueError("text must be a string.")
    if sep is None:
        return text.split()
    if not isinstance(sep, str) or sep == "":
        raise ValueError("sep must be a non-empty string or null.")
    return [part.strip() for part in text.split(sep) if part.strip()]


def unicode_length_and_reverse(text: Any) -> dict[str, Any]:
    """Return Unicode code-point length and reversed string."""
    if not isinstance(text, str):
        raise ValueError("text must be a string.")
    return {"length": len(text), "reversed": text[::-1]}


def sort_mixed_case_strings(items: Any) -> list[str]:
    """Sort strings in standard code-point order."""
    if not isinstance(items, list) or not all(isinstance(x, str) for x in items):
        raise ValueError("items must be a list of strings.")
    return sorted(items)


def sort_numbers(items: Any) -> list[float | int]:
    """Sort numeric values in ascending numeric order."""
    if (
        not isinstance(items, list)
        or any(isinstance(x, bool) or not isinstance(x, (int, float)) for x in items)
    ):
        raise ValueError("items must be a list of numbers.")
    return sorted(items)


def date_add_and_weekday(date_str: Any, days: Any) -> dict[str, str]:
    """Parse YYYY-MM-DD, add integer days, and return new date and weekday name."""
    if not isinstance(date_str, str) or len(date_str) != 10:
        raise ValueError("date_str must be YYYY-MM-DD.")
    if isinstance(days, bool) or not isinstance(days, int):
        raise ValueError("days must be an integer.")
    try:
        parsed = datetime.strptime(date_str, "%Y-%m-%d").date()
    except ValueError as exc:
        raise ValueError("Invalid calendar date.") from exc
    target: date = parsed + timedelta(days=days)
    return {"date": target.isoformat(), "weekday": target.strftime("%A")}


def object_key_order_and_lookup(pairs: Any, lookup_key: Any) -> dict[str, Any]:
    """Build dict from [key, value] pairs preserving insertion order and look up key."""
    if (
        not isinstance(pairs, list)
        or any(not isinstance(p, list) or len(p) != 2 or not isinstance(p[0], str) for p in pairs)
    ):
        raise ValueError("pairs must be a list of [string_key, value] pairs.")
    if not isinstance(lookup_key, str):
        raise ValueError("lookup_key must be a string.")
    mapping: dict[str, Any] = {}
    for k, v in pairs:
        mapping[k] = v
    return {"keys": list(mapping.keys()), "found": mapping.get(lookup_key)}


def check_truthiness(value: Any) -> bool:
    """Return Python truthiness of the given JSON value."""
    return bool(value)


def big_factorial(n: Any) -> str:
    """Compute exact factorial for integer n >= 0 and return as string."""
    if isinstance(n, bool) or not isinstance(n, int):
        raise ValueError("n must be an integer.")
    if n < 0 or n > 100:
        raise ValueError("n must be between 0 and 100.")
    return str(math.factorial(n))


DISPATCH = {
    "int_div_mod": lambda args: int_div_mod(args.get("a"), args.get("b")),
    "round_half": lambda args: round_half(args.get("value")),
    "float_sum_format": lambda args: float_sum_format(args.get("a"), args.get("b")),
    "split_and_trim": lambda args: split_and_trim(args.get("text"), args.get("sep")),
    "unicode_length_and_reverse": lambda args: unicode_length_and_reverse(args.get("text")),
    "sort_mixed_case_strings": lambda args: sort_mixed_case_strings(args.get("items")),
    "sort_numbers": lambda args: sort_numbers(args.get("items")),
    "date_add_and_weekday": lambda args: date_add_and_weekday(args.get("date_str"), args.get("days")),
    "object_key_order_and_lookup": lambda args: object_key_order_and_lookup(
        args.get("pairs"), args.get("lookup_key")
    ),
    "check_truthiness": lambda args: check_truthiness(args.get("value")),
    "big_factorial": lambda args: big_factorial(args.get("n")),
}


def run_cases(cases: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Run all shared test cases and return standardized result dictionaries."""
    outputs: list[dict[str, Any]] = []
    for case in cases:
        cid = case["id"]
        fn_name = case["fn"]
        args = case.get("args", {})
        try:
            if fn_name not in DISPATCH:
                raise ValueError(f"Unknown function '{fn_name}'.")
            result = DISPATCH[fn_name](args)
            outputs.append({"id": cid, "ok": True, "result": result})
        except ValueError as exc:
            outputs.append({"id": cid, "ok": False, "error": str(exc)})
    return outputs


def main(argv: list[str] | None = None) -> int:
    """Read a JSON test_cases file and print JSON outputs to stdout."""
    args = argv if argv is not None else sys.argv[1:]
    default_cases = Path(__file__).resolve().parent.parent / "shared" / "test_cases.json"
    cases_path = Path(args[0]) if args else default_cases
    cases = json.loads(cases_path.read_text(encoding="utf-8"))
    print(json.dumps(run_cases(cases), indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
