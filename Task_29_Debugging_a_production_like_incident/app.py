"""Order average calculator with empty-list guard and structured logging."""

from __future__ import annotations

import logging
import uuid

logging.basicConfig(
    filename="app.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
)
logger = logging.getLogger(__name__)


def average_order_value(orders: list[float], request_id: str | None = None) -> float:
    """Compute average order amount, returning 0.0 when orders is empty."""
    req_id = request_id or uuid.uuid4().hex[:8]
    count = len(orders)
    logger.info("request_id=%s input_size=%d action=calculate_average", req_id, count)
    if count == 0:
        logger.warning("request_id=%s input_size=0 empty order list; returning 0.0", req_id)
        return 0.0
    try:
        avg = sum(orders) / count
    except Exception:
        logger.exception("request_id=%s input_size=%d unexpected failure", req_id, count)
        raise
    logger.info("request_id=%s input_size=%d average=%.2f", req_id, count, avg)
    return avg


if __name__ == "__main__":
    print(average_order_value([120.0, 80.0]))
    print(average_order_value([]))
