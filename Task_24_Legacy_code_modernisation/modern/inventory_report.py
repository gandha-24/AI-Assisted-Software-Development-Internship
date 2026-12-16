"""Modernized inventory report (Step 2: dataclasses, type hints, f-strings, logging, no globals)."""

from __future__ import annotations

import argparse
import csv
import logging
import sys
from dataclasses import dataclass
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from pathlib import Path

logger = logging.getLogger(__name__)

REPORT_TITLE = "INVENTORY VALUATION REPORT"
TAX_RATE = Decimal("0.08")
HUNDRED = Decimal("100")
CENT = Decimal("0.01")
LOW_STOCK_LIMIT = 5


def _fmt_money(amount: Decimal) -> str:
    """Format a Decimal monetary amount to 2 decimal places (ROUND_HALF_UP)."""
    return f"{amount.quantize(CENT, rounding=ROUND_HALF_UP):.2f}"


@dataclass(frozen=True)
class InventoryItem:
    """Single parsed inventory record."""

    sku: str
    name: str
    category: str
    qty: int
    unit_price: Decimal
    discount_pct: Decimal
    net_value: Decimal


@dataclass
class CategorySummary:
    """Aggregated totals for a single category."""

    count: int = 0
    units: int = 0
    value: Decimal = Decimal("0.00")


def load_raw_lines(filepath: str | Path) -> list[str]:
    """Read lines from a CSV file, or return an empty list if missing."""
    path = Path(filepath)
    if not path.exists():
        logger.warning("Input file not found: %s", path)
        return []
    with path.open("r", encoding="utf-8") as handle:
        return handle.readlines()


def parse_and_build(
    lines: list[str],
    cat_filter: str = "",
    include_zero: bool = False,
    apply_tax: bool = False,
) -> tuple[list[InventoryItem], int]:
    """Parse inventory lines and return (items, skipped_count)."""
    items: list[InventoryItem] = []
    skipped = 0
    seen: dict[str, int] = {}

    for idx_line, raw_line in enumerate(lines, start=1):
        raw = raw_line.strip()
        if not raw or raw.startswith("#"):
            continue
        if idx_line == 1 and raw.lower().startswith("sku,"):
            continue
        parts = next(csv.reader([raw]))
        if len(parts) < 6:
            skipped += 1
            logger.debug("Line %d skipped: fewer than 6 columns", idx_line)
            continue
        try:
            sku = parts[0].strip() or "UNKNOWN"
            name = parts[1].strip()
            category = parts[2].strip()
            qty = max(0, int(parts[3].strip()))
            price = Decimal(parts[4].strip())
            disc_raw = parts[5].strip()
            discount_pct = Decimal("0") if disc_raw == "" else Decimal(disc_raw)
        except (ValueError, IndexError, InvalidOperation) as exc:
            skipped += 1
            logger.debug("Line %d skipped (%s)", idx_line, exc)
            continue

        if not include_zero and qty == 0:
            continue
        if cat_filter and category.lower() != cat_filter.lower():
            continue

        net = Decimal(qty) * price * (Decimal("1") - discount_pct / HUNDRED)
        if apply_tax:
            net *= Decimal("1") + TAX_RATE

        record = InventoryItem(
            sku=sku,
            name=name,
            category=category,
            qty=qty,
            unit_price=price,
            discount_pct=discount_pct,
            net_value=net,
        )
        if sku in seen:
            items[seen[sku]] = record
        else:
            seen[sku] = len(items)
            items.append(record)

    return items, skipped


def summarize_categories(items: list[InventoryItem]) -> dict[str, CategorySummary]:
    """Group inventory items by category."""
    cats: dict[str, CategorySummary] = {}
    for item in items:
        summary = cats.setdefault(item.category, CategorySummary())
        summary.count += 1
        summary.units += item.qty
        summary.value += item.net_value
    return cats


def find_low_stock(items: list[InventoryItem]) -> list[str]:
    """Return SKUs at or below LOW_STOCK_LIMIT."""
    return [item.sku for item in items if item.qty <= LOW_STOCK_LIMIT]


def format_report(
    items: list[InventoryItem],
    cats: dict[str, CategorySummary],
    skipped: int,
) -> str:
    """Render the formatted valuation report."""
    out = [
        f"=== {REPORT_TITLE} ===",
        f"Items: {len(items)} | Skipped: {skipped}",
        "-" * 50,
    ]
    total_val = Decimal("0.00")
    total_units = 0
    for item in items:
        total_val += item.net_value
        total_units += item.qty
        out.append(
            f"{item.sku} | {item.name} ({item.category}) | qty={item.qty} | "
            f"unit=${_fmt_money(item.unit_price)} | disc={item.discount_pct:.1f}% | net=${_fmt_money(item.net_value)}"
        )
    out.append("-" * 50)
    for cat_name in sorted(cats):
        d = cats[cat_name]
        out.append(
            f"Category {cat_name}: items={d.count} units={d.units} subtotal=${_fmt_money(d.value)}"
        )
    low = find_low_stock(items)
    if low:
        out.append(f"Low stock SKUs (<={LOW_STOCK_LIMIT}): {', '.join(low)}")
    out.append(f"Total Units: {total_units}")
    out.append(f"Grand Total: ${_fmt_money(total_val)}")
    return "\n".join(out)


def run_modern(
    filepath: str | Path,
    cat_filter: str = "",
    include_zero: bool = False,
    apply_tax: bool = False,
) -> str:
    """Load, parse, summarize, and format an inventory report."""
    lines = load_raw_lines(filepath)
    if not lines:
        return f"NO DATA FOUND: {filepath}"
    items, skipped = parse_and_build(lines, cat_filter, include_zero, apply_tax)
    cats = summarize_categories(items)
    return format_report(items, cats, skipped)


def build_parser() -> argparse.ArgumentParser:
    """Create CLI argument parser."""
    parser = argparse.ArgumentParser(description="Inventory valuation report")
    parser.add_argument("csv_path", help="Path to inventory CSV")
    parser.add_argument("--cat", default="", help="Filter by category")
    parser.add_argument("--zero", action="store_true", help="Include zero-quantity items")
    parser.add_argument("--tax", action="store_true", help="Apply sales tax")
    return parser


def main(argv: list[str] | None = None) -> int:
    """CLI entry point."""
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
    args = build_parser().parse_args(argv)
    print(run_modern(args.csv_path, args.cat, args.zero, args.tax))
    return 0


if __name__ == "__main__":
    sys.exit(main())
