"""Modernized inventory report (Step 1: pathlib, with-blocks, csv, argparse)."""

import argparse
import csv
import sys
from pathlib import Path

REPORT_TITLE = "INVENTORY VALUATION REPORT"
TAX_RATE = 0.08
LOW_STOCK_LIMIT = 5
LAST_STATS = {}


def load_raw_lines(filepath):
    path = Path(filepath)
    if not path.exists():
        return []
    with path.open("r", encoding="utf-8") as handle:
        return handle.readlines()


def parse_and_build(lines, cat_filter, include_zero, apply_tax):
    global LAST_STATS
    items = []
    skipped = 0
    seen = {}
    for idx_line, raw_line in enumerate(lines, start=1):
        raw = raw_line.strip()
        if raw == "" or raw.startswith("#"):
            continue
        if idx_line == 1 and raw.lower().startswith("sku,"):
            continue
        parts = next(csv.reader([raw]))
        if len(parts) < 6:
            skipped += 1
            continue
        try:
            sku = parts[0].strip()
            name = parts[1].strip()
            cat = parts[2].strip()
            qty = int(parts[3].strip())
            price = float(parts[4].strip())
            disc_raw = parts[5].strip()
            disc = 0.0 if disc_raw == "" else float(disc_raw)
            if sku == "":
                sku = "UNKNOWN"
            if qty < 0:
                qty = 0
            if not include_zero and qty == 0:
                continue
            if cat_filter != "" and cat.lower() != cat_filter.lower():
                continue
            net = qty * price * (1.0 - disc / 100.0)
            if apply_tax:
                net = net * (1.0 + TAX_RATE)
            row = {
                "sku": sku,
                "name": name,
                "cat": cat,
                "qty": qty,
                "price": price,
                "disc": disc,
                "net": net,
            }
            if sku in seen:
                items[seen[sku]] = row
            else:
                seen[sku] = len(items)
                items.append(row)
        except (ValueError, IndexError):
            skipped += 1
    LAST_STATS = {"loaded": len(items), "skipped": skipped}
    return items


def summarize_categories(items):
    cats = {}
    for it in items:
        c = it["cat"]
        if c not in cats:
            cats[c] = {"count": 0, "units": 0, "value": 0.0}
        cats[c]["count"] += 1
        cats[c]["units"] += it["qty"]
        cats[c]["value"] += it["net"]
    return cats


def find_low_stock(items):
    return [it["sku"] for it in items if it["qty"] <= LOW_STOCK_LIMIT]


def format_report(items, cats, skipped):
    out = []
    out.append("=== %s ===" % REPORT_TITLE)
    out.append("Items: %d | Skipped: %d" % (len(items), skipped))
    out.append("-" * 50)
    total_val = 0.0
    total_units = 0
    for it in items:
        total_val += it["net"]
        total_units += it["qty"]
        out.append(
            "%s | %s (%s) | qty=%d | unit=$%.2f | disc=%.1f%% | net=$%.2f"
            % (it["sku"], it["name"], it["cat"], it["qty"], it["price"], it["disc"], it["net"])
        )
    out.append("-" * 50)
    for c in sorted(cats.keys()):
        d = cats[c]
        out.append(
            "Category %s: items=%d units=%d subtotal=$%.2f"
            % (c, d["count"], d["units"], d["value"])
        )
    low = find_low_stock(items)
    if low:
        out.append("Low stock SKUs (<=%d): %s" % (LOW_STOCK_LIMIT, ", ".join(low)))
    out.append("Total Units: %d" % total_units)
    out.append("Grand Total: $%.2f" % total_val)
    return "\n".join(out)


def run_modern(filepath, cat_filter="", include_zero=False, apply_tax=False):
    lines = load_raw_lines(filepath)
    if not lines:
        return "NO DATA FOUND: %s" % filepath
    items = parse_and_build(lines, cat_filter, include_zero, apply_tax)
    cats = summarize_categories(items)
    return format_report(items, cats, LAST_STATS["skipped"])


def build_parser():
    parser = argparse.ArgumentParser(description="Inventory valuation report")
    parser.add_argument("csv_path", help="Path to inventory CSV")
    parser.add_argument("--cat", default="", help="Filter by category")
    parser.add_argument("--zero", action="store_true", help="Include zero-quantity items")
    parser.add_argument("--tax", action="store_true", help="Apply sales tax")
    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)
    print(run_modern(args.csv_path, args.cat, args.zero, args.tax))
    return 0


if __name__ == "__main__":
    sys.exit(main())
