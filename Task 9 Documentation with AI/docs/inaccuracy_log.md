# Inaccuracy Log – Reviewing `docs/ai_draft_README.md`

This table documents every mistake found in [`docs/ai_draft_README.md`](./ai_draft_README.md) by reading the actual code (`bookshelf_api/app.py`, `run.py`, `.env.example`, `requirements.txt`) and running the server and test suite.

| # | Draft Said | Reality | How I Verified | Fix |
| :--- | :--- | :--- | :--- | :--- |
| 1 | "managing books in a database" | Books are stored in an in-memory Python list seeded by `get_seed_books()` | Read `bookshelf_api/app.py` (`create_app`) | Documented clearly that storage is in-memory and resets on server restart |
| 2 | Setup skipped creating a virtual environment and `pip install -r requirements.txt` | A fresh clone fails with `ModuleNotFoundError: No module named 'flask'` without installing `requirements.txt` | Checked `.env.example`, `requirements.txt`, and fresh-clone setup | Added `.venv` creation, activation, and `pip install -r requirements.txt` in `README.md` |
| 3 | Uses `export FLASK_ENV=development` and `python app.py` | `FLASK_ENV` is deprecated in Flask 3.x, `export` fails in Windows PowerShell, and the runnable entrypoint is `run.py` (`debug=False`) | Inspected `run.py` and ran `python run.py` on Flask 3.1.3 | Updated run commands to PowerShell-compatible `python run.py` |
| 4 | Uses `export BOOKSHELF_PORT=8000` and claims port `8000` | `run.py` reads `PORT` (default `5000`) and `BOOKSHELF_HOST` (default `127.0.0.1`) | Read `run.py` lines 9–10 and `.env.example` | Corrected env vars to `PORT=5000` / `BOOKSHELF_HOST=127.0.0.1` and URL `http://127.0.0.1:5000` |
| 5 | Lists `PUT /books/<id>` endpoint | No `PUT` route exists in `bookshelf_api/app.py` | Checked all routes in `bookshelf_api/app.py` | Removed `PUT /books/<id>` from `README.md` and `docs/API.md` |
| 6 | Claims `POST /books` returns `200 OK` | `create_book()` returns HTTP `201` on success and HTTP `400` on invalid input | Checked `bookshelf_api/app.py` and `test_create_book_success` | Updated documented status code to `201 Created` (and `400 Bad Request` on errors) |
| 7 | Claims `DELETE /books/<id>` returns `204 No Content` | `delete_book()` returns HTTP `200` with JSON `{"deleted": <id>}` (or `404`) | Checked `bookshelf_api/app.py` and ran live `Invoke-RestMethod` | Updated documented status code to `200 OK` with the exact JSON body |
