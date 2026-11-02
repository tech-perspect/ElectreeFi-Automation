# PowerShell Test Runner for Robot Framework
#   .\run_tests.ps1                                  # ElectreeFi: login + charging station
#   .\run_tests.ps1 -Client chargein -Suite all      # every Charge_IN suite
#   .\run_tests.ps1 -Client vida -Suite login_tests.robot -Headless true
# Clients are defined in config\clients.py; each one's tests live in tests\<client>\.
param (
    [string]$Client = "electreefi",
    [string]$Suite = "login_tests.robot,charging_station_creation_test.robot",
    [string]$Browser = "chrome",
    [string]$Headless = "false",
    [string]$Tags = "",
    [string]$Env = "Staging",
    [string]$Trigger = "Manual"
)

$PSScriptRoot = Split-Path -Parent -Path $MyInvocation.MyCommand.Definition
Set-Location $PSScriptRoot

$RobotExe = Join-Path $PSScriptRoot "venv\Scripts\robot.exe"

if (-not (Test-Path $RobotExe)) {
    Write-Error "[ERROR] Robot executable not found at $RobotExe"
    exit 1
}

$Client = $Client.ToLower()
$ClientTests = Join-Path $PSScriptRoot "tests\$Client"
if (-not (Test-Path $ClientTests)) {
    Write-Error "[ERROR] No tests for client '$Client' (expected $ClientTests)"
    exit 1
}

$OutputDir = Join-Path $PSScriptRoot "results\$Client"
if (-not (Test-Path $OutputDir)) {
    New-Item -ItemType Directory -Path $OutputDir -Force | Out-Null
}

$Arguments = @(
    "--outputdir", $OutputDir,
    "--variable", "CLIENT:$Client",
    "--variable", "BROWSER:$Browser",
    "--variable", "HEADLESS:$Headless",
    "--variable", "RUN_ENV:$Env"
)

# Capture every failed test as a local bug (D:\ElectreeFi\Bugs)
$BugListener = Join-Path $PSScriptRoot "bug_logger\BugListener.py"
if (Test-Path $BugListener) {
    $Arguments += @("--listener", $BugListener)
}

if ($Tags -ne "") {
    $Arguments += @("--include", $Tags)
}

# Suite names are file names inside tests\<client>\ (comma-separated), or "all"
$SuiteList = @()
if ($Suite -eq "all") {
    $SuiteList = @($ClientTests)
} else {
    $Suite.Split(",") | ForEach-Object {
        $trimmed = $_.Trim()
        if ($trimmed -ne "") {
            $SuiteList += Join-Path $ClientTests (Split-Path $trimmed -Leaf)
        }
    }
}

$Arguments += $SuiteList

Write-Host "========================================================" -ForegroundColor Cyan
Write-Host "   Starting Robot Framework Execution" -ForegroundColor Cyan
Write-Host "   Client:  $Client | Browser: $Browser | Headless: $Headless" -ForegroundColor Cyan
Write-Host "   Suites:  $($SuiteList -join ', ')" -ForegroundColor Cyan
Write-Host "========================================================" -ForegroundColor Cyan

& $RobotExe @Arguments

$ExitCode = $LASTEXITCODE

# Generate Advanced Multi-Module Executive Report
$PythonExe = Join-Path $PSScriptRoot "venv\Scripts\python.exe"
$GenScript = Join-Path $PSScriptRoot "generate_report.py"
if (Test-Path $GenScript) {
    Write-Host "Generating Multi-Module Executive Report (Client: $Client, Env: $Env, Trigger: $Trigger)..." -ForegroundColor Yellow
    & $PythonExe $GenScript --env $Env --trigger $Trigger --client $Client `
        --xml (Join-Path $OutputDir "output.xml") --output (Join-Path $OutputDir "Executive_Report.html")
}

Write-Host "========================================================" -ForegroundColor Cyan
Write-Host "Execution finished with exit code: $ExitCode"
Write-Host "Standard Report:  $OutputDir\report.html" -ForegroundColor Green
Write-Host "Standard Log:     $OutputDir\log.html" -ForegroundColor Green
Write-Host "Executive Report: $OutputDir\Executive_Report.html" -ForegroundColor Magenta
Write-Host "========================================================" -ForegroundColor Cyan

exit $ExitCode
