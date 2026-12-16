# Behaviour Change Register

| ID | Change | Old Output (Legacy) | New Output (Modern) | Reason | Risk |
| :--- | :--- | :--- | :--- | :--- | :--- |
| BC-01 | Switch money arithmetic from binary `float` to `Decimal` + `ROUND_HALF_UP` | `7/7` sample & edge-case reports identical; binary float drift possible on general `.005` inputs | Exact decimal arithmetic (`Decimal`) with explicit `ROUND_HALF_UP` | Eliminates IEEE-754 binary float drift in monetary sums and tax calculations. | Low: exact `.005` boundary cases not present in `edge_cases.csv` may round up by $0.01 compared to float truncation. |
