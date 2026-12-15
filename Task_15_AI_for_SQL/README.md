Done means 10 SQL queries (from simple `WHERE`/`ORDER BY` up to CTEs, window functions, and `CASE` tiers) run against a seeded SQLite shop database, match hand-calculated Python expectations (`expected/q01.json`–`q10.json`), and every first-run SQL bug is documented and fixed.

## What this does

This project builds a small SQLite online shop (`customers`, `categories`, `products`, `orders`, `order_items`), computes ground-truth answers in plain Python (`compute_expected.py`), runs 10 progressive SQL queries (`queries/01`–`10`), and verifies every query against expected JSON via `pytest`.

## How to run it

From the repository root in Windows PowerShell (after cloning):

```powershell
cd Task_15_AI_for_SQL
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python build_db.py
pytest -v
python run_queries.py
```

## 10 Questions, Query Files, and Verified Results

| # | Question | Query File | Verified Result Summary |
| :--- | :--- | :--- | :--- |
| 1 | Completed orders sorted by date | [`01_completed_orders_sorted.sql`](./queries/01_completed_orders_sorted.sql) | 9 completed orders (`id` 1, 2, 3, 5, 7, 8, 9, 11, 12) |
| 2 | Products in Electronics or Stationery | [`02_products_filter_in_like.sql`](./queries/02_products_filter_in_like.sql) | 5 products (`id` 1–5) |
| 3 | Order count grouped by status | [`03_orders_per_status.sql`](./queries/03_orders_per_status.sql) | `cancelled`: 2, `completed`: 9, `pending`: 1 |
| 4 | Cancelled orders with customer details | [`04_orders_with_customer_names.sql`](./queries/04_orders_with_customer_names.sql) | 2 rows: Order 4 (`Customer B`), Order 10 (`Customer D`) |
| 5 | Customers with no orders | [`05_customers_with_no_orders.sql`](./queries/05_customers_with_no_orders.sql) | 1 row: `Customer F` (`id=6`, `Kochi`) |
| 6 | Units & revenue per category (non-cancelled) | [`06_revenue_per_category.sql`](./queries/06_revenue_per_category.sql) | `Electronics` ($270.00), `Accessories` ($159.00), `Stationery` ($159.00) |
| 7 | Customers with completed spend > $100 | [`07_high_spending_customers_having.sql`](./queries/07_high_spending_customers_having.sql) | 3 rows: `Customer A` ($234), `Customer B` ($113), `Customer C` ($106) |
| 8 | Products priced above average ($38.125) | [`08_products_above_avg_price.sql`](./queries/08_products_above_avg_price.sql) | 3 rows: `Mechanical Keyboard` ($90), `Desk Lamp Pro` ($60), `USB-C Hub` ($45) |
| 9 | Top product per category (CTE + `ROW_NUMBER`) | [`09_top_product_per_category.sql`](./queries/09_top_product_per_category.sql) | `Accessories`: Cable Organizer (5), `Electronics`: Wireless Mouse (3), `Stationery`: Grid Notebook (7) |
| 10 | Customer LTV tiers (CTE + `LEFT JOIN` + `CASE`) | [`10_customer_ltv_tiers.sql`](./queries/10_customer_ltv_tiers.sql) | 6 rows: `Customer A/C` (`Gold`), `B` (`Silver`), `D/E` (`Bronze`), `F` (`None`, $0.00) |

## Output evidence

- **Hand-calculated working:** [`docs/EXPECTED_ANSWERS.md`](./docs/EXPECTED_ANSWERS.md)
- **First test run (3 failures):** [`docs/first_run_output.txt`](./docs/first_run_output.txt)
- **Query bugs & fixes:** [`docs/QUERY_REVIEW.md`](./docs/QUERY_REVIEW.md)
- **Final passing run (`pytest -v` + `run_queries.py`):** [`docs/output.txt`](./docs/output.txt)

## How I used AI

- The AI agent in **Antigravity** drafted the SQLite schema, 12-order seed data, plain-Python ground-truth calculator (`compute_expected.py`), initial 10 SQL queries, and `pytest` verification harness.
- I generated the hand-checked JSON fixtures *before* writing SQL, ran the initial queries to uncover 3 genuine SQL mistakes (cancelled orders included in Q06/Q09 and `COUNT(o.id)` join fan-out in Q10), documented each failure in [`docs/QUERY_REVIEW.md`](./docs/QUERY_REVIEW.md), and fixed one query per commit.

## Key decisions

- Used small seed data (6 customers, 8 products, 12 orders) with intentional edge cases: `Customer F` with 0 orders, `Desk Lamp Pro` never ordered, 2 cancelled orders, `NULL` email/notes, and two customers in `Chennai`.
- Computed ground-truth answers in plain Python before running SQL so AI query mistakes could not hide behind circular testing.
- Used `LEFT JOIN` + `COALESCE(..., 0.0)` + `COUNT(DISTINCT o.id)` in Q10 so zero-order customers remain visible and multi-item orders are counted once.

## What I learned

<!-- Edit in your own words before submitting -->

- Writing plain-Python hand checks before generating SQL catches subtle errors that look completely valid in SQL syntax.
- Forgetting `WHERE status != 'cancelled'` silently inflates revenue and can even change which product ranks #1 in a window function.
- Joining `orders` with `order_items` causes join fan-out: `COUNT(o.id)` counts multi-item orders multiple times unless you write `COUNT(DISTINCT o.id)`.
- Putting `o.status != 'cancelled'` inside the `LEFT JOIN ... ON` condition (rather than `WHERE`) preserves customers who only had cancelled orders or zero orders.
- Checking `NULL` emails/notes and zero-order rows proves whether `LEFT JOIN` and `COALESCE` are working as intended.

## One thing I would do differently next time

Also add a query testing `NULL` note/email filtering explicitly (`IS NULL` vs `= NULL`) in the main query set.

## Done Checklist

- [x] [`db/schema.sql`](./db/schema.sql), [`db/seed.sql`](./db/seed.sql), and [`build_db.py`](./build_db.py) create and populate `shop.db`
- [x] [`compute_expected.py`](./compute_expected.py) and [`docs/EXPECTED_ANSWERS.md`](./docs/EXPECTED_ANSWERS.md) committed before SQL queries
- [x] 10 progressive SQL files in `queries/` each start with a plain-English question comment
- [x] First run saved to [`docs/first_run_output.txt`](./docs/first_run_output.txt) (3 real failures) and reviewed in [`docs/QUERY_REVIEW.md`](./docs/QUERY_REVIEW.md)
- [x] All 3 failing queries fixed one per commit; all 10 `pytest` tests pass in [`docs/output.txt`](./docs/output.txt) and on a fresh clone
