@echo off
setlocal
cd /d "%~dp0"

echo ========================================================
echo        Running ElectreeFi Multi-Module Automation Suite
echo ========================================================

if not exist "venv\Scripts\robot.exe" (
    echo [ERROR] Virtual environment not found in %~dp0venv.
    echo Please ensure the venv is set up properly.
    pause
    exit /b 1
)

:: Client from the first argument (electreefi, chargein, vida); default electreefi
set CLIENT=%~1
if "%CLIENT%"=="" set CLIENT=electreefi
set OUT=results\%CLIENT%

:: Create results directory if missing
if not exist "%OUT%" mkdir "%OUT%"

:: Execute Robot tests for both Login and Charging Station
call venv\Scripts\robot.exe --outputdir %OUT% --loglevel INFO --variable CLIENT:%CLIENT% --variable RUN_ENV:Staging --listener "%~dp0bug_logger\BugListener.py" tests\%CLIENT%\login_tests.robot tests\%CLIENT%\charging_station_creation_test.robot

:: Generate Advanced Multi-Module Executive Report
if exist "generate_report.py" (
    echo Generating Multi-Module Executive Report...
    venv\Scripts\python.exe generate_report.py --env Staging --trigger Manual --client %CLIENT% --xml %OUT%\output.xml --output %OUT%\Executive_Report.html
)

echo.
echo ========================================================
echo Test execution complete!
echo Executive Report: %OUT%\Executive_Report.html (Multi-Module)
echo Standard Report:  %OUT%\report.html
echo Standard Log:     %OUT%\log.html
echo ========================================================
pause
