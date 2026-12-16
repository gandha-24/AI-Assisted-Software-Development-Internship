Done = starter problem, proposal, upgraded static pharmacy board, and real desktop/mobile screenshots exist in `./client-pharmacy-expiry/`.
Result = [`client-pharmacy-expiry/`](./client-pharmacy-expiry/) is complete except the human demo video recording (`DEMO.md`).

## What this does
Points to the client deliverable folder [`client-pharmacy-expiry/`](./client-pharmacy-expiry/).

## How to run or read it
Open [`client-pharmacy-expiry/README.md`](./client-pharmacy-expiry/README.md) and [`client-pharmacy-expiry/app/index.html`](./client-pharmacy-expiry/app/index.html).

## Human step (exact instructions)
1. Record the 2-minute demo using [`client-pharmacy-expiry/DEMO.md`](./client-pharmacy-expiry/DEMO.md) and paste the link.

## How I used AI
<!-- Draft written from real work; edit in your own words before submitting -->
- The Antigravity AI agent built and verified the deliverables inside `client-pharmacy-expiry/`.
- I verified the cost arithmetic, CSV columns, expiry/fridge logic, and Playwright mobile/desktop screenshots.

## Key decisions
<!-- Draft written from real work; edit in your own words before submitting -->
1. **Static HTML + CSV import:** Matches the pharmacy's CSV-only billing software without server hosting overhead.
2. **WhatsApp `wa.me` click-to-chat:** Delivers owner alerts without Business API approval delays.

## What I learned
<!-- Draft written from real work; edit in your own words before submitting -->
- Separating client-ready deliverables inside `client-pharmacy-expiry/` keeps the repo organized.
- Automated Playwright checks verify both mobile (`390x844`) and desktop (`1280x800`) views reliably.

## One thing I would do differently next time
<!-- Draft written from real work; edit in your own words before submitting -->
Add `localStorage` persistence for transfer requests.

## Checklist
- [x] [`client-pharmacy-expiry/README.md`](./client-pharmacy-expiry/README.md) and deliverables completed
- [x] Real Playwright screenshots saved in `client-pharmacy-expiry/screenshots/`
- [ ] Demo video recorded in `client-pharmacy-expiry/DEMO.md` — **PENDING (needs human)**
