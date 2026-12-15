# Accessibility Findings Matrix

## Automated Tool Status
- **Static Python checker (`audit_static.py`):** Verified locally (found 12/12 seeded issues on `site/before`, 0 on `site/after`).
- **`@axe-core/cli`:** **NOT VERIFIED** — `npx --yes @axe-core/cli` failed with `Error: session not created: This version of ChromeDriver only supports Chrome version 154 (Current browser version is 158.0.8127.109)`.
- **Browser / Screen-reader manual check:** **PENDING (needs human)** — see instructions below.

## Findings Comparison

| ID | Issue | AI Audit | Static Checker | `@axe-core/cli` | Manual Check |
| :--- | :--- | :---: | :---: | :---: | :---: |
| A11Y-01 | Missing `lang` on `<html>` | Caught | Caught | NOT VERIFIED | PENDING |
| A11Y-02 | Missing `<title>` | Caught | Caught | NOT VERIFIED | PENDING |
| A11Y-03 | Missing `<main>` landmark | Caught | Caught | NOT VERIFIED | PENDING |
| A11Y-04 | Heading skip `<h1>` -> `<h3>` | Caught | Caught | NOT VERIFIED | PENDING |
| A11Y-05 | Banner `<img>` missing `alt` | Caught | Caught | NOT VERIFIED | PENDING |
| A11Y-06 | Low contrast `.muted-note` | Caught | Caught | NOT VERIFIED | PENDING |
| A11Y-07 | Low contrast `.btn-primary` | Caught | Caught | NOT VERIFIED | PENDING |
| A11Y-08 | Unlabeled `<input type="email">` | Caught | Caught | NOT VERIFIED | PENDING |
| A11Y-09 | Non-descriptive `"click here"` link | Caught | Caught | NOT VERIFIED | PENDING |
| A11Y-10 | Clickable `<div onclick>` not keyboard-accessible | Caught | Caught | NOT VERIFIED | PENDING |
| A11Y-11 | `outline: none` without focus indicator | Caught | Caught | NOT VERIFIED | PENDING |
| A11Y-12 | `<table>` missing `<th>` headers | Caught | Caught | NOT VERIFIED | PENDING |
| FA-01 | Decorative divider `<img alt="">` | Not a bug | Ignored (correct) | NOT VERIFIED | PENDING |
| FA-02 | `<button aria-label="Close banner">` | Not a bug | Ignored (correct) | NOT VERIFIED | PENDING |

## Manual Check Steps (For Human Reviewer)
1. Serve `site/before/` and `site/after/` locally (`python -m http.server 8765`).
2. Press `Tab` through the whole page to confirm keyboard focus order and visible focus rings on `site/after/`.
3. Run Lighthouse Accessibility audit in Chrome DevTools (or `npx browser-driver-manager install chrome` then `npx @axe-core/cli`).
4. Test `site/after/` with NVDA or Windows Narrator and record results here.
