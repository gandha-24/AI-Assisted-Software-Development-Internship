-- Question 7: Find customers whose completed order spend exceeds 100.00 ordered by completed spend descending then customer id ascending.
SELECT
    c.id AS customer_id,
    c.name,
    ROUND(SUM(oi.quantity * oi.unit_price), 2) AS completed_spend
FROM customers c
JOIN orders o ON o.customer_id = c.id
JOIN order_items oi ON oi.order_id = o.id
WHERE o.status = 'completed'
GROUP BY c.id, c.name
HAVING SUM(oi.quantity * oi.unit_price) > 100.0
ORDER BY completed_spend DESC, customer_id ASC;
