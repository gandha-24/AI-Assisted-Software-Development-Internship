param(
    [string]$BaseUrl = "http://127.0.0.1:8000"
)

$ErrorActionPreference = "Stop"
$health = Invoke-RestMethod -Uri "$BaseUrl/health" -Method Get
if ($health.status -ne "ok") {
    throw "Unexpected /health response: $($health | ConvertTo-Json -Compress)"
}
Write-Host "Smoke check passed: $BaseUrl/health -> status=ok"
