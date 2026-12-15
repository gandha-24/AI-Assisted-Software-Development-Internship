# Expected Answers (Hand-Checked via Plain Python)

All expected results below were computed directly from the seed lists in [`compute_expected.py`](../compute_expected.py) using plain Python loops (zero SQL), and saved as `expected/q01.json` through `expected/q10.json`.

---

## Working & Hand Verification

- **Q01 (`q01.json`) – Completed orders sorted by date:**
  Out of 12 orders, orders 4 and 10 are `cancelled` and order 6 is `pending`, leaving **9** `completed` orders (`1, 2, 3, 5, 7, 8, 9, 11, 12`) in chronological order.
- **Q02 (`q02.json`) – Products in Electronics or Stationery:**
  Categories 1 (`Electronics`) and 2 (`Stationery`) contain products `1, 2, 3, 4, 5` (**5 rows**).
- **Q03 (`q03.json`) – Order count by status:**
  `cancelled: 2` (orders 4, 10), `completed: 9`, `pending: 1` (order 6). Total = `12`.
- **Q04 (`q04.json`) – Cancelled orders with customer details:**
  Order `4` belongs to `Customer B` (`Bengaluru`, `2026-05-15`); Order `10` belongs to `Customer D` (`Pune`, `2026-06-03`) (**2 rows**).
- **Q05 (`q05.json`) – Customers with no orders:**
  Customers 1–5 appear in `orders`; only `Customer F` (`id=6`, `Kochi`) has 0 orders (**1 row**).
- **Q06 (`q06.json`) – Units and revenue per category (excluding cancelled orders):**
  - *Electronics:* Order 1 item 1 (`1*90=90`) + Order 2 item 3 (`2*45=90`) + Order 3 item 4 (`2*30=60`) + Order 9 item 11 (`1*30=30`) -> **6 units, $270.00**. (Cancelled orders 4 & 10 excluded!)
  - *Accessories:* Order 3 item 5 (`1*28=28`) + Order 6 item 8 (`3*15=45`) + Order 8 item 10 (`2*15=30`) + Order 12 item 14 (`2*28=56`) -> **8 units, $159.00**.
  - *Stationery:* Order 1 item 2 (`2*12=24`) + Order 5 item 7 (`2*25=50`) + Order 7 item 9 (`5*12=60`) + Order 11 item 13 (`1*25=25`) -> **10 units, $159.00**.
- **Q07 (`q07.json`) – Customers with completed spend > $100:**
  - `Customer A`: `90 + 24 + 90 + 30 = $234.00`
  - `Customer B`: `60 + 28 + 25 = $113.00`
  - `Customer C`: `50 + 56 = $106.00` (pending order 6 `$45` excluded)
  - `Customer D` (`$60`) and `Customer E` (`$30`) are below `$100` (**3 rows**).
- **Q08 (`q08.json`) – Products above average price:**
  Sum of 8 prices = `45 + 30 + 90 + 12 + 25 + 28 + 15 + 60 = 305.00`; average = `305.0 / 8 = 38.125`. Products strictly above `38.125` are `Mechanical Keyboard` (`90.0`), `Desk Lamp Pro` (`60.0`), and `USB-C Hub` (`45.0`) (**3 rows**).
- **Q09 (`q09.json`) – Top product per category by non-cancelled units:**
  - *Accessories:* `Cable Organizer` (`3+2=5` units) > `Laptop Sleeve` (`1+2=3`)
  - *Electronics:* `Wireless Mouse` (`2+1=3` units) > `USB-C Hub` (`2`) > `Mechanical Keyboard` (`1`; cancelled order 4 excluded!)
  - *Stationery:* `Grid Notebook` (`2+5=7` units) > `Fountain Pen` (`2+1=3`)
- **Q10 (`q10.json`) – Customer LTV tiers (all customers, excluding cancelled orders):**
  - `Customer A`: 3 orders, `$234.00` -> `Gold`
  - `Customer C`: 3 orders (including pending order 6), `$151.00` -> `Gold`
  - `Customer B`: 2 orders, `$113.00` -> `Silver`
  - `Customer D`: 1 order, `$60.00` -> `Bronze`
  - `Customer E`: 1 order, `$30.00` -> `Bronze`
  - `Customer F`: 0 orders, `$0.00` -> `None`
