-- Question 8: Find all products whose price is strictly above the average product price ordered by price descending then id ascending.
SELECT id, name, price
FROM products
WHERE price > (SELECT AVG(price) FROM products)
ORDER BY price DESC, id ASC;
