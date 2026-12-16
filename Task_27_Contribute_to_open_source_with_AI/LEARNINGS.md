<!-- Draft from real work; edit in your own words -->
# Open-Source Contribution Learnings

## What I Learned Preparing This Contribution
- Re-checking candidate issues before starting saved wasted work: `pytest-dev/pytest#14853` already had 1 assignee and 1 open PR, and `chaoss/8Knot#1000` already had an open PR.
- Reading `CONTRIBUTING.md` and `tasks/parking-fee-tests/SPEC.md` up front revealed strict rules: Python 3.11+ stdlib `unittest` only, no skips, type checked before range (`-1.0` must raise `TypeError`), and `andrewsiah/agentswarm-data-tasks` explicitly welcomes AI-assisted contributions with PR disclosure.
- Running the repo's own `check.py` against 10 faulty mutants proved the 10-method test suite killed `10/10` mutants without touching any files outside `tests_submission.py`.

## After My PR Is Reviewed (Human Step)
1. **PENDING (needs human):** Record maintainer or automated review feedback here after opening the PR.
2. Note any follow-up edits you made and whether the PR was merged.
