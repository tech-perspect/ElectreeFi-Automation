# PowerShell Test Runner for Android
$ErrorActionPreference = "Continue"

Set-Location $PSScriptRoot

$env:JAVA_HOME = "C:\Program Files\Java\jdk-21.0.11"
$env:ANDROID_HOME = "D:\Android\Sdk"
$env:ANDROID_SDK_ROOT = "D:\Android\Sdk"
$env:Path = "$env:JAVA_HOME\bin;$env:ANDROID_HOME\platform-tools;$env:ANDROID_HOME\cmdline-tools\latest\bin;$env:ANDROID_HOME\emulator;C:\Program Files\nodejs;$env:APPDATA\npm;$env:Path"

Write-Host "========================================================" -ForegroundColor Cyan
Write-Host "        ElectreeFi - Android Appium Test Runner        " -ForegroundColor Cyan
Write-Host "========================================================" -ForegroundColor Cyan

Write-Host "Checking connected Android devices:" -ForegroundColor Yellow
adb devices

Write-Host "`nRunning Pytest test suites..." -ForegroundColor Yellow
& "$PSScriptRoot\venv\Scripts\pytest.exe" "$PSScriptRoot\tests\android" -v -s

Write-Host "`nCompiling Executive HTML Observability Report..." -ForegroundColor Cyan
& "$PSScriptRoot\venv\Scripts\python.exe" "$PSScriptRoot\generate_executive_report.py"

Write-Host "`nTests completed. Open Report at: $PSScriptRoot\reports\report.html" -ForegroundColor Green
