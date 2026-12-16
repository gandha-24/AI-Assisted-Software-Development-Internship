# Deployment Guide — Campus Lost and Found

**Deployment status:** not deployed yet (needs human cloud credentials).

## 1. Local Production-Like Run
```powershell
$env:SECRET_KEY = "replace-with-strong-random-hex"
$env:SESSION_COOKIE_SECURE = "false"
.\.venv\Scripts\python.exe -m flask --app wsgi:app run --port 8000
```

## 2. Deploy to Render (or Railway/Docker host)
1. Push this repository to GitHub.
2. In Render, select **New + -> Blueprint** and point to `Task_30_Capstone_AI_assisted_product/render.yaml` (Root Directory: `Task_30_Capstone_AI_assisted_product`).
3. Confirm `SECRET_KEY` is generated and `SESSION_COOKIE_SECURE=true`.
4. Verify the live service:
   ```powershell
   .\scripts\smoke_test.ps1 -Url "https://<your-service>.onrender.com"
   ```
