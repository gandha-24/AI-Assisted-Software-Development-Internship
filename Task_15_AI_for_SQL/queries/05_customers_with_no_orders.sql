-- Question 5: Find all customers who have placed no orders ordered by customer id ascending.
SELECT c.id, c.name, c.city
FROM customers c
LEFT JOIN orders o ON o.customer_id = c.id
WHERE o.id IS NULL
ORDER BY c.id ASC;
