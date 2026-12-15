# Bookshelf API (AI First Draft - Unverified)

A simple REST API for managing books in a database.

## Setup and Run

Run the server directly with Python:

```bash
export FLASK_ENV=development
export BOOKSHELF_PORT=8000
python app.py
```

The API listens on `http://localhost:8000`.

## Endpoints

- `GET /books` — Returns all books (`200 OK`).
- `GET /books/<id>` — Returns one book (`200 OK`).
- `POST /books` — Adds a new book and returns `200 OK`.
- `PUT /books/<id>` — Updates an existing book's title, author, or year (`200 OK`).
- `DELETE /books/<id>` — Deletes a book and returns `204 No Content`.
