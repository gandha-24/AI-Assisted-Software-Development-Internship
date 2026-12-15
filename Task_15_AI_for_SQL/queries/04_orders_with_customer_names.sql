-- Question 4: List all cancelled orders along with each customer's name and city ordered by order id ascending.
SELECT o.id AS order_id, c.name AS customer_name, c.city, o.order_date
FROM orders o
INNER JOIN customers c ON c.id = o.customer_id
WHERE o.status = 'cancelled'
ORDER BY o.id ASC;
