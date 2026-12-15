# Deployment Guide — Study Planner

**Status:** **PENDING (needs human)** — deployment credentials and a live hosting account are not available in this local environment.

## Local Production-Like Run
```powershell
$env:SECRET_KEY = "generate-a-long-random-hex-key"
$env:SESSION_COOKIE_SECURE = "false"
.\.venv\Scripts\python.exe -m flask --app wsgi:app run --port 8000
```
*(On Linux/Docker, `gunicorn --bind 0.0.0.0:8000 wsgi:app` is used via `Dockerfile` / `Procfile`.)*

## Deploying to Render
1. Push the repository to GitHub.
2. In Render, choose **New + -> Blueprint** and point to `Task_23_Ship_an_app_with_AI_help/render.yaml` (or set Root Directory to `Task_23_Ship_an_app_with_AI_help`).
3. Verify `SECRET_KEY` is generated and `SESSION_COOKIE_SECURE=true`.
4. After deploy, run `.\scripts\smoke_test.ps1 -BaseUrl "https://<your-app>.onrender.com"`.
