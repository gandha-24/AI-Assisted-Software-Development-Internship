-- Question 3: Count how many orders exist for each status ordered alphabetically by status.
SELECT status, COUNT(*) AS order_count
FROM orders
GROUP BY status
ORDER BY status ASC;
