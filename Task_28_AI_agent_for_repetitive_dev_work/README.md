Done = an offline changelog generator (`changelog_agent.py`) groups git log lines with `--since`, `--output`, `--dry-run`, a human `REVIEW REQUIRED` banner, pytest tests, and real runtime benchmarks.
Result = 4/4 pytest tests passing, `CHANGELOG_DRAFT.md` generated from `sample_git_log.txt`, and median script runtime measured at `0.0076 ms` (`docs/output.txt`).

## What this does
- Parses `git log --oneline` text into `Features`, `Fixes`, `Docs`, and `Other` sections in `CHANGELOG_DRAFT.md`.
- Supports `--since <sha>`, `--output <path>`, and `--dry-run` (shows what an optional `OPENAI_API_KEY` hook would send without calling any API).
- Prepends a `REVIEW REQUIRED` banner and checklist to enforce human review before release.

## How to run it
From `Task_28_AI_agent_for_repetitive_dev_work` in PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest -v
python changelog_agent.py sample_git_log.txt --output CHANGELOG_DRAFT.md
python changelog_agent.py sample_git_log.txt --dry-run
```

## Output evidence
Real `pytest -v`, `CHANGELOG_DRAFT.md` generation, and 5-run `time.perf_counter()` output are saved in [`docs/output.txt`](./docs/output.txt) and [`CHANGELOG_DRAFT.md`](./CHANGELOG_DRAFT.md).

## Human step (exact instructions)
1. Time yourself manually grouping the 10 lines of `sample_git_log.txt` into a Markdown changelog.
2. Fill in `Manual time (minutes): ____` inside `LIMITS_AND_TIME_SAVED.md` and compute `Time saved = Manual time - (Script runtime + Human review time)`.
3. Review `CHANGELOG_DRAFT.md` and tick its 3-item `REVIEW REQUIRED` checklist.

## How I used AI
<!-- Draft written from real work; edit in your own words before submitting -->
- The Antigravity AI agent refactored `changelog_agent.py` to add `--since`, `--output`, `--dry-run`, the `REVIEW REQUIRED` banner, and 4 pytest tests.
- I ran the 5-run `time.perf_counter()` benchmark locally (`0.0076 ms` median) and left the manual baseline blank for a real human timing.

## Key decisions
<!-- Draft written from real work; edit in your own words before submitting -->
1. **Deterministic offline prefix grouping by default with an opt-in `--dry-run` AI hook:**
   - *Alternative:* Call an LLM API on every run.
   - *Trade-off:* Offline grouping runs in `0.0076 ms` with zero API cost or key exposure, while `--dry-run` previews any optional AI payload safely.
2. **Always prepend a `REVIEW REQUIRED` banner to `CHANGELOG_DRAFT.md`:**
   - *Alternative:* Output a clean `CHANGELOG.md` directly.
   - *Trade-off:* Forces a human to catch bad prefixes, merge commits, and internal WIP notes before publishing.

## What I learned
<!-- Draft written from real work; edit in your own words before submitting -->
- For repetitive text grouping, deterministic Python rules are sub-millisecond and predictable; AI is only needed as an optional rewrite step.
- `--dry-run` makes optional API integrations easy to inspect and test offline without credentials.
- Human review time—not script execution time—is the real bottleneck in release-note workflows.

## One thing I would do differently next time
<!-- Draft written from real work; edit in your own words before submitting -->
Normalize Conventional Commit scopes like `feat(auth):` so scoped commits map into `Features` instead of `Other`.

## Checklist
- [x] `changelog_agent.py` updated with `--since`, `--output`, `--dry-run`, and `REVIEW REQUIRED` banner
- [x] 4 pytest tests passing (`docs/output.txt`)
- [x] `CHANGELOG_DRAFT.md` generated from `sample_git_log.txt`
- [x] 5-run `time.perf_counter()` benchmark recorded (`0.0076 ms` median)
- [ ] Manual baseline timing filled in `LIMITS_AND_TIME_SAVED.md` — **PENDING (needs human)**
