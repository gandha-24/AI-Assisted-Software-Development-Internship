Done = a working single-file near-expiry & cold-chain pharmacy board (`app/index.html`) plus costed `problem.md`, `proposal.md`, and real desktop/mobile screenshots exist.
Result = CSV-capable board with red/amber expiry coding, transfer requests, `> 8 C` fridge alerts, `wa.me` link, and real Playwright screenshots in `screenshots/`.

## What this does
- Models the 5-store expiry + cold-chain problem (`Rs 1,27,000/month` total estimated cost) in [`problem.md`](./problem.md) and a 4-week plan in [`proposal.md`](./proposal.md).
- Implements a single-file, mobile-friendly HTML/CSS/JS board in [`app/index.html`](./app/index.html) with CSV upload + built-in sample data.

## How to run or read it
Open `app/index.html` directly in any browser (or load `app/sample_data.csv` via the file input).

## Screenshots
Real desktop (`1280x800`) and phone (`390x844`) Playwright screenshots are listed in [`screenshots/README.md`](./screenshots/README.md).

## Human step (exact instructions)
1. Record the 2-minute walkthrough using [`DEMO.md`](./DEMO.md) and paste the video link.

## How I used AI
<!-- Draft written from real work; edit in your own words before submitting -->
- The Antigravity AI agent drafted `problem.md`, `proposal.md`, and the upgraded `app/index.html`.
- I checked the cost arithmetic (`1,20,000 + 7,000 = 1,27,000/month`), verified all 5 CSV columns (`store, medicine, batch, expiry_date, quantity`), tested the `< 30` / `30–60` day filter thresholds and `> 8 C` fridge alert, and verified mobile layout with Playwright.

## Key decisions
<!-- Draft written from real work; edit in your own words before submitting -->
1. **Single-file static HTML/CSS/JS instead of a backend web app:**
   - *Alternative:* Build a Flask/Django server with a database.
   - *Trade-off:* Zero-install static HTML runs offline in any store browser from billing CSV exports, though multi-store live sync would later need a backend.
2. **CSV file import instead of direct billing-software API integration:**
   - *Alternative:* Reverse-engineer or integrate the billing vendor's API.
   - *Trade-off:* Existing billing software exports only CSV, so a client-side CSV reader delivers value in Week 1.
3. **WhatsApp click-to-chat (`wa.me`) link instead of WhatsApp Business API:**
   - *Alternative:* Pay for and verify a Meta WhatsApp Business API account.
   - *Trade-off:* `wa.me` needs zero API approval or monthly fee for a 5-store owner, at the cost of requiring a human click to send.

## What I learned
<!-- Draft written from real work; edit in your own words before submitting -->
- Checking arithmetic and explicit `assumption` labels in `problem.md` keeps client proposals credible.
- Client-side `File.text()` + `wa.me` links solve real small-business workflows without servers or API keys.
- Testing at both `390x844` phone width and `1280x800` desktop width catches horizontal table overflow early (`overflow-x: auto`).

## One thing I would do differently next time
<!-- Draft written from real work; edit in your own words before submitting -->
Persist transfer requests in `localStorage` so refreshing the browser does not clear pending requests.

## Checklist
- [x] `problem.md` arithmetic and `proposal.md` verified
- [x] `app/index.html` upgraded with CSV upload, red/amber expiry, transfer list, `> 8 C` alert, `wa.me` link
- [x] Real desktop and mobile Playwright screenshots saved in `screenshots/`
- [ ] 2-minute demo video recorded in `DEMO.md` — **PENDING (needs human)**
