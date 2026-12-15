Done means `todo_cli` has its search and priority feature built on `feature/search-and-priority` with human-edited commits and PR notes, merged into `main` with `--no-ff`, and backed by a personal responsibility statement.

## What this does

`todo_cli` is a JSON-backed Python command-line todo manager supporting `add` (with `--priority low|medium|high`), `list` (with optional `--priority` filter), `search`, `done`, and `delete` commands, plus 7 `pytest` tests.

> **Folder Naming Note:** Followed the existing `Task 3`–`Task 7` and `Task 8`–`Task 11` folder naming pattern (`Task 12 Git workflow with AI`).

## How to run it

From a fresh clone in Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest -v
python -m todo_cli.cli add "Study Git branching" --priority high
python -m todo_cli.cli add "Organize notes" --priority low
python -m todo_cli.cli list --priority high
python -m todo_cli.cli search "branching"
```

## Screenshot

Real terminal output from running `pytest -v` and sample `todo_cli` commands is saved in [`docs/output.txt`](./docs/output.txt), and the merged branch history is saved in [`docs/git_graph.txt`](./docs/git_graph.txt).

## Workflow & Governance Documents

- **AI Commit Message Review:** [`docs/ai_commit_drafts.md`](./docs/ai_commit_drafts.md)
- **Pull Request Template:** [`.github/pull_request_template.md`](./.github/pull_request_template.md)
- **Pull Request Description:** [`PULL_REQUEST.md`](./PULL_REQUEST.md)
- **Merged Git Graph:** [`docs/git_graph.txt`](./docs/git_graph.txt)
- **Responsibility Statement:** [`RESPONSIBILITY.md`](./RESPONSIBILITY.md)

## How I used AI

- AI generated initial boilerplate for `todo_cli/cli.py`, suggested draft commit messages and an over-broad PR summary, and helped draft unit tests.
- I edited every commit message to follow conventional style and match the exact changed files (`docs/ai_commit_drafts.md`), corrected inaccurate claims in the AI PR draft (`PULL_REQUEST.md`), ran `pytest -v` before every commit, and merged the feature branch using `git merge --no-ff`.

## What I learned

<!-- Edit in your own words before submitting -->

- AI-drafted commit messages often say things like "update everything and add sorting" even when the diff only touches one option and adds no sorting.
- Keeping commits small on a feature branch (`feature/search-and-priority`) makes each diff easy to inspect before merging.
- Running `pytest -v` before every commit catches regressions right away instead of at merge time.
- Using `git merge --no-ff` preserves clear branch history in `git log --graph`, making it obvious which commits belonged to the feature.
- No matter how much AI helps write code or PR text, the developer who merges the branch owns every line in `main`.

## Done Checklist

- [x] `todo_cli` (`add`, `list`, `done`, `delete`, `--priority`, `search`) implemented with JSON storage and 7 passing `pytest` tests
- [x] Feature built on `feature/search-and-priority` in 6 small commits with tests run before every commit
- [x] [`docs/ai_commit_drafts.md`](./docs/ai_commit_drafts.md) compares AI drafts vs. final conventional commit messages
- [x] [`.github/pull_request_template.md`](./.github/pull_request_template.md) and [`PULL_REQUEST.md`](./PULL_REQUEST.md) created with AI draft vs. final comparison
- [x] Merged into `main` with `git merge --no-ff` and graph saved to [`docs/git_graph.txt`](./docs/git_graph.txt)
- [x] [`RESPONSIBILITY.md`](./RESPONSIBILITY.md) written (250–350 words)
- [x] Fresh-clone setup and test verification passed
