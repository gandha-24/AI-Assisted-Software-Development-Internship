# Contact Record Validator Specification

Target function signature (identical for Feature A and Feature B):
`validate_contacts(records: list[dict[str, str]]) -> tuple[list[dict[str, str]], list[dict[str, str]]]`

Returns `(valid_records, invalid_records)` where each entry in `invalid_records` includes `"index"` (0-based int) and `"reason"` (str).

## 8 Validation Rules
1. **Input type:** Each element must be a `dict` containing `name`, `email`, and `phone` string keys.
2. **Name presence:** `name` stripped of whitespace must be 2 to 60 characters long.
3. **Name characters:** `name` may contain only letters, spaces, hyphens, or apostrophes.
4. **Email format:** `email` (trimmed, lowercased) must match `local@domain.tld` with no spaces and a TLD of at least 2 letters.
5. **Email uniqueness:** Duplicate `email` values (case-insensitive) within the same batch are rejected on the second occurrence.
6. **Phone normalization:** Strip spaces, dashes, and parentheses from `phone`; keep an optional leading `+`.
7. **Phone length:** Normalized `phone` digits (excluding `+`) must be 10 to 15 digits long.
8. **Normalization on valid output:** Valid records are returned with trimmed `name`, lowercased trimmed `email`, and normalized `phone`.
