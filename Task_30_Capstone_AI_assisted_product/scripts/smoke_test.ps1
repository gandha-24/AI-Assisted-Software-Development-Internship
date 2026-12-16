param(
    [Parameter(Mandatory=$true)]
    [string]$Url
)

$ErrorActionPreference = "Stop"
$res = Invoke-RestMethod -Uri "$($Url.TrimEnd('/'))/health" -Method Get
if ($res.status -ne "ok") {
    throw "Health check failed: $($res | ConvertTo-Json -Compress)"
}
Write-Host "Smoke test passed: $Url/health -> status=ok"
