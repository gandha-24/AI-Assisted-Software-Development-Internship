# How to Complete the Human & Classmate Reviews

Because an AI cannot act as you or your classmate, the two human review columns are marked **PENDING (needs human)**. Follow these steps to complete them honestly:

1. **Read the PR patches first (do NOT open `docs/GROUND_TRUTH.md` or `reviews/ai_review_pr*.md` yet):**
   - `prs/PR_1_description.md` and `prs/pr1_group_settlement.patch`
   - `prs/PR_2_description.md` and `prs/pr2_sqlite_export.patch`
   - `prs/PR_3_description.md` and `prs/pr3_reporting_cli.patch`
2. **Record your own review** in `reviews/my_review_TEMPLATE.md` (file, line, comment, severity).
3. **Ask a classmate** to review the same three patches independently and record their findings in `reviews/classmate_review_TEMPLATE.md`.
4. **Map findings to ground truth IDs** (`GT-01`..`GT-12`, or `"false_positive"`, or `"nit"`) by comparing against `docs/GROUND_TRUTH.md`:
   - Edit `reviews/findings_me.json` and `reviews/findings_classmate.json` using the same schema as `reviews/findings_ai.json`:
     ```json
     [
       {"pr": 1, "ground_truth_id": "GT-01"},
       {"pr": 2, "ground_truth_id": "false_positive"}
     ]
     ```
5. **Re-run the comparison script and tests:**
   ```powershell
   .\.venv\Scripts\python.exe -m pytest -v
   .\.venv\Scripts\python.exe compare.py
   ```
6. **Update `docs/COMPARISON.md` and `README.md`** with your real numbers and replace the `PENDING (needs human)` markers.
