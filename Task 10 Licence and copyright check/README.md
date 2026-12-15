Done means the repository contains a beginner-friendly guide on open-source licences, attribution, and AI code risks (`GUIDE.md`), a working dependency licence checker (`tools/check_licenses.py`) with passing mocked `pytest` tests, an MIT `LICENSE`, an attribution template, and a real scanned report.

## What this does

This repository combines an educational guide on software licensing and AI-generated code ([`GUIDE.md`](./GUIDE.md)) with a Python CLI tool ([`tools/check_licenses.py`](./tools/check_licenses.py)) that reads `requirements.txt`, inspects installed `importlib.metadata` licences, and flags copyleft (`GPL`, `AGPL`, `LGPL`) or unknown licences.

> **Folder Naming Note:** Followed the existing `Task 3`–`Task 7` folder convention in the repository root (`Task 10`).

## How to run it

From a fresh clone in Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest -v
python tools/check_licenses.py
```

## Screenshot

Real terminal output from running `pytest -v` and `python tools/check_licenses.py` is saved in [`docs/output.txt`](./docs/output.txt), and the generated report is in [`docs/example_report.md`](./docs/example_report.md).

## Key Documents

- **Main Guide (Licences, Copilot Policy & Checklist):** [`GUIDE.md`](./GUIDE.md)
- **Attribution Template:** [`ATTRIBUTION_TEMPLATE.md`](./ATTRIBUTION_TEMPLATE.md)
- **Project Licence:** [`LICENSE`](./LICENSE) (MIT, Copyright 2026 Intern)
- **Sample Output Report:** [`docs/example_report.md`](./docs/example_report.md)

## Self-Quiz (5 Questions with Answers)

1. **Why is AI-generated code not automatically free of licensing rules?**
   - *Answer:* AI models are trained on public repositories governed by open-source licences; if a generated snippet closely matches licensed code, that licence's obligations (such as attribution or copyleft source sharing) can still apply.
2. **What does GitHub Copilot's "Suggestions matching public code: Block" setting do?**
   - *Answer:* It compares proposed completions (with ~150 characters of surrounding context) against public code on GitHub and suppresses suggestions that match or closely resemble public code.
3. **Which licence poses the highest risk for a company's hosted closed-source SaaS API: MIT, Apache-2.0, or AGPL-3.0?**
   - *Answer:* **AGPL-3.0**, because its network-copyleft rules require making the modified source code available even to users interacting over a network.
4. **What must you preserve when reusing an Apache-2.0 library or snippet?**
   - *Answer:* Keep the copyright notice, the Apache-2.0 licence text, any upstream `NOTICE` file contents, and notices marking modified files.
5. **What should you do if an AI suggestion looks copied from a public project whose licence is unknown or GPL?**
   - *Answer:* Reject the suggestion, check any code references/licence, and rewrite the logic cleanly from scratch or use an approved, permissively licensed package instead.

## How I used AI

- AI helped draft `GUIDE.md`, `ATTRIBUTION_TEMPLATE.md`, `tools/check_licenses.py`, and the mocked `pytest` tests.
- I verified GitHub Copilot's "Suggestions matching public code" wording against official GitHub Docs (`https://docs.github.com/en/copilot`), caught and fixed a real regex bug in `tools/check_licenses.py` where `LGPLv3` failed the trailing `\b` word-boundary check during `pytest`, and ran the tool against live installed packages in `.venv`.

## What I learned

<!-- Edit in your own words before submitting -->

- Permissive licences like MIT, BSD-3-Clause, and Apache-2.0 still require keeping copyright and licence notices, not zero attribution.
- Modern Python packages use both `License-Expression` (PEP 639) and `Classifier` fields in `importlib.metadata`, so checking only `License` misses real metadata like Flask's `BSD-3-Clause`.
- A naive `\b(GPL)\b` regex misses strings like `LGPLv3` without a boundary after `LGPL`, which my mocked `pytest` test caught immediately.
- AGPL-3.0 affects network/SaaS services, making it much riskier for closed-source web backends than MIT or Apache-2.0.
- Enabling "Suggestions matching public code: Block" reduces accidental verbatim copies, but human review is still essential.

## Done Checklist

- [x] [`GUIDE.md`](./GUIDE.md) covers public code matching, Copilot Allow/Block settings, 7-licence table, attribution, do-not-use checklist, copied-code procedure, and educational disclaimer
- [x] [`tools/check_licenses.py`](./tools/check_licenses.py) inspects `requirements.txt` via `importlib.metadata` and flags copyleft/unknown licences
- [x] 5 mocked `pytest` tests in [`tests/test_check_licenses.py`](./tests/test_check_licenses.py) pass
- [x] [`LICENSE`](./LICENSE) (MIT, 2026, Intern) and [`ATTRIBUTION_TEMPLATE.md`](./ATTRIBUTION_TEMPLATE.md) added
- [x] [`docs/example_report.md`](./docs/example_report.md) and [`docs/output.txt`](./docs/output.txt) generated from real runs
- [x] README includes a 5-question self-quiz with answers and fresh-clone check passes
