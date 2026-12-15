"""Order report processor refactored into small, testable functions."""

from typing import Any

EXPECTED_FIELD_COUNT = 5
GOLD_DISCOUNT_RATE = 0.15
SILVER_DISCOUNT_RATE = 0.10
BULK_DISCOUNT_THRESHOLD = 100.0
BULK_DISCOUNT_RATE = 0.05
TAX_RATE = 0.08


def parse_line(line: str, line_number: int) -> tuple[dict[str, str] | None, str | None]:
    """Split a CSV order line into raw trimmed fields or return a malformed-row error."""
    parts = line.split(",")
    if len(parts) != EXPECTED_FIELD_COUNT:
        return None, f"Line {line_number}: malformed row"
    return {
        "customer": parts[0].strip(),
        "product": parts[1].strip(),
        "quantity_raw": parts[2].strip(),
        "price_raw": parts[3].strip(),
        "tier": parts[4].strip().upper(),
    }, None


def validate_order(
    parsed: dict[str, str], line_number: int
) -> tuple[dict[str, Any] | None, str | None]:
    """Validate parsed order fields and convert quantity and unit price to numbers."""
    if not parsed["customer"] or not parsed["product"]:
        return None, f"Line {line_number}: missing customer or product"

    try:
        quantity = int(parsed["quantity_raw"])
    except ValueError:
        return None, f"Line {line_number}: invalid quantity"

    if quantity <= 0:
        return None, f"Line {line_number}: quantity must be positive"

    try:
        unit_price = float(parsed["price_raw"])
    except ValueError:
        return None, f"Line {line_number}: invalid price"

    if unit_price < 0:
        return None, f"Line {line_number}: negative price"

    return {
        "customer": parsed["customer"],
        "product": parsed["product"],
        "quantity": quantity,
        "unit_price": unit_price,
        "tier": parsed["tier"],
    }, None


def calculate_discount(subtotal: float, tier: str) -> float:
    """Return the discount amount based on customer loyalty tier or bulk threshold."""
    if tier == "GOLD":
        return subtotal * GOLD_DISCOUNT_RATE
    if tier == "SILVER":
        return subtotal * SILVER_DISCOUNT_RATE
    if subtotal >= BULK_DISCOUNT_THRESHOLD:
        return subtotal * BULK_DISCOUNT_RATE
    return 0.0


def calculate_tax(net_amount: float) -> float:
    """Return sales tax calculated on the post-discount order amount."""
    return net_amount * TAX_RATE


def format_order_line(
    order: dict[str, Any], discount: float, tax: float, final_total: float
) -> str:
    """Format a single validated order line for the text report."""
    return (
        f"{order['customer']} | {order['product']} | qty={order['quantity']} "
        f"| unit=${order['unit_price']:.2f} | disc=${discount:.2f} "
        f"| tax=${tax:.2f} | total=${final_total:.2f}"
    )


def format_report(
    order_lines: list[str],
    totals: dict[str, float],
    valid_count: int,
    errors: list[str],
) -> str:
    """Build the complete multi-line order report with summary and error sections."""
    lines = ["=== ORDER REPORT ==="]
    lines.extend(order_lines if order_lines else ["No valid orders."])
    lines.extend(
        [
            "--- SUMMARY ---",
            f"Valid Orders: {valid_count}",
            f"Subtotal: ${totals['subtotal']:.2f}",
            f"Discount: ${totals['discount']:.2f}",
            f"Tax: ${totals['tax']:.2f}",
            f"Grand Total: ${totals['grand_total']:.2f}",
        ]
    )
    if errors:
        lines.append("--- ERRORS ---")
        lines.extend(errors)
    return "\n".join(lines)


def process(data: str | None) -> str:
    """Parse, validate, calculate totals for, and format a CSV-like order batch."""
    if data is None or not data.strip():
        print("No order data provided.")
        return "EMPTY REPORT"

    order_lines: list[str] = []
    errors: list[str] = []
    totals = {"subtotal": 0.0, "discount": 0.0, "tax": 0.0, "grand_total": 0.0}
    valid_count = 0

    for line_number, raw_line in enumerate(data.splitlines(), start=1):
        if not raw_line.strip():
            continue

        parsed, error = parse_line(raw_line, line_number)
        if error is None and parsed is not None:
            order, error = validate_order(parsed, line_number)
        else:
            order = None

        if error is not None or order is None:
            print(f"SKIP: {raw_line}")
            if error is not None:
                errors.append(error)
            continue

        subtotal = order["quantity"] * order["unit_price"]
        discount = calculate_discount(subtotal, order["tier"])
        net_amount = subtotal - discount
        tax = calculate_tax(net_amount)
        final_total = net_amount + tax

        totals["subtotal"] += subtotal
        totals["discount"] += discount
        totals["tax"] += tax
        totals["grand_total"] += final_total
        valid_count += 1
        order_lines.append(format_order_line(order, discount, tax, final_total))

    if valid_count == 0:
        print("No valid orders processed.")

    print(f"Processed {valid_count} valid order(s).")
    return format_report(order_lines, totals, valid_count, errors)


if __name__ == "__main__":
    sample_orders = "\n".join(
        [
            "Customer A,Widget Alpha,2,60.00,GOLD",
            "Customer B,Gadget Beta,1,120.00,BRONZE",
            "Customer C,Cable Pack,3,15.00,SILVER",
            "Customer D,Broken Row,abc,10.00,NONE",
        ]
    )
    report = process(sample_orders)
    print(report)
