@echo off
setlocal
cd /d "%~dp0"

echo ========================================================
echo   Mahindra ChargeIN - Support Ticket Web Automation
echo ========================================================

:: Detect Python or Pytest in local venv or Playwright venv
if exist "venv\Scripts\pytest.exe" (
    set "PYTEST_BIN=venv\Scripts\pytest.exe"
) else if exist "D:\Playwright_automation\venv\Scripts\pytest.exe" (
    set "PYTEST_BIN=D:\Playwright_automation\venv\Scripts\pytest.exe"
) else (
    set "PYTEST_BIN=pytest"
)

echo Using Pytest: %PYTEST_BIN%
echo.

:: Run tests with visible browser by default
"%PYTEST_BIN%" --visible %*

echo.
echo ========================================================
echo Test execution completed.
echo Report generated at: reports\support_ticket_report.html
echo ========================================================
pause
