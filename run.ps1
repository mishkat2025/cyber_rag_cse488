# Starts CyberRAG on Windows:  powershell -ExecutionPolicy Bypass -File run.ps1
#   -Build       build the web page again first (after changing frontend\src)
#   -Port 8001   use another port
#   -NoBrowser   do not open the page
param([switch]$Build, [int]$Port = 8000, [switch]$NoBrowser)
$ErrorActionPreference = "Stop"
Set-Location -LiteralPath $PSScriptRoot

$python = Join-Path $PSScriptRoot ".venv\Scripts\python.exe"
if (-not (Test-Path -LiteralPath $python)) {
    Write-Host "The Python environment (.venv) is missing. Follow 'First time' in README.md."
    exit 1
}
if (Get-NetTCPConnection -State Listen -LocalPort $Port -ErrorAction SilentlyContinue) {
    Write-Host "Port $Port is already in use. Is CyberRAG already running? Otherwise use another port:`n  powershell -ExecutionPolicy Bypass -File run.ps1 -Port 8001"
    exit 1
}
if ($Build -or -not (Test-Path -LiteralPath "frontend\dist\index.html")) {
    if (-not (Get-Command npm -ErrorAction SilentlyContinue)) {
        Write-Host "The web page must be built first, which needs Node.js: https://nodejs.org"
        exit 1
    }
    Push-Location frontend
    if (-not (Test-Path -LiteralPath "node_modules")) {
        npm.cmd ci
        if ($LASTEXITCODE) { Pop-Location; exit 1 }
    }
    npm.cmd run build
    if ($LASTEXITCODE) { Pop-Location; exit 1 }
    Pop-Location
}

$url = "http://127.0.0.1:$Port"
if (-not $NoBrowser) {
    # Waits in the background until the app answers, then opens the page
    $null = Start-Job -ArgumentList $url -ScriptBlock {
        param($url)
        foreach ($i in 1..120) {
            try { $null = Invoke-WebRequest "$url/health" -UseBasicParsing -TimeoutSec 10; Start-Process $url; break }
            catch { Start-Sleep -Seconds 1 }
        }
    }
}
Write-Host "Starting CyberRAG at $url (about 30 seconds). Press Ctrl+C to stop."
& $python -m uvicorn backend.main:app --host 127.0.0.1 --port $Port
