@echo off
title ElectreeFi Unified Test Cockpit v3.0 (Port 5050)
echo =========================================================================
echo       ⚡ ELECTREEFI UNIFIED TEST COCKPIT v3.0 (ORCHESTRATOR)
echo =========================================================================
echo  🌐 Web Automation (Robot Framework / CMS)
echo  📱 Mobile Automation (Appium / Charge_IN Android)
echo  🔄 E2E Workflows (Cross-Platform Pipeline)
echo  🐞 Defect Cockpit (SharePoint Sync)
echo.
echo  Local Dashboard URL: http://127.0.0.1:5050
echo =========================================================================
echo.

cd /d "%~dp0"
if exist "%~dp0Appium\venv\Scripts\python.exe" (
    "%~dp0Appium\venv\Scripts\python.exe" "%~dp0Unified_Cockpit\unified_server.py"
) else (
    "D:\ElectreeFi\appium\venv\Scripts\python.exe" "D:\ElectreeFi\unified_cockpit\unified_server.py"
)
pause
