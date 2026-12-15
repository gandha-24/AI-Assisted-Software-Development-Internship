"""Golden-master characterization tests for legacy/inventory_report.py (12 cases)."""

from __future__ import annotations

from pathlib import Path

from legacy.inventory_report import find_low_stock, main, run_legacy

DATA_DIR = Path(__file__).resolve().parent.parent.parent / "data"


def test_gm_01_sample_inventory_default() -> None:
    out = run_legacy(str(DATA_DIR / "sample_inventory.csv"))
    assert "Items: 4 | Skipped: 0" in out
    assert "B202" not in out
    assert "Grand Total: $138.60" in out


def test_gm_02_sample_inventory_include_zero() -> None:
    out = run_legacy(str(DATA_DIR / "sample_inventory.csv"), include_zero=True)
    assert "Items: 5 | Skipped: 0" in out
    assert "B202 | Mouse Pad" in out


def test_gm_03_sample_inventory_category_filter_case_insensitive() -> None:
    out = run_legacy(str(DATA_DIR / "sample_inventory.csv"), cat_filter="stationery")
    assert "Items: 2 | Skipped: 0" in out
    assert "Grand Total: $52.00" in out


def test_gm_04_sample_inventory_with_tax() -> None:
    out = run_legacy(str(DATA_DIR / "sample_inventory.csv"), apply_tax=True)
    assert "Grand Total: $149.69" in out


def test_gm_05_missing_file_returns_no_data_found() -> None:
    # KNOWN QUIRK: returns a string message instead of raising FileNotFoundError
    out = run_legacy(str(DATA_DIR / "does_not_exist.csv"))
    assert out.startswith("NO DATA FOUND:")


def test_gm_06_edge_cases_skips_broken_price_and_comments() -> None:
    out = run_legacy(str(DATA_DIR / "edge_cases.csv"))
    assert "Items: 4 | Skipped: 1" in out


def test_gm_07_edge_cases_blank_sku_becomes_unknown() -> None:
    # KNOWN QUIRK: blank SKU is coerced to 'UNKNOWN' rather than skipped
    out = run_legacy(str(DATA_DIR / "edge_cases.csv"))
    assert "UNKNOWN | Missing SKU" in out


def test_gm_08_edge_cases_negative_qty_clamped_when_zero_included() -> None:
    # KNOWN QUIRK: negative qty (-2) is clamped to 0 instead of rejected
    out = run_legacy(str(DATA_DIR / "edge_cases.csv"), include_zero=True)
    assert "X002 | Negative Qty (Misc) | qty=0" in out


def test_gm_09_edge_cases_duplicate_sku_overwrites_previous() -> None:
    # KNOWN QUIRK: duplicate X005 overwrites qty=1 with qty=2
    out = run_legacy(str(DATA_DIR / "edge_cases.csv"))
    assert "X005 | Duplicate SKU (Misc) | qty=2" in out


def test_gm_10_empty_discount_defaults_to_zero() -> None:
    out = run_legacy(str(DATA_DIR / "edge_cases.csv"))
    assert "X004 | Empty Discount (Misc) | qty=2 | unit=$10.00 | disc=0.0% | net=$20.00" in out


def test_gm_11_low_stock_threshold() -> None:
    items = [{"sku": "A", "qty": 5}, {"sku": "B", "qty": 6}]
    assert find_low_stock(items) == ["A"]


def test_gm_12_cli_missing_args_returns_1(capsys) -> None:
    code = main(["inventory_report.py"])
    assert code == 1
    assert "Usage:" in capsys.readouterr().out
