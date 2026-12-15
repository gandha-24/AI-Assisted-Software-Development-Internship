"""Order average calculator with a deliberate empty-list bug."""

import logging

logging.basicConfig(
    filename="app.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
)


def average_order_value(orders: list[float]) -> float:
    """Compute average order amount (BUG: crashes when orders is empty)."""
    logging.info("Calculating average for %d orders", len(orders))
    total = sum(orders)
    avg = total / len(orders)  # Deliberate ZeroDivisionError when orders == []
    logging.info("Average order value: %.2f", avg)
    return avg


if __name__ == "__main__":
    print(average_order_value([120.0, 80.0]))
    print(average_order_value([]))
