Done = three pull requests were each reviewed by an AI reviewer and by a human review template, and the real problems each reviewer found or missed are compared.
Result = AI review caught 10/12 seeded issues (90.9% precision, 83.3% recall, 1 false positive, 3 nits); human and classmate reviews are marked PENDING (needs human) with templates and `compare.py` ready.

## What this does
- Provides a small Python expense-splitter `base_project/` with pytest tests.
- Adds three realistic pull requests as verified unified-diff patches (`prs/pr1_*.patch` .. `pr3_*.patch`) containing 12 real seeded issues (`GT-01`..`GT-12`), 4 decoys (`D-01`..`D-04`), and 3 style nits (`N-01`..`N-03`), documented in `docs/GROUND_TRUTH.md`.
- Records separate-pass AI reviews (`reviews/ai_review_pr1.md` .. `pr3.md`) and provides unfilled templates (`reviews/my_review_TEMPLATE.md`, `reviews/classmate_review_TEMPLATE.md`) plus `compare.py` to score precision and recall.

## How to run it
From `Task_18_Code_review_with_AI` in PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest -v
python compare.py
```

## Output evidence
Real test and comparison output is saved in [`docs/output.txt`](./docs/output.txt).

## How I used AI
- The Antigravity AI agent drafted `base_project/`, generated the three PR patches, authored `docs/GROUND_TRUTH.md`, performed three separate AI review passes without reading `GROUND_TRUTH.md` during review, and wrote `compare.py` and its tests.
- I verified every patch with `git apply --check`, ran `pytest` on both `base_project` and `compare.py`, and manually mapped AI comments in `reviews/findings_ai.json` against `docs/GROUND_TRUTH.md`.
- Human and classmate reviews were **not** fabricated; they remain `PENDING (needs human)` in `reviews/my_review_TEMPLATE.md`, `reviews/classmate_review_TEMPLATE.md`, and `docs/COMPARISON.md` (see `docs/HOW_TO_COMPLETE.md`).

## Key decisions
1. **Unified-diff patches in `prs/` instead of git branches:**
   - *Alternative:* Create three git branches and merge/diff them.
   - *Trade-off:* Keeping everything as `.patch` files obeys the single-branch constraint and makes reviews reproducible via `git apply --check`, at the cost of not testing GitHub PR UI threads.
2. **Exclude nits from the precision denominator in `compare.py`:**
   - *Alternative:* Count style nits as false positives.
   - *Trade-off:* Tracking nits in their own column prevents harmless style suggestions from distorting bug-detection precision, while still surfacing reviewer noise.

## What I learned
<!-- Edit in your own words before submitting -->
- AI reviewers are strong at spotting local security flaws (SQL injection, `shell=True`, hardcoded secrets) and common Python traps (mutable defaults, float rounding).
- AI reviewers can miss cross-file or process-level concerns like missing test coverage (`GT-08`) and file race conditions (`GT-11`).
- Separating decoys from real bugs in `GROUND_TRUTH.md` before reviewing makes false-positive measurement honest.
- On Windows, `git diff --no-index` with CRLF files caused `git apply --check` failures until line endings were normalized to LF.
- Precision and recall numbers only mean something when human reviewers also review blind before reading the AI comments.

## One thing I would do differently next time
Include a small script that checks each patch against a temporary copy of `base_project/` and runs `pytest` on the patched tree automatically.

## Checklist
- [x] `base_project/` implemented with passing tests
- [x] Three PR patches verified with `git apply --check` (12 real issues, 4 decoys, 3 nits)
- [x] `docs/GROUND_TRUTH.md` written before AI review passes
- [x] Three separate AI review files (`reviews/ai_review_pr1.md`..`pr3.md`)
- [ ] Human review completed — **PENDING (needs human)** (`reviews/my_review_TEMPLATE.md`)
- [ ] Classmate review completed — **PENDING (needs human)** (`reviews/classmate_review_TEMPLATE.md`)
- [x] `compare.py` and `tests/test_compare.py` passing (`docs/output.txt`)
- [x] Fresh-clone verification passed
