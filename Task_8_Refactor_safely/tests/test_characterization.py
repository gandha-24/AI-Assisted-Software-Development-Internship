import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from messy_orders import process


def test_empty_string_returns_empty_report(capsys) -> None:
    result = process("")
    captured = capsys.readouterr()
    assert result == "EMPTY REPORT"
    assert "No order data provided." in captured.out


def test_none_input_returns_empty_report(capsys) -> None:
    result = process(None)
    captured = capsys.readouterr()
    assert result == "EMPTY REPORT"
    assert "No order data provided." in captured.out


def test_whitespace_only_returns_empty_report() -> None:
    assert process("   \n\t  ") == "EMPTY REPORT"


def test_valid_order_no_discount_and_tax(capsys) -> None:
    result = process("Customer A,Pen Set,2,10.00,NONE")
    captured = capsys.readouterr()
    assert "Processed 1 valid order(s)." in captured.out
    assert "Customer A | Pen Set | qty=2 | unit=$10.00 | disc=$0.00 | tax=$1.60 | total=$21.60" in result
    assert "Subtotal: $20.00" in result
    assert "Discount: $0.00" in result
    assert "Tax: $1.60" in result
    assert "Grand Total: $21.60" in result


def test_gold_tier_discount() -> None:
    result = process("Customer A,Widget,2,50.00,gold")
    assert "disc=$15.00 | tax=$6.80 | total=$91.80" in result


def test_silver_tier_discount() -> None:
    result = process("Customer B,Notebook,3,20.00,SILVER")
    assert "disc=$6.00 | tax=$4.32 | total=$58.32" in result


def test_bulk_order_discount_threshold_exact() -> None:
    result = process("Customer C,Desk Lamp,2,50.00,BRONZE")
    assert "disc=$5.00 | tax=$7.60 | total=$102.60" in result


def test_malformed_line_error(capsys) -> None:
    result = process("Customer A,Widget,2")
    captured = capsys.readouterr()
    assert "SKIP: Customer A,Widget,2" in captured.out
    assert "No valid orders processed." in captured.out
    assert "Line 1: malformed row" in result
    assert "No valid orders." in result


def test_missing_customer_or_product() -> None:
    result = process(",Widget,2,10.00,NONE\nCustomer B,,2,10.00,NONE")
    assert "Line 1: missing customer or product" in result
    assert "Line 2: missing customer or product" in result


def test_negative_or_zero_quantity() -> None:
    result = process("Customer A,Widget,-3,10.00,NONE\nCustomer B,Widget,0,10.00,NONE")
    assert "Line 1: quantity must be positive" in result
    assert "Line 2: quantity must be positive" in result


def test_non_numeric_quantity_and_price() -> None:
    result = process("Customer A,Widget,abc,10.00,NONE\nCustomer B,Widget,2,xyz,NONE")
    assert "Line 1: invalid quantity" in result
    assert "Line 2: invalid price" in result


def test_negative_price_and_mixed_valid_orders() -> None:
    data = "\n".join(
        [
            "Customer A,Widget,2,60.00,GOLD",
            "",
            "Customer B,Bad Price,1,-5.00,NONE",
            "Customer C,Cable,3,15.00,SILVER",
        ]
    )
    result = process(data)
    assert "Valid Orders: 2" in result
    assert "Subtotal: $165.00" in result
    assert "Discount: $22.50" in result
    assert "Tax: $11.40" in result
    assert "Grand Total: $153.90" in result
    assert "Line 3: negative price" in result
