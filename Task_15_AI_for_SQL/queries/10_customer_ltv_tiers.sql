-- Question 10: Rank all customers by non-cancelled total spend with order count and lifetime value tiers (Gold >= 150, Silver >= 80, Bronze > 0, else None).
WITH customer_totals AS (
    SELECT
        c.id AS customer_id,
        c.name,
        COUNT(DISTINCT o.id) AS order_count,
        ROUND(COALESCE(SUM(oi.quantity * oi.unit_price), 0.0), 2) AS total_spend
    FROM customers c
    LEFT JOIN orders o
        ON o.customer_id = c.id AND o.status != 'cancelled'
    LEFT JOIN order_items oi
        ON oi.order_id = o.id
    GROUP BY c.id, c.name
)
SELECT
    customer_id,
    name,
    order_count,
    total_spend,
    CASE
        WHEN total_spend >= 150.0 THEN 'Gold'
        WHEN total_spend >= 80.0 THEN 'Silver'
        WHEN total_spend > 0.0 THEN 'Bronze'
        ELSE 'None'
    END AS ltv_tier
FROM customer_totals
ORDER BY total_spend DESC, customer_id ASC;
