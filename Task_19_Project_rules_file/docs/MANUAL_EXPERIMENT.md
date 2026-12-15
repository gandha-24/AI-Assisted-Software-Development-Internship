# Manual Experiment Guide (True Two-Chat Control)

Because IDE rules files placed inside a subfolder (like `Task_19_Project_rules_file/AGENTS.md`) may **not** be auto-loaded by Antigravity unless `AGENTS.md` sits at the **workspace root**, repeat this experiment manually using two separate workspaces:

1. **Workspace 1 (No Rules):** Copy `sample_project/` into a temporary folder with **no** `AGENTS.md` at its root. Open a fresh Antigravity chat and ask it to add `tags.py`, `exporter.py`, and `search.py`.
2. **Workspace 2 (With Rules):** Copy `sample_project/` AND `AGENTS.md` into a second temporary folder (placing `AGENTS.md` at the workspace root). Open a fresh Antigravity chat and give the exact same prompt.
3. Run `python check_compliance.py <output_folder>` on both workspaces and fill in the table below:

| Metric | Workspace 1 (No `AGENTS.md`) | Workspace 2 (`AGENTS.md` at root) |
| :--- | :--- | :--- |
| Average compliance score (?/8) | PENDING (needs human) | PENDING (needs human) |
| Type hints present? | PENDING (needs human) | PENDING (needs human) |
| Docstrings present? | PENDING (needs human) | PENDING (needs human) |
| `logging` instead of `print()`? | PENDING (needs human) | PENDING (needs human) |
| Matching `test_*.py` created? | PENDING (needs human) | PENDING (needs human) |
