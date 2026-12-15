"""Compute expected answers for Q01-Q10 using plain Python loops (no SQL)."""

import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
EXPECTED_DIR = BASE_DIR / "expected"

CUSTOMERS = [
    {"id": 1, "name": "Customer A", "email": "a@example.com", "city": "Chennai", "joined_date": "2026-01-10"},
    {"id": 2, "name": "Customer B", "email": "b@example.com", "city": "Bengaluru", "joined_date": "2026-02-05"},
    {"id": 3, "name": "Customer C", "email": "c@example.com", "city": "Chennai", "joined_date": "2026-02-18"},
    {"id": 4, "name": "Customer D", "email": "d@example.com", "city": "Pune", "joined_date": "2026-03-01"},
    {"id": 5, "name": "Customer E", "email": None, "city": "Hyderabad", "joined_date": "2026-03-12"},
    {"id": 6, "name": "Customer F", "email": "f@example.com", "city": "Kochi", "joined_date": "2026-04-01"},
]

CATEGORIES = [
    {"id": 1, "name": "Electronics"},
    {"id": 2, "name": "Stationery"},
    {"id": 3, "name": "Accessories"},
]

PRODUCTS = [
    {"id": 1, "name": "USB-C Hub", "category_id": 1, "price": 45.00},
    {"id": 2, "name": "Wireless Mouse", "category_id": 1, "price": 30.00},
    {"id": 3, "name": "Mechanical Keyboard", "category_id": 1, "price": 90.00},
    {"id": 4, "name": "Grid Notebook", "category_id": 2, "price": 12.00},
    {"id": 5, "name": "Fountain Pen", "category_id": 2, "price": 25.00},
    {"id": 6, "name": "Laptop Sleeve", "category_id": 3, "price": 28.00},
    {"id": 7, "name": "Cable Organizer", "category_id": 3, "price": 15.00},
    {"id": 8, "name": "Desk Lamp Pro", "category_id": 3, "price": 60.00},
]

ORDERS = [
    {"id": 1, "customer_id": 1, "order_date": "2026-05-01", "status": "completed", "notes": "Leave at gate"},
    {"id": 2, "customer_id": 1, "order_date": "2026-05-10", "status": "completed", "notes": None},
    {"id": 3, "customer_id": 2, "order_date": "2026-05-12", "status": "completed", "notes": "Gift wrap"},
    {"id": 4, "customer_id": 2, "order_date": "2026-05-15", "status": "cancelled", "notes": "Customer changed mind"},
    {"id": 5, "customer_id": 3, "order_date": "2026-05-18", "status": "completed", "notes": None},
    {"id": 6, "customer_id": 3, "order_date": "2026-05-20", "status": "pending", "notes": None},
    {"id": 7, "customer_id": 4, "order_date": "2026-05-22", "status": "completed", "notes": "Call on arrival"},
    {"id": 8, "customer_id": 5, "order_date": "2026-05-25", "status": "completed", "notes": None},
    {"id": 9, "customer_id": 1, "order_date": "2026-06-01", "status": "completed", "notes": None},
    {"id": 10, "customer_id": 4, "order_date": "2026-06-03", "status": "cancelled", "notes": "Duplicate order"},
    {"id": 11, "customer_id": 2, "order_date": "2026-06-05", "status": "completed", "notes": None},
    {"id": 12, "customer_id": 3, "order_date": "2026-06-08", "status": "completed", "notes": "Morning delivery"},
]

ORDER_ITEMS = [
    {"id": 1, "order_id": 1, "product_id": 3, "quantity": 1, "unit_price": 90.00},
    {"id": 2, "order_id": 1, "product_id": 4, "quantity": 2, "unit_price": 12.00},
    {"id": 3, "order_id": 2, "product_id": 1, "quantity": 2, "unit_price": 45.00},
    {"id": 4, "order_id": 3, "product_id": 2, "quantity": 2, "unit_price": 30.00},
    {"id": 5, "order_id": 3, "product_id": 6, "quantity": 1, "unit_price": 28.00},
    {"id": 6, "order_id": 4, "product_id": 3, "quantity": 2, "unit_price": 90.00},
    {"id": 7, "order_id": 5, "product_id": 5, "quantity": 2, "unit_price": 25.00},
    {"id": 8, "order_id": 6, "product_id": 7, "quantity": 3, "unit_price": 15.00},
    {"id": 9, "order_id": 7, "product_id": 4, "quantity": 5, "unit_price": 12.00},
    {"id": 10, "order_id": 8, "product_id": 7, "quantity": 2, "unit_price": 15.00},
    {"id": 11, "order_id": 9, "product_id": 2, "quantity": 1, "unit_price": 30.00},
    {"id": 12, "order_id": 10, "product_id": 1, "quantity": 1, "unit_price": 45.00},
    {"id": 13, "order_id": 11, "product_id": 5, "quantity": 1, "unit_price": 25.00},
    {"id": 14, "order_id": 12, "product_id": 6, "quantity": 2, "unit_price": 28.00},
]


def compute_all() -> dict[str, list[dict]]:
    cust_by_id = {c["id"]: c for c in CUSTOMERS}
    cat_by_id = {cat["id"]: cat["name"] for cat in CATEGORIES}
    prod_by_id = {p["id"]: p for p in PRODUCTS}
    order_by_id = {o["id"]: o for o in ORDERS}

    # Q01: completed orders ordered by order_date ASC, id ASC
    q01 = [
        {"id": o["id"], "customer_id": o["customer_id"], "order_date": o["order_date"], "status": o["status"]}
        for o in sorted(ORDERS, key=lambda x: (x["order_date"], x["id"]))
        if o["status"] == "completed"
    ]

    # Q02: products in Electronics or Stationery ordered by id ASC
    q02 = [
        {"id": p["id"], "name": p["name"], "price": p["price"]}
        for p in sorted(PRODUCTS, key=lambda x: x["id"])
        if cat_by_id[p["category_id"]] in ("Electronics", "Stationery")
    ]

    # Q03: COUNT orders per status ordered by status ASC
    status_counts: dict[str, int] = {}
    for o in ORDERS:
        status_counts[o["status"]] = status_counts.get(o["status"], 0) + 1
    q03 = [
        {"status": s, "order_count": status_counts[s]}
        for s in sorted(status_counts)
    ]

    # Q04: cancelled orders with customer name and city ordered by order_id ASC
    q04 = [
        {
            "order_id": o["id"],
            "customer_name": cust_by_id[o["customer_id"]]["name"],
            "city": cust_by_id[o["customer_id"]]["city"],
            "order_date": o["order_date"],
        }
        for o in sorted(ORDERS, key=lambda x: x["id"])
        if o["status"] == "cancelled"
    ]

    # Q05: customers with no orders ordered by id ASC
    customers_with_orders = {o["customer_id"] for o in ORDERS}
    q05 = [
        {"id": c["id"], "name": c["name"], "city": c["city"]}
        for c in sorted(CUSTOMERS, key=lambda x: x["id"])
        if c["id"] not in customers_with_orders
    ]

    # Q06: revenue & units per category excluding cancelled orders
    cat_stats: dict[str, dict[str, float]] = {}
    for item in ORDER_ITEMS:
        o = order_by_id[item["order_id"]]
        if o["status"] == "cancelled":
            continue
        cat_name = cat_by_id[prod_by_id[item["product_id"]]["category_id"]]
        entry = cat_stats.setdefault(cat_name, {"total_units": 0, "revenue": 0.0})
        entry["total_units"] += item["quantity"]
        entry["revenue"] += item["quantity"] * item["unit_price"]
    q06 = [
        {"category": k, "total_units": int(v["total_units"]), "revenue": round(v["revenue"], 2)}
        for k, v in sorted(cat_stats.items(), key=lambda kv: (-kv[1]["revenue"], kv[0]))
    ]

    # Q07: customers with completed order spend > 100.0
    comp_spend: dict[int, float] = {}
    for item in ORDER_ITEMS:
        o = order_by_id[item["order_id"]]
        if o["status"] != "completed":
            continue
        cid = o["customer_id"]
        comp_spend[cid] = comp_spend.get(cid, 0.0) + item["quantity"] * item["unit_price"]
    q07 = [
        {"customer_id": cid, "name": cust_by_id[cid]["name"], "completed_spend": round(amt, 2)}
        for cid, amt in sorted(comp_spend.items(), key=lambda kv: (-kv[1], kv[0]))
        if amt > 100.0
    ]

    # Q08: products priced strictly above average product price
    avg_price = sum(p["price"] for p in PRODUCTS) / len(PRODUCTS)
    q08 = [
        {"id": p["id"], "name": p["name"], "price": p["price"]}
        for p in sorted(PRODUCTS, key=lambda x: (-x["price"], x["id"]))
        if p["price"] > avg_price
    ]

    # Q09: top product per category by total_units in non-cancelled orders
    prod_units: dict[int, int] = {}
    for item in ORDER_ITEMS:
        if order_by_id[item["order_id"]]["status"] == "cancelled":
            continue
        pid = item["product_id"]
        prod_units[pid] = prod_units.get(pid, 0) + item["quantity"]
    q09 = []
    for cat in sorted(CATEGORIES, key=lambda x: x["name"]):
        candidates = [
            (prod_units.get(p["id"], 0), p)
            for p in PRODUCTS
            if p["category_id"] == cat["id"] and prod_units.get(p["id"], 0) > 0
        ]
        candidates.sort(key=lambda tup: (-tup[0], tup[1]["id"]))
        top_units, top_prod = candidates[0]
        q09.append(
            {
                "category": cat["name"],
                "product_id": top_prod["id"],
                "product_name": top_prod["name"],
                "total_units": top_units,
            }
        )

    # Q10: customer LTV tiers across ALL customers excluding cancelled orders
    non_cancel_orders_by_cust: dict[int, set[int]] = {c["id"]: set() for c in CUSTOMERS}
    non_cancel_spend_by_cust: dict[int, float] = {c["id"]: 0.0 for c in CUSTOMERS}
    for o in ORDERS:
        if o["status"] != "cancelled":
            non_cancel_orders_by_cust[o["customer_id"]].add(o["id"])
    for item in ORDER_ITEMS:
        o = order_by_id[item["order_id"]]
        if o["status"] != "cancelled":
            non_cancel_spend_by_cust[o["customer_id"]] += item["quantity"] * item["unit_price"]

    def tier_for(spend: float) -> str:
        if spend >= 150.0:
            return "Gold"
        if spend >= 80.0:
            return "Silver"
        if spend > 0.0:
            return "Bronze"
        return "None"

    q10 = [
        {
            "customer_id": c["id"],
            "name": c["name"],
            "order_count": len(non_cancel_orders_by_cust[c["id"]]),
            "total_spend": round(non_cancel_spend_by_cust[c["id"]], 2),
            "ltv_tier": tier_for(non_cancel_spend_by_cust[c["id"]]),
        }
        for c in sorted(CUSTOMERS, key=lambda x: (-non_cancel_spend_by_cust[x["id"]], x["id"]))
    ]

    return {
        "q01": q01,
        "q02": q02,
        "q03": q03,
        "q04": q04,
        "q05": q05,
        "q06": q06,
        "q07": q07,
        "q08": q08,
        "q09": q09,
        "q10": q10,
    }


def main() -> None:
    EXPECTED_DIR.mkdir(parents=True, exist_ok=True)
    results = compute_all()
    for key, rows in results.items():
        out_path = EXPECTED_DIR / f"{key}.json"
        out_path.write_text(json.dumps(rows, indent=2) + "\n", encoding="utf-8")
        print(f"Wrote {out_path.name}: {len(rows)} row(s)")


if __name__ == "__main__":
    main()
