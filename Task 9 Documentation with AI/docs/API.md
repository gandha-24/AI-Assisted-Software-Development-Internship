# Bookshelf API Reference

Base URL (default): `http://127.0.0.1:5000`

All endpoints return JSON. Storage is in-memory per server process, pre-seeded with two made-up books (`id: 1` and `id: 2`).

---

## Endpoints

### 1. List All Books

- **Method & Path:** `GET /books`
- **Request Body:** None
- **Success Response (`200 OK`):**
```json
{
  "books": [
    {
      "id": 1,
      "title": "Clean Foundations",
      "author": "Author A",
      "year": 2022
    },
    {
      "id": 2,
      "title": "Testing First Steps",
      "author": "Author B",
      "year": 2024
    }
  ]
}
```
- **Error Responses:** None
- **Verified PowerShell Example:**
```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:5000/books" -Method Get
```

---

### 2. Get a Single Book

- **Method & Path:** `GET /books/<id>`
- **Request Body:** None
- **Success Response (`200 OK`):**
```json
{
  "id": 1,
  "title": "Clean Foundations",
  "author": "Author A",
  "year": 2022
}
```
- **Error Response (`404 Not Found`):**
```json
{
  "error": "Book not found."
}
```
- **Verified PowerShell Example:**
```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:5000/books/1" -Method Get
```

---

### 3. Create a Book

- **Method & Path:** `POST /books`
- **Headers:** `Content-Type: application/json`
- **Request Body:**
```json
{
  "title": "API Guide",
  "author": "Author C",
  "year": 2026
}
```
- **Validation Rules:**
  - `title`: non-empty string
  - `author`: non-empty string
  - `year`: integer between `1450` and `2100` (booleans and strings are rejected)
- **Success Response (`201 Created`):**
```json
{
  "id": 3,
  "title": "API Guide",
  "author": "Author C",
  "year": 2026
}
```
- **Error Responses (`400 Bad Request`):**
```json
{
  "error": "Field 'title' must be a non-empty string."
}
```
```json
{
  "error": "Content-Type must be application/json."
}
```
- **Verified PowerShell Example:**
```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:5000/books" `
  -Method Post `
  -ContentType "application/json" `
  -Body '{"title":"API Guide","author":"Author C","year":2026}'
```

---

### 4. Delete a Book

- **Method & Path:** `DELETE /books/<id>`
- **Request Body:** None
- **Success Response (`200 OK`):**
```json
{
  "deleted": 3
}
```
- **Error Response (`404 Not Found`):**
```json
{
  "error": "Book not found."
}
```
- **Verified PowerShell Example:**
```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:5000/books/3" -Method Delete
```
