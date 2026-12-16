Done = industry check template with exact search queries is ready, and a new-tool Playwright end-to-end test suite runs against Task 32's pharmacy board.
Result = 1/1 Playwright E2E test passing with real screenshots (`trial_playwright/screenshots/`); 5 real India job postings and LinkedIn post are PENDING (needs human).

## What this does
- Provides exact LinkedIn/Naukri/Indeed search queries and a 5-row job table template in [`industry-check-2026.md`](./industry-check-2026.md).
- Implements a real Playwright browser test suite in [`trial_playwright/test_pharmacy_board.py`](./trial_playwright/test_pharmacy_board.py) verifying Task 32's HTML board at desktop (`1280x800`) and mobile (`390x844`) viewports.

## How to run it
From `Task_31_Industry_check_2026/trial_playwright` in PowerShell (using a venv with `pytest` and `playwright` installed):

```powershell
pytest -v
```

## Output evidence
Real Playwright test output is saved in [`docs/output.txt`](./docs/output.txt) and screenshots in `trial_playwright/screenshots/`.

## Human step (exact instructions)
1. Run the search queries in `industry-check-2026.md` and fill 5 real India job postings from the last 30 days with real URLs.
2. Tally the top 10 skills and map which ones appeared in Tasks 1–32.
3. Publish your LinkedIn reflection post tagging Training Trains.

## How I used AI
<!-- Draft written from real work; edit in your own words before submitting -->
- The Antigravity AI agent drafted the search queries, `industry-check-2026.md`, and the Playwright E2E test suite in `trial_playwright/`.
- When live job-board listings could not be fetched directly, no fake companies or URLs were invented; only the Playwright trial was executed and recorded.

## Key decisions
<!-- Draft written from real work; edit in your own words before submitting -->
1. **Leave the 5-job table as `PENDING (needs human)` instead of guessing postings:**
   - *Alternative:* Copy generic job titles from memory.
   - *Trade-off:* Keeps every URL and posting 100% real and verifiable.
2. **Test Task 32's HTML board with Playwright for the 1–2 hour new-tool trial:**
   - *Alternative:* Write a throwaway script unrelated to the repo.
   - *Trade-off:* Gives immediate E2E regression coverage and mobile/desktop screenshots for Task 32.

## What I learned
<!-- Draft written from real work; edit in your own words before submitting -->
- Playwright's `page.locator(...).count()` and viewport resizing test real DOM state and responsive layout together.
- Honest industry research requires real, timestamped URLs rather than AI-summarized market trends.

## One thing I would do differently next time
<!-- Draft written from real work; edit in your own words before submitting -->
Add a small `count_skills.py` script alongside `skills.csv` so skill frequencies calculate automatically once the 5 postings are pasted.

## Checklist
- [ ] 5 real India job postings & URLs added to `industry-check-2026.md` — **PENDING (needs human)**
- [x] New tool trial (`trial_playwright/`) built and passing (`docs/output.txt`)
- [x] Real desktop & mobile screenshots captured (`trial_playwright/screenshots/`)
- [ ] LinkedIn post tagging Training Trains published — **PENDING (needs human)**
