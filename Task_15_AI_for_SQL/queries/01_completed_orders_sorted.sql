-- Question 1: List all completed orders sorted by order date ascending, then order id ascending.
SELECT id, customer_id, order_date, status
FROM orders
WHERE status = 'completed'
ORDER BY order_date ASC, id ASC;
