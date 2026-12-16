# 2-Minute Demo Script — Campus Lost and Found

## Scene-by-Scene Script
- **0:00–0:20 (Overview & Health):** Show `README.md` and hit `GET /health` -> `{"status": "ok"}`.
- **0:20–0:45 (Register & Login):** Register a student account, show password/username validation, and log in.
- **0:45–1:15 (Post & Search):** Create a lost item (`Blue Calculator`, `Hall B`), then filter the board by keyword and `lost`.
- **1:15–1:40 (Ownership & Return):** Show that another user cannot edit/delete the post (`403`), then mark it `Returned` as the owner.
- **1:40–2:00 (Tests & Wrap-up):** Run `pytest -v --cov=app` showing 4/4 passing at 89% coverage.

## Recording Steps (Human Step)
1. Start the app locally (`$env:SECRET_KEY="demo-key"; python -m flask --app wsgi:app run --port 8000`).
2. Record a 2-minute screen capture with OBS, Loom, or Windows Clipchamp.
3. Upload the video and paste the link below:
   - **Demo video link:** `<paste after recording>`
