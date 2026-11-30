# ElectreeFi Playwright Automation Cockpit Launcher (Port 8080)
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $ScriptDir

Write-Host "========================================================" -ForegroundColor Cyan
Write-Host "    ⚡ ElectreeFi Playwright Automation Cockpit ⚡" -ForegroundColor Yellow
Write-Host "            Engine: Python + Playwright" -ForegroundColor Green
Write-Host "========================================================" -ForegroundColor Cyan
Write-Host ""

$PythonExe = Join-Path $ScriptDir "venv\Scripts\python.exe"

if (-not (Test-Path $PythonExe)) {
    Write-Host "[ERROR] Python virtual environment not found at $PythonExe" -ForegroundColor Red
    pause
    exit 1
}

$env:RUNNER_PORT = "8080"
Write-Host "Starting Playwright Web Runner Server on http://127.0.0.1:8080 ..." -ForegroundColor Green
Start-Process "http://127.0.0.1:8080"

Write-Host ""
Write-Host "========================================================" -ForegroundColor Cyan
Write-Host "Web Runner UI active at: http://127.0.0.1:8080" -ForegroundColor Yellow
Write-Host "Press Ctrl+C to stop the server." -ForegroundColor Gray
Write-Host "========================================================" -ForegroundColor Cyan
Write-Host ""

& $PythonExe "runner\server.py"
