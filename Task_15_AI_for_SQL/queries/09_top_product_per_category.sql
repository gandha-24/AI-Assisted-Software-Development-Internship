-- Question 9: Find the top-selling product per category by total units sold in non-cancelled orders using a CTE and window function.
WITH product_sales AS (
    SELECT
        c.name AS category,
        p.id AS product_id,
        p.name AS product_name,
        SUM(oi.quantity) AS total_units
    FROM order_items oi
    JOIN orders o ON o.id = oi.order_id
    JOIN products p ON p.id = oi.product_id
    JOIN categories c ON c.id = p.category_id
    WHERE o.status != 'cancelled'
    GROUP BY c.name, p.id, p.name
),
ranked_sales AS (
    SELECT
        category,
        product_id,
        product_name,
        total_units,
        ROW_NUMBER() OVER (
            PARTITION BY category
            ORDER BY total_units DESC, product_id ASC
        ) AS rn
    FROM product_sales
)
SELECT category, product_id, product_name, total_units
FROM ranked_sales
WHERE rn = 1
ORDER BY category ASC;
