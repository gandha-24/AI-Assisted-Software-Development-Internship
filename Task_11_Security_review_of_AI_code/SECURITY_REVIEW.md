# Security Review – AI-Generated Login Backend

Reference: [OWASP Top Ten](https://owasp.org/www-project-top-ten/)

---

## Findings Summary

| Finding | Severity | OWASP Top 10 (2021) | Vulnerable Code (`insecure_version/app.py`) | Fixed Code (`secure_version/app.py`) | Test Proving Fix (`tests/test_secure_app.py`) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| SQL Injection bypasses login | **Critical** | A03: Injection | `f"... WHERE username = '{username}' AND password = '{password}'"` | Parameterised SQL: `WHERE username = ?` with tuple `(username,)` | `test_sql_injection_blocked` |
| Plain-text password storage | **Critical** | A02: Cryptographic Failures | `INSERT INTO users (username, password) VALUES (...)` storing raw password | `generate_password_hash(password, method="scrypt")` and `check_password_hash` | `test_passwords_are_salted_hashed_in_db` |
| Missing input & JSON validation | **High** | A03: Injection / A05: Security Misconfiguration | Accepted `""`, 500-char strings, and non-JSON bodies | `validate_credentials`: username 3–30 `[a-zA-Z0-9_]+`, password 10–128 chars, `request.is_json` | `test_input_validation_rejects_empty_oversized_and_invalid_chars`, `test_requires_json_content_type` |
| Hardcoded `SECRET_KEY` and `debug=True` | **High** | A05: Security Misconfiguration | `app.config["SECRET_KEY"] = "hardcoded-dev-secret-123"` and `app.run(debug=True)` | Reads `os.environ.get("SECRET_KEY")`, raises `RuntimeError` if missing, `debug=False` | `test_missing_secret_key_raises_error_and_debug_is_off` |
| User enumeration via login errors | **Medium** | A07: Identification and Authentication Failures | Returned `"User not found"` vs. `"Wrong password"` | Always returns `"Invalid username or password"` (`401`) for both failures | `test_generic_login_error_prevents_enumeration` |
| No brute-force protection | **Medium** | A07: Identification and Authentication Failures | Unlimited login guesses allowed | Tracks failed attempts (`MAX_FAILED_ATTEMPTS = 5`) and locks account for 300s (`429`) | `test_brute_force_lockout_triggers` |
| Missing secure session cookie flags | **Medium** | A05: Security Misconfiguration | Relied on default cookie settings without `HttpOnly`, `SameSite`, or env-controlled `Secure` | Sets `SESSION_COOKIE_HTTPONLY=True`, `SESSION_COOKIE_SAMESITE="Lax"`, `SESSION_COOKIE_SECURE` via env | `test_session_cookie_flags_configured` |

---

## Why AI-Generated Code Needs a Security Review

AI coding assistants optimize for code that runs quickly and looks clean, not necessarily code that is safe in production. When asked for a quick login prototype, AI tools frequently generate f-string SQL queries, plain-text password comparisons, hardcoded secret keys, and `debug=True` because those shortcuts appear in countless beginner tutorials. Those patterns introduce critical vulnerabilities—such as SQL injection and credential exposure—that still pass basic "happy path" manual testing. An intern or developer cannot detect these flaws by only testing valid logins. You must actively test with attack strings (`' OR '1'='1`), inspect database contents, check configuration flags, and review every authentication step against OWASP guidelines before trusting AI-generated backend code.

---

## AI-Written Code Security Reviewer Checklist

- [ ] Are all database queries parameterised (`?` / placeholders) with zero f-string or `+` SQL concatenation?
- [ ] Are passwords hashed with a salted slow hash (`scrypt`, `argon2`, `bcrypt`, or `pbkdf2`) and never stored or logged in plain text?
- [ ] Are length limits, allowed characters, and `Content-Type` validated on every user input?
- [ ] Are all secrets (`SECRET_KEY`, API keys, DB passwords) loaded from environment variables with no hardcoded fallbacks, and is `debug=False`?
- [ ] Do login and password-reset endpoints return generic error messages that hide whether a username exists?
- [ ] Is there rate limiting or brute-force lockout on authentication routes?
- [ ] Are session cookies configured with `HttpOnly`, `SameSite`, and `Secure` (for HTTPS)?
- [ ] Were negative security tests actually executed to prove attack payloads fail?
