@echo off
setlocal
cd /d "%~dp0"

echo ========================================================
echo     ⚡ ElectreeFi Playwright Automation Cockpit ⚡
echo             Engine: Python + Playwright
echo ========================================================
echo.

set PYTHON_EXE=venv\Scripts\python.exe

if not exist "%PYTHON_EXE%" (
    echo [ERROR] Python virtual environment not found at %PYTHON_EXE%
    echo Please make sure the virtual environment exists in venv\
    pause
    exit /b 1
)

echo Starting Playwright Automation Runner Server on http://127.0.0.1:8080 ...
echo Opening web browser...
start http://127.0.0.1:8080

echo.
echo ========================================================
echo Web Runner UI active at: http://127.0.0.1:8080
echo Press Ctrl+C in this window to stop the server.
echo ========================================================
echo.

set RUNNER_PORT=8080
"%PYTHON_EXE%" runner\server.py

pause
