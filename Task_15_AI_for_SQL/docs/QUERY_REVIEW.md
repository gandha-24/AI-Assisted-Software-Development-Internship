# Query Review Log – Task 15

Comparing the first run of all 10 SQL queries (`docs/first_run_output.txt`) against the hand-checked Python fixtures (`expected/q01.json`–`expected/q10.json`) revealed **3 real query failures** (`q06`, `q09`, `q10`). Each failure and its verified fix are documented below.

---

## Query 06 – Revenue per Category (`queries/06_revenue_per_category.sql`)

- **Wrong SQL:**
```sql
SELECT c.name AS category, SUM(oi.quantity) AS total_units,
       ROUND(SUM(oi.quantity * oi.unit_price), 2) AS revenue
FROM order_items oi
JOIN orders o ON o.id = oi.order_id
JOIN products p ON p.id = oi.product_id
JOIN categories c ON c.id = p.category_id
GROUP BY c.id, c.name
ORDER BY revenue DESC, category ASC;
```
- **Wrong Result:** `Electronics` returned `total_units: 9`, `revenue: 495.0`.
- **Expected Result:** `Electronics` should have `total_units: 6`, `revenue: 270.0`.
- **Why It Was Wrong:** The query omitted `WHERE o.status != 'cancelled'`, so cancelled Order 4 (`2 x $90 = $180`) and cancelled Order 10 (`1 x $45 = $45`) were wrongly included in Electronics totals.
- **Fixed SQL (commit `bc9b53f`):** Added `WHERE o.status != 'cancelled'` before `GROUP BY`.

---

## Query 09 – Top Product per Category (`queries/09_top_product_per_category.sql`)

- **Wrong SQL:**
```sql
WITH product_sales AS (
    SELECT c.name AS category, p.id AS product_id, p.name AS product_name,
           SUM(oi.quantity) AS total_units
    FROM order_items oi
    JOIN orders o ON o.id = oi.order_id
    JOIN products p ON p.id = oi.product_id
    JOIN categories c ON c.id = p.category_id
    GROUP BY c.name, p.id, p.name
) ...
```
- **Wrong Result:** For `Electronics`, returned `product_id: 1` (`USB-C Hub`, `total_units: 3`).
- **Expected Result:** For `Electronics`, should return `product_id: 2` (`Wireless Mouse`, `total_units: 3`).
- **Why It Was Wrong:** Without `WHERE o.status != 'cancelled'`, cancelled Order 10 gave `USB-C Hub` an extra unit (`2 + 1 = 3`), tying `Wireless Mouse` and winning the tie-break `product_id ASC`.
- **Fixed SQL (commit `92e7996`):** Added `WHERE o.status != 'cancelled'` inside the `product_sales` CTE.

---

## Query 10 – Customer Lifetime Value Tiers (`queries/10_customer_ltv_tiers.sql`)

- **Wrong SQL:**
```sql
    SELECT c.id AS customer_id, c.name,
           COUNT(o.id) AS order_count,
           ROUND(COALESCE(SUM(oi.quantity * oi.unit_price), 0.0), 2) AS total_spend
    FROM customers c
    LEFT JOIN orders o ON o.customer_id = c.id AND o.status != 'cancelled'
    LEFT JOIN order_items oi ON oi.order_id = o.id
    GROUP BY c.id, c.name
```
- **Wrong Result:** `Customer A` returned `order_count: 4` (and `Customer B` also had inflated item-level count).
- **Expected Result:** `Customer A` placed **3** distinct non-cancelled orders (Orders 1, 2, and 9).
- **Why It Was Wrong:** Joining `orders` to `order_items` creates one row per line item (**join fan-out**). Because Order 1 has 2 items, `COUNT(o.id)` counted Order 1 twice.
- **Fixed SQL (commit `405e1f6`):** Changed `COUNT(o.id)` to `COUNT(DISTINCT o.id)`.
