# Limits and Time Saved

## Real Measured Script Runtime (5 runs via `time.perf_counter()`)
- **Runs (ms):** `[0.029, 0.0109, 0.0076, 0.0068, 0.0055]`
- **Median script runtime:** `0.0076 ms` (10 commits in `sample_git_log.txt`)

## Manual Baseline (Human Step)
- **Manual time (minutes):** `____` (PENDING — needs human)
- **How to measure:** Copy `sample_git_log.txt`, start a timer, manually group all 10 lines into `Features`, `Fixes`, `Docs`, and `Other` Markdown sections, stop the timer, and fill in the blank above.
- **Time saved formula:** `Time saved = Manual time (minutes) - (Script runtime + Human review time)`

## Human Review Step
Every generated `CHANGELOG_DRAFT.md` starts with a `REVIEW REQUIRED` banner and 3-item checklist so a human verifies PR intent, removes WIP commits, and sets the release version before publishing.

## Real Limits Observed
- **Non-standard prefixes:** Commits like `chore:` or `refactor:` fall into `Other`, and `feat(auth):` scoped prefixes without normalization would also fall into `Other`.
- **Merge commits & duplicates:** `Merge pull request #...` lines and duplicate commit messages are not collapsed or deduplicated automatically.
- **Malformed lines:** Lines without a space after the SHA are placed verbatim into `Other`.
