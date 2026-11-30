# PowerShell Runner for Mahindra ChargeIN Support Ticket Web Automation
param (
    [switch]$Visible = $true,
    [switch]$Headless = $false,
    [string]$Marker = "",
    [string]$TestFile = ""
)

$ErrorActionPreference = "Stop"
Set-Location -Path $PSScriptRoot

Write-Host "========================================================" -ForegroundColor Cyan
Write-Host "  Mahindra ChargeIN - Support Ticket Web Automation     " -ForegroundColor Cyan
Write-Host "========================================================" -ForegroundColor Cyan

# Locate Pytest executable
$pytestBin = $null
if (Test-Path ".\venv\Scripts\pytest.exe") {
    $pytestBin = ".\venv\Scripts\pytest.exe"
} elseif (Test-Path "D:\Playwright_automation\venv\Scripts\pytest.exe") {
    $pytestBin = "D:\Playwright_automation\venv\Scripts\pytest.exe"
} else {
    $pytestBin = (Get-Command pytest -ErrorAction SilentlyContinue).Source
}

if (-not $pytestBin) {
    Write-Error "Could not locate pytest.exe in .\venv, D:\Playwright_automation\venv, or PATH."
    exit 1
}

Write-Host "Using Pytest: $pytestBin" -ForegroundColor Gray

# Build Arguments
$argsList = @("-v", "--tb=short")
if ($Headless) {
    $argsList += "--headless"
} else {
    $argsList += "--visible"
}

if ($Marker) {
    $argsList += "-m", $Marker
}

if ($TestFile) {
    $argsList += $TestFile
} else {
    $argsList += "tests"
}

Write-Host "Executing: $pytestBin $($argsList -join ' ')" -ForegroundColor Yellow
& $pytestBin @argsList

Write-Host "`nTest Execution Finished. Report: reports\support_ticket_report.html" -ForegroundColor Green
