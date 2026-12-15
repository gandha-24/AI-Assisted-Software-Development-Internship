# Responsibility Statement

When I merge a pull request into `main`, I take full responsibility for every line of code, test, and documentation in that merge, regardless of whether I typed it manually or an AI assistant generated the first draft. AI tools do not have accounts, accountability, or awareness of production consequences; if a bug, broken build, security flaw, or licensing issue reaches `main`, I am the engineer who approved and shipped it.

Before merging any AI-assisted branch, I follow a strict verification routine. First, I read the entire `git diff` line by line instead of trusting a summary. Next, I run the full `pytest` suite and execute the real CLI commands myself to confirm the actual behaviour matches the claim. I inspect edge cases—such as empty inputs, missing fields in older JSON files, and invalid arguments—and check for exposed secrets, unsafe input handling, and unfamiliar third-party dependencies or licences.

If I find that AI output is wrong, misleading, or outside the task scope, I never merge it as-is. I either fix the code myself, tighten my prompt and regenerate only the broken part, or rewrite inaccurate commit messages and pull request notes so the repository history reflects what actually changed.

## Pre-Merge Review Checklist

- [ ] Read every changed line in `git diff main...<branch>`
- [ ] Run the full test suite and real commands locally
- [ ] Verify edge cases and backward compatibility with existing data
- [ ] Check for security flaws, hardcoded secrets, or personal data
- [ ] Verify no copyleft or unknown licensing conflicts were introduced
- [ ] Confirm commit messages and PR description match the actual diff
