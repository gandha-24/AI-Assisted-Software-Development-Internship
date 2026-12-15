-- Question 2: List all products in the Electronics or Stationery categories ordered by product id ascending.
SELECT p.id, p.name, p.price
FROM products p
JOIN categories c ON c.id = p.category_id
WHERE c.name IN ('Electronics', 'Stationery')
ORDER BY p.id ASC;
