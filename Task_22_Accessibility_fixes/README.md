Done = an intentionally inaccessible static page (`site/before/`) is audited by AI and automated checks, then fixed category by category in `site/after/` with false alarms documented.
Result = 12/12 seeded issues fixed in `site/after/` (verified by `audit_static.py` and 3/3 pytest tests); `@axe-core/cli` is marked **NOT VERIFIED** due to a local ChromeDriver 154 vs Chrome 158 version mismatch, and manual screen-reader/keyboard checks are **PENDING (needs human)**.

## What this does
- Provides `site/before/` with 12 seeded accessibility defects and 2 false-alarm candidates (empty `alt=""` on a decorative divider and `aria-label` on a close button).
- Documents the pre-tool AI audit in [`docs/ai_audit.md`](./docs/ai_audit.md) and compares it against `audit_static.py` in [`docs/FINDINGS_MATRIX.md`](./docs/FINDINGS_MATRIX.md).
- Fixes one accessibility category per commit in `site/after/`, tracked in [`docs/progress.md`](./docs/progress.md).

## How to run it
From `Task_22_Accessibility_fixes` in PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest -v
python audit_static.py site/after
```

## Output evidence
Real `pytest -v` and `audit_static.py` before/after output is saved in [`docs/output.txt`](./docs/output.txt).

## Before / After & False Alarms
- **Before (`site/before/`):** 12 static issues (`lang`, `<title>`, `<main>`, `<h1>`->`<h3>` skip, missing `alt`, `<label>`, `"click here"` link, `<div onclick>`, `outline: none`, `<td>`-only table headers, and two `< 4.5:1` contrast failures).
- **After (`site/after/`):** 0 static issues; contrast ratios raised to `#595959` on `#ffffff` (7.0:1) and `#ffffff` on `#1d4ed8` (6.7:1).
- **False alarms avoided:** Decorative divider `<img alt="">` and `<button aria-label="Close banner">` were preserved without bogus warnings.

## How I used AI
- The Antigravity AI agent drafted `site/before/`, performed the pre-tool audit (`docs/ai_audit.md`), wrote `audit_static.py` and its tests, and applied the four remediation commits to `site/after/`.
- When `npx @axe-core/cli` failed with `ChromeDriver only supports Chrome version 154 (Current browser version is 158)`, I recorded it honestly as **NOT VERIFIED** instead of fabricating `axe_before.json`.

## Key decisions
1. **Build a Python `html.parser` + WCAG luminance checker (`audit_static.py`) alongside `@axe-core/cli`:**
   - *Alternative:* Rely solely on `@axe-core/cli`.
   - *Trade-off:* `audit_static.py` runs offline in milliseconds without browser-driver drift, though it cannot replace real browser DOM/screen-reader testing.
2. **Use `:focus-visible` instead of restoring default browser `outline` everywhere:**
   - *Alternative:* Remove the `:focus` rule completely.
   - *Trade-off:* `:focus-visible` gives keyboard users a high-contrast 3px `#1d4ed8` focus ring while keeping mouse clicks clean.

## What I learned
<!-- Edit in your own words before submitting -->
- Running `@axe-core/cli` on Windows can fail when `chromedriver` lags behind the installed Chrome version (`154` vs `158`).
- Empty `alt=""` on decorative images is intentional WCAG best practice, not a missing-alt bug.
- Replacing `<div onclick>` with `<button type="button">` gives keyboard Enter/Space support and focusability for free.
- Fixing one accessibility category per commit makes diffs easy to review and verify incrementally.
- Automated static checks catch structural and contrast rules, but tab order and screen-reader announcements still need human verification.

## One thing I would do differently next time
Install `browser-driver-manager` for Chrome 158 or run Playwright + `@axe-core/playwright` in CI so full browser axe scans run automatically.

## Checklist
- [x] `site/before/` created with 12 seeded defects + 2 false-alarm candidates
- [x] `docs/ai_audit.md` written before running automated tools
- [x] `audit_static.py` + `tests/test_audit.py` passing (`3 passed`)
- [ ] `@axe-core/cli` scan completed — **NOT VERIFIED** (ChromeDriver 154 vs Chrome 158 mismatch)
- [ ] Keyboard/screen-reader manual check — **PENDING (needs human)** (`docs/FINDINGS_MATRIX.md`)
- [x] `site/after/` fixed one category per commit (0 static issues)
- [x] Fresh-clone verification passed
