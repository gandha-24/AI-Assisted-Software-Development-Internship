# Legacy Inventory Report Script (circa 2008 style)
# WARNING: Uses old Python idioms, globals, bare except, float money, manual CSV.

import os
import sys

REPORT_TITLE = "INVENTORY VALUATION REPORT"
TAX_RATE = 0.08
LOW_STOCK_LIMIT = 5
LAST_STATS = {}


def load_raw_lines(filepath):
    if not os.path.exists(filepath):
        return []
    f = open(filepath, "r")
    lines = f.readlines()
    f.close()
    return lines


def parse_and_build(lines, cat_filter, include_zero, apply_tax):
    global LAST_STATS
    items = []
    skipped = 0
    seen = {}
    i = 0
    while i < len(lines):
        raw = lines[i].strip()
        i = i + 1
        if raw == "":
            continue
        if raw.startswith("#"):
            continue
        if i == 1 and raw.lower().startswith("sku,"):
            continue
        parts = raw.split(",")
        if len(parts) < 6:
            skipped = skipped + 1
            continue
        try:
            sku = parts[0].strip()
            name = parts[1].strip()
            cat = parts[2].strip()
            qty = int(parts[3].strip())
            price = float(parts[4].strip())
            disc_raw = parts[5].strip()
            if disc_raw == "":
                disc = 0.0
            else:
                disc = float(disc_raw)
            if sku == "":
                # KNOWN QUIRK: accepts missing SKU if other fields parse!
                sku = "UNKNOWN"
            if qty < 0:
                # KNOWN QUIRK: clamps negative qty to 0 instead of skipping
                qty = 0
            if not include_zero and qty == 0:
                continue
            if cat_filter != "" and cat.lower() != cat_filter.lower():
                continue
            net = qty * price * (1.0 - disc / 100.0)
            if apply_tax:
                net = net * (1.0 + TAX_RATE)
            if sku in seen:
                # KNOWN QUIRK: overwrites previous row with same SKU
                idx = seen[sku]
                items[idx] = {
                    "sku": sku,
                    "name": name,
                    "cat": cat,
                    "qty": qty,
                    "price": price,
                    "disc": disc,
                    "net": net,
                }
            else:
                seen[sku] = len(items)
                items.append(
                    {
                        "sku": sku,
                        "name": name,
                        "cat": cat,
                        "qty": qty,
                        "price": price,
                        "disc": disc,
                        "net": net,
                    }
                )
        except:
            skipped = skipped + 1
    LAST_STATS = {"loaded": len(items), "skipped": skipped}
    return items


def summarize_categories(items):
    cats = {}
    for it in items:
        c = it["cat"]
        if c not in cats:
            cats[c] = {"count": 0, "units": 0, "value": 0.0}
        cats[c]["count"] = cats[c]["count"] + 1
        cats[c]["units"] = cats[c]["units"] + it["qty"]
        cats[c]["value"] = cats[c]["value"] + it["net"]
    return cats


def find_low_stock(items):
    low = []
    for it in items:
        if it["qty"] <= LOW_STOCK_LIMIT:
            low.append(it["sku"])
    return low


def format_report(items, cats, skipped):
    out = []
    out.append("=== %s ===" % REPORT_TITLE)
    out.append("Items: %d | Skipped: %d" % (len(items), skipped))
    out.append("-" * 50)
    total_val = 0.0
    total_units = 0
    for it in items:
        total_val = total_val + it["net"]
        total_units = total_units + it["qty"]
        line = "%s | %s (%s) | qty=%d | unit=$%.2f | disc=%.1f%% | net=$%.2f" % (
            it["sku"],
            it["name"],
            it["cat"],
            it["qty"],
            it["price"],
            it["disc"],
            it["net"],
        )
        out.append(line)
    out.append("-" * 50)
    for c in sorted(cats.keys()):
        d = cats[c]
        out.append(
            "Category %s: items=%d units=%d subtotal=$%.2f"
            % (c, d["count"], d["units"], d["value"])
        )
    low = find_low_stock(items)
    if len(low) > 0:
        out.append("Low stock SKUs (<=%d): %s" % (LOW_STOCK_LIMIT, ", ".join(low)))
    out.append("Total Units: %d" % total_units)
    out.append("Grand Total: $%.2f" % total_val)
    return "\n".join(out)


def run_legacy(filepath, cat_filter="", include_zero=False, apply_tax=False):
    lines = load_raw_lines(filepath)
    if len(lines) == 0:
        return "NO DATA FOUND: %s" % filepath
    items = parse_and_build(lines, cat_filter, include_zero, apply_tax)
    cats = summarize_categories(items)
    return format_report(items, cats, LAST_STATS["skipped"])


def main(argv):
    if len(argv) < 2:
        print("Usage: inventory_report.py <csv_path> [--cat NAME] [--zero] [--tax]")
        return 1
    path = argv[1]
    cat_filter = ""
    include_zero = False
    apply_tax = False
    j = 2
    while j < len(argv):
        if argv[j] == "--cat" and j + 1 < len(argv):
            cat_filter = argv[j + 1]
            j = j + 2
        elif argv[j] == "--zero":
            include_zero = True
            j = j + 1
        elif argv[j] == "--tax":
            apply_tax = True
            j = j + 1
        else:
            j = j + 1
    text = run_legacy(path, cat_filter, include_zero, apply_tax)
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
