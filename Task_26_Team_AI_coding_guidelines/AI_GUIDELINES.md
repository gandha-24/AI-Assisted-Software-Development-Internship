# Team AI Coding Guidelines

## Allowed Tools
- Approved IDE assistants and CLI coding agents configured with company SSO.
- Do not install unapproved browser extensions or third-party AI wrappers.

## Review Rules
- Treat AI-generated code like a junior teammate's PR: read every line before committing.
- Verify edge cases, error handling, and tests locally; never merge unreviewed output.

## Security Checks
- Check all AI code for injection (SQL/shell), missing auth checks, and unsafe deserialization.
- Run project linters and security/unit tests before opening a PR.

## Licence Rules
- Enable "block suggestions matching public code" where supported.
- Never paste copyleft (GPL/AGPL) snippets into proprietary repositories.

## Secrets Handling
- Store secrets only in `.env` (git-ignored) or a secret manager; never hardcode keys.

## How to Credit AI Use
- Commit trailer: `Co-authored-by: Antigravity AI <ai-assistant@example.com>`
- PR line: `AI-assisted: drafted initial implementation and unit tests; human-reviewed.`

## What to Never Paste into AI Tools
- API keys, passwords, tokens, private certificates, or `.env` files.
- Customer PII, production database dumps, or proprietary client contracts.
