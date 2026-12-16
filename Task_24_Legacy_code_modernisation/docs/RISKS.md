# Modernisation Risks & Mitigation

1. **Silent quirk regressions (`UNKNOWN` SKU, negative qty clamped to 0, duplicate SKU overwrite):**
   - *Mitigation:* Locked all 4 known quirks in `tests/golden/test_golden_master.py` and verified `tests/test_modern_equivalence.py` after every commit.
2. **Rounding differences when moving from `float` to `Decimal`:**
   - *Mitigation:* Quantized display totals with explicit `ROUND_HALF_UP` and compared all 7 sample/edge-case scenarios via `compare_old_new.py` (`identical=7, unexpectedly_different=0`).
