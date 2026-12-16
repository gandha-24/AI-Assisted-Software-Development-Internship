Done = 3 real open-source `good first issue` candidates are researched with AI policies checked, and a complete PR workflow and disclosure template are ready.
Result = 3 real MIT-licensed candidates verified via GitHub API (`CANDIDATE_ISSUES.md`), `PR_WORKFLOW.md` ready; real PR submission in `PR_LINK.md` is PENDING (needs human).

## What this does
- Lists 3 real open `good first issue` candidates (`pytest-dev/pytest#14853`, `chaoss/8Knot#1000`, `initial-d/ml-quant-trading#7`) with verified licences and AI-policy checks.
- Documents exact fork/branch/test/PR commands and an AI-disclosure PR template in [`PR_WORKFLOW.md`](./PR_WORKFLOW.md).

## How to run or read it
Read [`CANDIDATE_ISSUES.md`](./CANDIDATE_ISSUES.md) and follow [`PR_WORKFLOW.md`](./PR_WORKFLOW.md).

## Output evidence
Verified GitHub API candidate lookup and `pytest-dev/pytest` `CONTRIBUTING.rst` policy check are saved in [`docs/output.txt`](./docs/output.txt).

## Human step (exact instructions)
1. Pick one issue from `CANDIDATE_ISSUES.md` (recommended: `pytest-dev/pytest#14853`).
2. Follow `PR_WORKFLOW.md` to fork, branch, fix, run tests locally, and open a real GitHub PR with the AI-use disclosure line.
3. Paste the real PR URL and status into `PR_LINK.md`.
4. Complete the `"After My PR"` section in `LEARNINGS.md` once a maintainer reviews it.

## How I used AI
<!-- Draft written from real work; edit in your own words before submitting -->
- The Antigravity AI agent queried GitHub's public API to locate 3 real open `good first issue` items in MIT-licensed repositories and inspected their `CONTRIBUTING` files for AI policies.
- No PR link was invented; `PR_LINK.md` remains `PENDING (needs human)`.

## Key decisions
<!-- Draft written from real work; edit in your own words before submitting -->
1. **Verify issues and licences directly via `api.github.com`:**
   - *Alternative:* List popular repos from memory without checking whether `good first issue` items are currently open.
   - *Trade-off:* Live API checks guarantee every issue URL is real and open right now.
2. **Recommend `pytest-dev/pytest#14853` as the primary candidate:**
   - *Alternative:* Pick a repo with no explicit AI policy.
   - *Trade-off:* `pytest` has a clear, welcoming `AI/LLM-Assisted Contributions Policy` in `CONTRIBUTING.rst` (lines 187–239), removing ambiguity about disclosure.

## What I learned
<!-- Draft written from real work; edit in your own words before submitting -->
- Open-source maintainers don't ban AI tools—they ban unreviewed AI spam that shifts review burden onto volunteers.
- Always check both `CONTRIBUTING.md`/`.rst` and repo root files like `AGENTS.md` or `GOVERNANCE.md` for project rules.

## One thing I would do differently next time
<!-- Draft written from real work; edit in your own words before submitting -->
Check recent comments on the candidate issue before starting work to confirm nobody else has already opened a draft PR.

## Checklist
- [x] 3 real `good first issue` candidates verified (`CANDIDATE_ISSUES.md`, `docs/output.txt`)
- [x] `PR_WORKFLOW.md` and `CONTRIBUTION_PLAN.md` completed
- [ ] Real PR opened and pasted into `PR_LINK.md` — **PENDING (needs human)**
- [ ] Post-PR reflection added to `LEARNINGS.md` — **PENDING (needs human)**
