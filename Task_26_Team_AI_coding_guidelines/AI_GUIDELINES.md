# Team AI Coding Guidelines

## Allowed Tools
- Approved IDE assistants and CLI coding agents configured with company SSO.
- Do not install unapproved browser extensions or third-party AI wrappers.

## Review Rules
- Treat AI-generated code like a junior teammate's PR: read every line before committing.
- Verify edge cases, error handling, and tests locally; never merge unreviewed output.

## Security Checks & What to Never Paste
- Never paste API keys, passwords, tokens, `.env` files, customer PII, or production DB dumps.
- Check all AI code for injection (SQL/shell), missing auth checks, and unsafe deserialization.

## Secret Leak Runbook (If You Accidentally Pasted a Secret)
1. **Stop & Revoke:** Immediately rotate/revoke the exposed key, token, or password.
2. **Audit:** Check access logs for unauthorized usage during the exposure window.
3. **Notify:** Report the incident to the team lead / security channel within 1 hour.
4. **Prevent:** Move the secret to `.env` (git-ignored) and verify `.env.example` uses placeholders only.

## Licence Decision Table

| Licence | Commercial Closed-Source Use? | Key Obligation | Team Rule |
| :--- | :---: | :--- | :--- |
| MIT / BSD-3 | Yes | Keep copyright & licence notice | Allowed |
| Apache-2.0 | Yes | Keep notice + `NOTICE` + state changes | Allowed |
| LGPL-3.0 | Conditional | Dynamic linking / relinkable | Ask lead first |
| GPL-3.0 / AGPL-3.0 | No (copyleft) | Disclose derivative source | **Blocked** |

## How to Credit AI Use
- Commit trailer: `Co-authored-by: Antigravity AI <ai-assistant@example.com>`
- PR line: `AI-assisted: drafted initial implementation and unit tests; human-reviewed.`

## PR Template Snippet
See [`example_pull_request_template.md`](./example_pull_request_template.md).

## Rollout Checklist
- [ ] Share `AI_GUIDELINES.md` and `example_pull_request_template.md` with team
- [ ] Enable "block suggestions matching public code" in IDE settings
- [ ] Run `python tools/check_guidelines.py` in CI or pre-merge checks
- [ ] Review developer feedback after 2 weeks

## One-Page Quick Reference
1. Approved tools only -> 2. Never paste secrets/PII -> 3. Review every line & test -> 4. Check licences -> 5. Add AI-assisted PR line.
