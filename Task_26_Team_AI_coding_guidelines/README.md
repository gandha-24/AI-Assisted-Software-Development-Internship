Done = a concise team AI coding guideline, PR template, automated checker, and developer feedback request exist.
Result = `AI_GUIDELINES.md`, `example_pull_request_template.md`, `tools/check_guidelines.py` (5/5 pytest tests passing), and `FEEDBACK_REQUEST.md` created; developer feedback in `FEEDBACK.md` is PENDING (needs human).

## What this does
- Defines team AI rules, secret-leak runbook, licence decision table, and rollout checklist in [`AI_GUIDELINES.md`](./AI_GUIDELINES.md).
- Provides [`example_pull_request_template.md`](./example_pull_request_template.md) and [`tools/check_guidelines.py`](./tools/check_guidelines.py) to check PRs/commits for AI disclosure and leaked secrets.
- Supplies [`FEEDBACK_REQUEST.md`](./FEEDBACK_REQUEST.md) (5-question message) and [`FEEDBACK.md`](./FEEDBACK.md) for peer review.

## How to run it
From `Task_26_Team_AI_coding_guidelines` in PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest -v
```

## Output evidence
Real `pytest -v` output (5 passed) is saved in [`docs/output.txt`](./docs/output.txt).

## Human step (exact instructions)
1. Send the 5-question message in `FEEDBACK_REQUEST.md` to a teammate or mentor via WhatsApp or email.
2. Paste their real reply into `FEEDBACK.md` (with reviewer name, role, and date).
3. Update `AI_GUIDELINES.md` if needed, then fill in `"Changes I made because of the feedback"` inside `FEEDBACK.md`.

## How I used AI
<!-- Draft written from real work; edit in your own words before submitting -->
- The Antigravity AI agent drafted `AI_GUIDELINES.md`, `example_pull_request_template.md`, `tools/check_guidelines.py`, and its 5 pytest tests.
- I verified all 5 checker tests locally and kept `FEEDBACK.md` marked `PENDING (needs human)` rather than inventing developer feedback.

## Key decisions
<!-- Draft written from real work; edit in your own words before submitting -->
1. **Place `example_pull_request_template.md` inside the task folder instead of `.github/` at repo root:**
   - *Alternative:* Create `.github/pull_request_template.md` at the repository root.
   - *Trade-off:* Keeps changes strictly scoped to `Task_26_Team_AI_coding_guidelines` without altering root repository configuration.
2. **Require `AI-assisted:` on PR descriptions while checking secrets on both commits and PRs:**
   - *Alternative:* Enforce `AI-assisted:` on every single commit message.
   - *Trade-off:* PR-level disclosure avoids noisy commit trailers while still capturing AI involvement before merge.

## What I learned
<!-- Draft written from real work; edit in your own words before submitting -->
- A secret-leak runbook is just as important as a "never paste secrets" rule because mistakes happen under deadline pressure.
- A lightweight regex scanner (`check_guidelines.py`) makes policy rules enforceable in CI in under 50 lines of Python.
- Separating `FEEDBACK_REQUEST.md` (ready-to-send questions) from `FEEDBACK.md` makes getting real human review much faster.

## One thing I would do differently next time
<!-- Draft written from real work; edit in your own words before submitting -->
Add a pre-commit hook example that runs `check_guidelines.py` automatically on `COMMIT_EDITMSG`.

## Checklist
- [x] `AI_GUIDELINES.md` updated with rollout checklist, runbook, licence table, and quick reference
- [x] `example_pull_request_template.md` added inside task folder
- [x] `tools/check_guidelines.py` and 5 pytest tests passing (`docs/output.txt`)
- [x] `FEEDBACK_REQUEST.md` ready to send
- [ ] Real developer feedback collected in `FEEDBACK.md` — **PENDING (needs human)**
