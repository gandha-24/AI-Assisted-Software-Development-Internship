# Key Architecture Decisions

1. **Custom HMAC/session CSRF helper instead of Flask-WTF:**
   - *Alternative:* Add `Flask-WTF` dependency.
   - *Trade-off:* Zero extra dependency and full visibility into `hmac.compare_digest` verification, while requiring explicit `<input type="hidden" name="csrf_token">` in each form.
2. **In-memory `LoginRateLimiter` instead of Redis:**
   - *Alternative:* External Redis rate limiter.
   - *Trade-off:* Works out of the box with SQLite and single-process Gunicorn/Flask, though counters reset on restart and are not shared across multiple worker processes.
3. **Fail fast if `SECRET_KEY` is missing outside `TESTING`:**
   - *Alternative:* Fall back to a hardcoded default key.
   - *Trade-off:* Prevents accidental deployment with a known session signing key.
