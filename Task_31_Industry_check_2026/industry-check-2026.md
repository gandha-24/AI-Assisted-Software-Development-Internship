# Industry Check 2026

All 5 postings below were verified on 2026-12-16 from public Greenhouse job boards (`boards-api.greenhouse.io`) and posted/updated within the last 30 days (`>= 2026-11-16`). Evidence notes are saved in [`docs/postings/`](./docs/postings/).

## 1. Five Verified India AI / Software Engineering Roles

| Company | Role | City | Experience | Top Skills | Posted | Accessed | Real URL |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Rubrik | Senior AI Engineer - Enterprise Agentic Systems | Bengaluru, India | 8+ yrs SWE (1–2 yrs AI agents) | Python, FastAPI, Flask, React, JavaScript, SQL, Docker, AWS, RAG, LLM, AI Agents, Claude, Git, CI/CD | 2026-12-14 | 2026-12-16 | https://www.rubrik.com/company/careers/departments/job.8318044?gh_jid=8318044 |
| Smartsheet | Sr AI Automation Engineer (Hybrid) | Bangalore, INDIA | 5+ years | Python, TypeScript, JavaScript, AWS, RAG, AI Agents | 2026-12-16 | 2026-12-16 | https://job-boards.greenhouse.io/smartsheet/jobs/8484392 |
| Databricks | AI Engineer, AI FDE | Bengaluru, India | Not specified | AWS, GCP, Azure, RAG, LLM, LangChain, MLOps | 2026-12-14 | 2026-12-16 | https://databricks.com/company/careers/open-positions/job?gh_jid=8878948002 |
| GitLab | Enterprise Applications Developer, Enterprise AI | Bangalore, India | Not specified | SQL, CI/CD, AI Workflows, DevSecOps | 2026-12-01 | 2026-12-16 | https://job-boards.greenhouse.io/gitlab/jobs/8940982002 |
| MongoDB | Staff Forward Deployed AI Engineer | Bengaluru | 10+ years | Python, SQL, AWS, Azure, Microservices, MongoDB, Generative AI | 2026-12-08 | 2026-12-16 | https://www.mongodb.com/careers/job/?gh_jid=8304154 |

## 2. Top 10 Skills (`rank.py`) vs Tasks 1–32 (Grep Evidence)

| Rank | Skill | Count | Used in Tasks 1–32? | Repo Grep Evidence |
| :---: | :--- | :---: | :---: | :--- |
| 1 | AWS | 4/5 | No (gap) | `0` code/infra hits (only prose mention in `Task_11_Security_review_of_AI_code/README.md`) |
| 2 | Python | 3/5 | Yes | `Task_20_Learn_a_new_framework_fast/app/main.py`, `Task_24_Legacy_code_modernisation/modern/inventory_report.py`, `Task_30_Capstone_AI_assisted_product/app/__init__.py` |
| 3 | SQL | 3/5 | Yes | `Task_15_AI_for_SQL/README.md`, `Task 7/TASK 7 CODING PROMPT GUIDE.md`, `Task_30_Capstone_AI_assisted_product/app/db.py` |
| 4 | RAG | 3/5 | No (gap) | `0` word-boundary matches across Tasks 1–32 |
| 5 | JavaScript | 2/5 | Yes | `Task 7/TASK 7 CODING PROMPT GUIDE.md`, `Task_32_Client_problem_Pharmacy_expiry/client-pharmacy-expiry/app/index.html` |
| 6 | LLM | 2/5 | No (gap) | `0` implementation matches (only candidate note in `Task_27_Contribute_to_open_source_with_AI/CANDIDATE_ISSUES.md`) |
| 7 | AI Agents | 2/5 | No (gap) | `0` word-boundary matches across Tasks 1–32 |
| 8 | CI/CD | 2/5 | No (gap) | `0` word-boundary matches across Tasks 1–32 |
| 9 | Azure | 2/5 | No (gap) | `0` word-boundary matches across Tasks 1–32 |
| 10 | FastAPI | 1/5 | Yes | `Task_20_Learn_a_new_framework_fast/app/main.py`, `Task 7/TASK 7 PROMPT EXAMPLES.md` |

## 3. New Tool Trial — Playwright End-to-End Tests (`trial_playwright/`)
- Built and executed `trial_playwright/test_pharmacy_board.py` against Task 32's pharmacy board (`1 passed in 0.73s`), capturing desktop and mobile screenshots in `trial_playwright/screenshots/`.

## 4. What I Will Learn Next and Why
1. **Cloud deployment on AWS/Azure (`AWS` 4/5, `Azure` 2/5):** Our internship built local Flask/FastAPI apps, so deploying real services to AWS/Azure closes the biggest market gap.
2. **RAG & AI Agent workflows (`RAG` 3/5, `AI Agents` 2/5):** Combining our Python/FastAPI/SQL skills with retrieval-augmented generation and tool-calling agents matches active Bengaluru AI roles.
3. **CI/CD automation (`CI/CD` 2/5):** Automating `pytest` and Playwright checks in GitHub Actions turns local test suites into production-ready pipelines.
