# Campus Lost and Found — Architecture

```mermaid
flowchart LR
  B[Browser / Jinja2 UI] --> F[Flask App Factory]
  F --> A[Auth Blueprint: /register /login /logout]
  F --> I[Items Blueprint: / /items/new /items/id/edit /return /delete]
  F --> H[Health: /health]
  A --> DB[(SQLite: users, items)]
  I --> DB
```

## Data Model
- `users(id, username UNIQUE, password_hash, created_at)`
- `items(id, user_id FK, kind, title, category, description, item_date, location, status, created_at)`

## Security Approach
- `SECRET_KEY` required in production (`RuntimeError` if missing outside `TESTING`).
- `werkzeug.security` salted password hashes, generic `"Invalid username or password"` login error.
- Per-session HMAC-verified CSRF token on all POST forms.
- Ownership check (`item.user_id == session["user_id"]`, else `403`).
- Security headers (`X-Content-Type-Options`, `X-Frame-Options`, `Content-Security-Policy`) and `HttpOnly`/`SameSite=Lax` cookies.
