# AI Code Review – PR 1 (`pr1_group_settlement.patch`)

Reviewed `prs/pr1_group_settlement.patch` and `prs/PR_1_description.md`.

1. **File:** `base_project/splitter.py` | **Line:** 22 | **Severity:** High
   - **Comment:** `tags: list[str] = []` uses a mutable default list argument, so tags added to one expense will leak into future calls that omit `tags`.
   - **Suggestion:** Default to `tags: list[str] | None = None` and copy `list(tags)` if provided, or `[]`.

2. **File:** `base_project/splitter.py` | **Line:** 26 | **Severity:** High
   - **Comment:** `add_expense` no longer checks `if amount <= 0:`; negative or zero amounts are silently accepted as floats.
   - **Suggestion:** Restore `if amount <= 0: raise ValueError("Expense amount must be positive.")`.

3. **File:** `base_project/splitter.py` | **Line:** 40 | **Severity:** High
   - **Comment:** Switching from integer-cent `divmod` to `round(exp["amount"] / len(members), 2)` introduces float rounding drift (e.g., `$10.00 / 3` gives `3.33 * 3 = 9.99`, losing `$0.01`).
   - **Suggestion:** Keep integer-cent arithmetic with remainder distribution (`divmod`).

4. **File:** `base_project/splitter.py` | **Line:** 50 | **Severity:** High
   - **Comment:** `for idx in range(len(ordered) - 1):` has an off-by-one bug that omits the last member from `build_settlement_plan`.
   - **Suggestion:** Iterate directly with `for member, bal in ordered:`.

5. **File:** `base_project/splitter.py` | **Line:** 51 | **Severity:** Nit
   - **Comment:** Single-letter variable `x` reduces readability.
   - **Suggestion:** Rename `x` to `member`.
