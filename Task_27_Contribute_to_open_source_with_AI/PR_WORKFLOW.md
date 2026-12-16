# Open-Source PR Workflow

## 1. Fork, Clone, and Branch
```powershell
# Fork the repo on GitHub first, then:
git clone https://github.com/<your-username>/<repo>.git
cd <repo>
git remote add upstream https://github.com/<org>/<repo>.git
git checkout -b fix/issue-<number>
```

## 2. Reproduce, Implement, and Test
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -e ".[dev]"   # or project's CONTRIBUTING instructions
pytest -v
```

## 3. Commit, Push, and Open PR
```powershell
git add <changed-files>
git commit -m "Fix #<number>: <short imperative summary>"
git push -u origin fix/issue-<number>
```
Open the Pull Request on GitHub against `upstream/main`.

## 4. PR Description Template
```markdown
## Summary
Fixes #<issue-number>. <1-2 sentences explaining the change.>

## Testing
- Ran `<test command>` locally (`<X passed>`).

## AI-Use Disclosure
AI-assisted: <describe what AI drafted and what I reviewed, modified, and tested by hand>.
```
