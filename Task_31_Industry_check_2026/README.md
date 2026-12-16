Done = 5 real December 2026 India AI/software job postings are verified, skills are ranked via `rank.py` and checked against Tasks 1–32, and a Playwright E2E trial passes.
Result = 5/5 real postings verified in `docs/postings/` & `industry-check-2026.md`, `rank.py` Top 10 computed (`AWS 4/5`, `Python 3/5`, `SQL 3/5`, `RAG 3/5`), and `trial_playwright/` passes (`1 passed`); LinkedIn post (`linkedin_post.md`) is ready for human publishing.

> **Reminder:** You can rate any outdated internship task **"Outdated"** on its card.

## What this does
- Stores 5 real India job postings (posted `2026-12-01` to `2026-12-16`) in `docs/postings/` and summarizes them in [`industry-check-2026.md`](./industry-check-2026.md).
- Counts skill frequencies with [`rank.py`](./rank.py) from [`skills.csv`](./skills.csv) and maps gaps against Tasks 1–32 via repo grep.
- Keeps the Playwright E2E trial in [`trial_playwright/`](./trial_playwright/) (`test_pharmacy_board.py` + screenshots).

## How to run it
From `Task_31_Industry_check_2026` in PowerShell:

```powershell
python rank.py
```

And for the Playwright trial (`trial_playwright/`):

```powershell
cd trial_playwright
.\.venv\Scripts\pytest.exe -v
```

## Output evidence
Real `rank.py` output, word-boundary repo grep results, and Playwright test output are saved in [`docs/output.txt`](./docs/output.txt).

## Human step (exact instructions)
1. Review [`linkedin_post.md`](./linkedin_post.md) (103 words, ends with `@Training Trains`).
2. Publish it on LinkedIn yourself.

## How I used AI
<!-- Draft written from real work; edit in your own words before submitting -->
- The Antigravity AI agent queried public Greenhouse job boards (`boards-api.greenhouse.io`) for 5 real December 2026 India roles, wrote `skills.csv`, `rank.py`, the grep check, `linkedin_post.md`, and the Playwright trial.
- Every URL, posting date, skill count, and grep hit was verified directly from tool output.

## Key decisions
<!-- Draft written from real work; edit in your own words before submitting -->
1. **Use public Greenhouse job board APIs instead of scraping login-walled portals:**
   - *Alternative:* Manually copy postings from LinkedIn/Naukri.
   - *Trade-off:* Public ATS endpoints return exact `updated_at` dates, full requirements, and stable URLs without bypassing logins or terms.
2. **Use word-boundary regex (`\bRAG\b`) when grepping Tasks 1–32:**
   - *Alternative:* Plain substring search.
   - *Trade-off:* Avoided false positives like matching `RAG` inside `average` or `storage`.

## What I learned
<!-- Draft written from real work; edit in your own words before submitting -->
- Real December 2026 India AI roles pair core engineering (`Python`, `SQL`, `AWS`, `CI/CD`) with applied `RAG` and `AI Agents`.
- Word-boundary grepping proved we already practiced `Python`, `SQL`, `JavaScript`, and `FastAPI`, while `AWS`, `RAG`, `AI Agents`, and `CI/CD` are our next growth areas.

## One thing I would do differently next time
<!-- Draft written from real work; edit in your own words before submitting -->
Include entry-level (0–2 year) postings alongside senior roles to compare junior vs senior skill expectations.

## Checklist
- [x] 5 real India job postings (posted `>= 2026-11-16`) saved in `docs/postings/` and `industry-check-2026.md`
- [x] `skills.csv` and `rank.py` run with Top 10 skills mapped to Tasks 1–32
- [x] Playwright E2E trial (`trial_playwright/`) kept intact and passing
- [x] `linkedin_post.md` drafted (90–120 words, `@Training Trains`, 3 hashtags)
- [ ] LinkedIn post published by human — **PENDING (needs human)**
