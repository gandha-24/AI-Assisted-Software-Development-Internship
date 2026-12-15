# AI Accessibility Audit (Pre-Tool Inspection)

Conducted by inspecting `site/before/index.html` and `site/before/styles.css` **before** running any automated accessibility tool.

## Issues Identified by AI Review

1. **Missing `lang` attribute on `<html>`** (`index.html:2`) — Screen readers cannot determine document language.
2. **Missing `<title>` in `<head>`** (`index.html:3-6`) — Browser tabs and assistive tech lack a page title.
3. **Missing `<main>` landmark** (`index.html:12`) — Uses `<div class="main">` instead of semantic `<main>`.
4. **Skipped heading level (`<h1>` -> `<h3>`)** (`index.html:13,20`) — Skips `<h2>`, breaking heading outline navigation.
5. **Banner `<img>` missing `alt` attribute** (`index.html:16`) — Screen readers may read the raw data URI.
6. **Low contrast on `.muted-note`** (`styles.css:15-17`) — `#9aa0a6` on `#ffffff` fails WCAG AA 4.5:1.
7. **Low contrast on `.btn-primary`** (`styles.css:19-25`) — `#ffffff` on `#76b5ff` fails WCAG AA 4.5:1.
8. **Unlabeled `<input type="email">`** (`index.html:41`) — Uses `placeholder` only, no `<label for="...">`.
9. **Non-descriptive link text `"click here"`** (`index.html:38`) — Fails WCAG 2.4.4 Link Purpose in Context.
10. **Clickable `<div class="card" onclick="...">`** (`index.html:34-36`) — Not keyboard-focusable or operable with Enter/Space.
11. **Removed focus outline (`outline: none`)** (`styles.css:34-38`) — Strips keyboard focus indicator without a visible replacement.
12. **Data `<table>` uses `<td>` for headers** (`index.html:21-32`) — Missing `<th scope="col">` and `<caption>`.

## False-Alarm Candidates Checked
- **Decorative divider `<img ... alt="">`** (`index.html:18`) — Intentionally empty `alt=""` is **correct** per WCAG for decorative images (not a bug).
- **Close button `<button aria-label="Close banner">&times;</button>`** (`index.html:10`) — Valid accessible name via `aria-label` (not a bug).
