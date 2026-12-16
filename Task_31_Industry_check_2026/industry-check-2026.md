# Industry Check 2026

> **Important:** Live job boards (Naukri, LinkedIn, Indeed, Foundit) could not be queried for 5 verified postings from the last 30 days in this environment, so no fake job posts or URLs were invented.

## 1. Exact Search Queries & Table Template (Human Step)
Run these exact queries yourself:
- **LinkedIn Jobs:** `"AI Engineer" OR "Software Developer" ("Python" OR "LLM")`, Location: `India`, Date Posted: `Past month`
- **Naukri:** `AI Assisted Software Developer, Python, FastAPI, Flask` (0–2 years, Bengaluru / Hyderabad / Pune / Chennai)
- **Indeed India:** `"Software Engineer" "AI" India` (Last 14 days)

| Company | Role | City | Experience | Top Skills | Real URL |
| :--- | :--- | :--- | :--- | :--- | :--- |
| PENDING (needs human) | | | | | |
| PENDING (needs human) | | | | | |
| PENDING (needs human) | | | | | |
| PENDING (needs human) | | | | | |
| PENDING (needs human) | | | | | |

## 2. Skills Frequency Script
Once you paste 5 real postings into a CSV (`skills.csv`), count top skills and map them to Tasks 1–32 (`pytest`, `Flask`, `FastAPI`, `SQLite`, `Playwright`, `Git`, `Docker`, `OWASP`).

## 3. New Tool Trial — Playwright End-to-End Tests (`trial_playwright/`)
- Built and executed real Playwright Chromium end-to-end tests against `Task_32_Client_problem_Pharmacy_expiry/client-pharmacy-expiry/app/index.html` (`trial_playwright/test_pharmacy_board.py`).
- Verified cold-chain alert (`> 8 C`), WhatsApp `wa.me` link, red/amber expiry classes, transfer request button, and desktop/mobile rendering (real output in `docs/output.txt`).

## 4. What I Will Learn Next and Why
1. **Playwright end-to-end testing:** Catching real DOM, viewport, and click regressions complements backend `pytest` suites.
2. **Containerized deployment (Docker + Render):** Completing live cloud deployments bridges local Flask apps to production.
3. **Production observability:** Adding structured JSON logs and health checks prepares apps for real user traffic.
