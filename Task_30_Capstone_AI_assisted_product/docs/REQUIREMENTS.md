# Campus Lost and Found — Requirements

## User Stories
- **US-01:** As a student, I can register and log in so I can post and manage my own lost/found reports.
- **US-02:** As a user, I can post a lost or found item with category, description, date, and location.
- **US-03:** As a visitor or user, I can search and filter items by keyword, kind (`lost`/`found`), category, and status (`open`/`returned`).
- **US-04:** As a post owner, I can edit, mark as returned, or delete only my own posts.

## Scope & Non-Goals
- **In scope:** Session auth, CSRF protection, parameterized SQLite storage, responsive HTML UI, `/health` endpoint.
- **Non-goals:** Image uploads, real-time chat, or email notifications (out of scope for MVP).
