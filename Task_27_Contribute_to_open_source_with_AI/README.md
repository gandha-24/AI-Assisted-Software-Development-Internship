Done = a genuine, small open-source contribution (`andrewsiah/agentswarm-data-tasks#300`) is implemented, tested against the upstream checker (`10/10` mutants killed), and packaged as a patch/PR draft for human submission.
Result = `contribution/0001-issue-300-parking-fee-tests.patch`, `issue_300.diff`, `test_output.txt`, and `PR_DRAFT.md` ready; PR submission is left for human execution (`gh` CLI is not installed).

## What Was Chosen and Why
- Re-checking earlier candidates showed `pytest-dev/pytest#14853` had an assignee + open PR and `chaoss/8Knot#1000` had an open PR.
- Chose [`andrewsiah/agentswarm-data-tasks#300`](https://github.com/andrewsiah/agentswarm-data-tasks/issues/300) (`MIT` licence, `CONTRIBUTING.md` present, unassigned, 0 open PRs, Python 3.11+ stdlib `unittest` only).
- **AI Policy:** Issue #300 and `CONTRIBUTING.md` explicitly state *"Humans, bots and AI-assisted contributors are welcome; disclose AI assistance in the PR."*

## What Was Changed & How Tested
- Implemented 10 `unittest.TestCase` methods in `tasks/parking-fee-tests/tests_submission.py` inside `$env:TEMP\oss_work` on branch `fix/issue-300-parking-fee-tests`.
- Ran `python tasks/parking-fee-tests/check.py --solution "$PWD/tasks/parking-fee-tests/tests_submission.py"` -> `PASS parking-fee-tests: reference passed; 10/10 implementation mutants killed` (saved in `contribution/test_output.txt` and `docs/output.txt`).
- **What to double-check:** Confirm all 10 test methods in `contribution/issue_300.diff` match `SPEC.md` and that `test_type_checked_before_range` makes sense to you.

## Human step (exact instructions)
1. Read every changed line in `contribution/issue_300.diff` and make sure you understand it.
2. Fork `https://github.com/andrewsiah/agentswarm-data-tasks` on GitHub.
3. Apply the patch to your fork clone and push the branch:
   ```powershell
   git clone https://github.com/<your-username>/agentswarm-data-tasks.git
   cd agentswarm-data-tasks
   git checkout -b fix/issue-300-parking-fee-tests
   git am "D:\Projects\AI Assisted S. Dev\Task_27_Contribute_to_open_source_with_AI\contribution\0001-issue-300-parking-fee-tests.patch"
   git push -u origin fix/issue-300-parking-fee-tests
   ```
4. Comment `/claim` on issue `#300` if needed, then open the PR on GitHub using `contribution/PR_DRAFT.md`.
5. Respond to any maintainer feedback yourself.
6. Paste the real PR link, status (`open`/`merged`), and date into `PR_LINK.md`.
7. Add what you learned from the review in `LEARNINGS.md`.

## Checklist
- [x] Candidates re-checked; unassigned MIT repo with `CONTRIBUTING.md` & AI-friendly policy selected
- [x] Upstream `check.py` passed (`10/10` mutants killed) in `$env:TEMP\oss_work`
- [x] Patch, diff, test output, and `PR_DRAFT.md` saved in `contribution/`
- [ ] Forked, pushed, PR opened, and `PR_LINK.md` updated — **PENDING (needs human)**
