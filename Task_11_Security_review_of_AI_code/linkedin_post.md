I completed a security review of an AI-style Flask and SQLite login prototype by first writing exploit tests to prove how broken it was. An unreviewed AI draft happily used f-string SQL queries, plain-text passwords, a hardcoded secret key, debug mode, and user-enumeration error messages.

Then I built a hardened version one commit at a time: parameterised queries, salted scrypt password hashing, strict username and password validation, required environment secrets, generic login errors, brute-force lockout, secure session cookies, and an HTML login form at the root route.

Seeing exploit tests pass on the draft and fail on the hardened code proved why AI output always needs adversarial testing.

#AppSec #Python #OWASP
