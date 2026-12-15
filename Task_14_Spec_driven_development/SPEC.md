# Habit Tracker API Specification (`SPEC.md`)

## 1. Purpose

The Habit Tracker API is a Flask + SQLite REST service for creating daily habits, logging daily check-ins, calculating current streaks, and deleting habits with predictable validation and JSON error formats.

---

## 2. User Stories

- **US-01:** As a user, I want to create a named habit so I can track a daily goal.
- **US-02:** As a user, I want to list all my habits so I can see my active tracker and habit count.
- **US-03:** As a user, I want to view a single habit along with its check-in history and current streak.
- **US-04:** As a user, I want to log a check-in for a specific date (`YYYY-MM-DD`) so my progress is recorded.
- **US-05:** As a user, I want invalid names, duplicate names, exceeding 20 habits, duplicate check-ins, and future dates to be rejected with clear JSON error codes.
- **US-06:** As a user, I want to delete a habit (and its check-ins) when I no longer track it.

---

## 3. Data Model (SQLite)

### Table: `habits`
| Column | Type | Constraints |
| :--- | :--- | :--- |
| `id` | `INTEGER` | `PRIMARY KEY AUTOINCREMENT` |
| `name` | `TEXT` | `NOT NULL` (unique case-insensitively across active habits) |
| `created_at` | `TEXT` | `NOT NULL` (`YYYY-MM-DD` UTC/local ISO date) |

### Table: `checkins`
| Column | Type | Constraints |
| :--- | :--- | :--- |
| `id` | `INTEGER` | `PRIMARY KEY AUTOINCREMENT` |
| `habit_id` | `INTEGER` | `NOT NULL`, `FOREIGN KEY(habit_id) REFERENCES habits(id) ON DELETE CASCADE` |
| `checkin_date` | `TEXT` | `NOT NULL`, `UNIQUE(habit_id, checkin_date)` |

---

## 4. API Specification

All error responses MUST use this exact JSON shape:
```json
{
  "error": "<human-readable message>",
  "code": "<MACHINE_ERROR_CODE>"
}
```

### `POST /habits`
- **Request Body:** `{"name": "Read 20 pages"}` (`Content-Type: application/json`)
- **Success (`201 Created`):**
```json
{
  "id": 1,
  "name": "Read 20 pages",
  "created_at": "2026-12-15",
  "current_streak": 0
}
```
- **Error Responses:**
  - `400` (`INVALID_JSON`): missing or non-JSON body
  - `400` (`INVALID_NAME`): `name` missing, not a string, or trimmed length not in `1..50`
  - `409` (`DUPLICATE_HABIT`): habit with the same trimmed name (case-insensitive) already exists
  - `400` (`MAX_HABITS_REACHED`): 20 habits already exist

### `GET /habits`
- **Success (`200 OK`):**
```json
{
  "habits": [
    {
      "id": 1,
      "name": "Read 20 pages",
      "created_at": "2026-12-15",
      "current_streak": 0
    }
  ],
  "count": 1
}
```

### `GET /habits/<id>`
- **Success (`200 OK`):**
```json
{
  "id": 1,
  "name": "Read 20 pages",
  "created_at": "2026-12-15",
  "current_streak": 2,
  "checkins": ["2026-12-14", "2026-12-15"]
}
```
- **Error Response:** `404` (`HABIT_NOT_FOUND`)

### `POST /habits/<id>/checkins`
- **Request Body:** `{"date": "2026-12-15"}` (`date` optional; defaults to today's `YYYY-MM-DD` if omitted)
- **Success (`201 Created`):**
```json
{
  "habit_id": 1,
  "date": "2026-12-15",
  "current_streak": 1
}
```
- **Error Responses:**
  - `404` (`HABIT_NOT_FOUND`)
  - `400` (`INVALID_JSON`)
  - `400` (`INVALID_DATE`): not a valid `YYYY-MM-DD` calendar date
  - `400` (`FUTURE_DATE`): `date` is strictly after today
  - `409` (`DUPLICATE_CHECKIN`): check-in already exists for `(habit_id, date)`

### `DELETE /habits/<id>`
- **Success (`200 OK`):** `{"deleted": 1}`
- **Error Response:** `404` (`HABIT_NOT_FOUND`)

---

## 5. Validation & Streak Rules

- Habit `name` is trimmed before validation; length must be between `1` and `50` characters.
- Maximum `20` habits allowed at any time.
- Duplicate habit names are compared **case-insensitively** after trimming.
- Check-in `date` must match `YYYY-MM-DD` strictly (`10` chars) and represent a valid date not in the future (`date <= today`).
- **Streak Calculation (`current_streak`):** Counts consecutive calendar days ending at **today** (or **yesterday** if today has not yet been checked in); if neither today nor yesterday has a check-in, `current_streak` is `0`. Any missed day breaks the streak.

---

## 6. Acceptance Criteria

- **AC-01:** `POST /habits` with valid JSON `{"name": "Read"}` returns `201` with `id`, `name`, `created_at`, and `current_streak: 0`.
- **AC-02:** `POST /habits` trims leading/trailing whitespace from `name` before saving.
- **AC-03:** `POST /habits` accepts boundary names of length `1` and length `50`.
- **AC-04:** `POST /habits` rejects empty/whitespace names and names > `50` chars with `400` and code `INVALID_NAME`.
- **AC-05:** `POST /habits` rejects non-JSON requests with `400` and code `INVALID_JSON`.
- **AC-06:** `POST /habits` rejects duplicate habit names case-insensitively (`"Read"` vs `"read"`) with `409` and code `DUPLICATE_HABIT`.
- **AC-07:** `POST /habits` rejects creating a 21st habit with `400` and code `MAX_HABITS_REACHED`.
- **AC-08:** `GET /habits` returns `200` with `habits` list and integer `count`.
- **AC-09:** `GET /habits/<id>` returns `200` with habit fields, `current_streak`, and sorted `checkins` dates.
- **AC-10:** `GET /habits/<id>` for a nonexistent ID returns `404` with `error` and code `HABIT_NOT_FOUND`.
- **AC-11:** `POST /habits/<id>/checkins` with a valid date returns `201` with `habit_id`, `date`, and updated `current_streak`.
- **AC-12:** `POST /habits/<id>/checkins` without `date` defaults to today's `YYYY-MM-DD` date and returns `201`.
- **AC-13:** `POST /habits/<id>/checkins` for a nonexistent habit returns `404` with code `HABIT_NOT_FOUND`.
- **AC-14:** `POST /habits/<id>/checkins` rejects malformed dates (e.g. `"2026-13-01"` or `"15-12-2026"`) with `400` and code `INVALID_DATE`.
- **AC-15:** `POST /habits/<id>/checkins` rejects future dates (`> today`) with `400` and code `FUTURE_DATE`.
- **AC-16:** `POST /habits/<id>/checkins` rejects duplicate check-in on the same date with `409` and code `DUPLICATE_CHECKIN`.
- **AC-17:** `current_streak` counts consecutive days ending today (e.g., yesterday + today = `2`).
- **AC-18:** `current_streak` keeps yesterday's streak alive if today is not checked in yet (e.g., 2 days ago + yesterday = `2`).
- **AC-19:** `current_streak` resets across a gap day (e.g., 3 days ago + today = `1`, and no check-ins in last 2 days = `0`).
- **AC-20:** `DELETE /habits/<id>` returns `200` with `{"deleted": <id>}` and cascades check-in deletion.
- **AC-21:** `DELETE /habits/<id>` for a nonexistent ID returns `404` with code `HABIT_NOT_FOUND`.
- **AC-22:** Every error response (`400`, `404`, `409`) includes both `"error"` and `"code"` keys.

---

## 7. Spec Change Log

- **Clarification 1 (`POST /habits/<id>/checkins` body):** Clarified that an empty request body (no bytes) or `{}` with `application/json` defaults `date` to today, whereas sending non-empty non-JSON text returns `400 INVALID_JSON`.
- **Clarification 2 (`YYYY-MM-DD` strict format):** Clarified that `date` must be exactly 10 characters with zero-padded month and day (`^\d{4}-\d{2}-\d{2}$`), so unpadded strings like `"2026-1-5"` must return `400 INVALID_DATE`.
