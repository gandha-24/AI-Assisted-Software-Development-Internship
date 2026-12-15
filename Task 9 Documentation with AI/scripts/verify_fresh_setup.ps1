$ErrorActionPreference = "Stop"

$repoRoot = Split-Path -Parent $PSScriptRoot
$tempDir = Join-Path $env:TEMP ("bookshelf_verify_" + (Get-Random))

Write-Output "Cloning repository into: $tempDir"
git clone $repoRoot $tempDir | Out-Null

$proc = $null
try {
    Set-Location $tempDir
    Write-Output "Creating fresh virtual environment..."
    python -m venv .venv
    & ".\.venv\Scripts\python.exe" -m pip install -r requirements.txt -q

    Write-Output "Running pytest suite..."
    & ".\.venv\Scripts\pytest.exe" -v
    if ($LASTEXITCODE -ne 0) {
        throw "pytest failed in fresh clone"
    }

    Write-Output "Starting Flask server on http://127.0.0.1:5000..."
    $proc = Start-Process -FilePath (Join-Path $tempDir ".venv\Scripts\python.exe") -ArgumentList "run.py" -WorkingDirectory $tempDir -PassThru -WindowStyle Hidden
    Start-Sleep -Seconds 2

    Write-Output "Calling GET /books..."
    $response = Invoke-RestMethod -Uri "http://127.0.0.1:5000/books" -Method Get
    $response | ConvertTo-Json -Depth 4
    Write-Output "Fresh setup verification PASSED."
}
finally {
    if ($null -ne $proc -and -not $proc.HasExited) {
        Stop-Process -Id $proc.Id -Force -ErrorAction SilentlyContinue
    }
    Set-Location $repoRoot
    if (Test-Path $tempDir) {
        Remove-Item -Recurse -Force $tempDir
    }
}
