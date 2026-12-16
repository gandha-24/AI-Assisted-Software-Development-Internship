# Behaviour Change Register

| ID | Change | Old Output (Legacy) | New Output (Modern) | Reason | Risk |
| :--- | :--- | :--- | :--- | :--- | :--- |
| BC-01 | Switch money arithmetic from binary `float` to `Decimal` + `ROUND_HALF_UP` | `edge_cases.csv` (`X003`: `3 * 0.335 = 1.005`): `unit=$0.34`, `net=$1.00`, `Grand Total: $43.00` | `unit=$0.34`, `net=$1.01`, `Grand Total: $43.01` | Binary float `1.005` is `1.00499999999999989...` and rounds down; `Decimal` computes exact decimal cents and rounds half-up consistently. | Low: downstream reconcilers expecting legacy float truncation will see a +$0.01 correction on exact `.005` boundaries. |
