@echo off
title ElectreeFi Device Agent
cd /d "%~dp0\.."
if not exist "device_agent\.env" (
    echo [ERROR] Appium\device_agent\.env not found. Copy .env.example to .env and set AGENT_TOKEN.
    pause
    exit /b 1
)
if exist "venv\Scripts\python.exe" (
    set "PY=venv\Scripts\python.exe"
) else (
    set "PY=python"
)
echo Starting Appium server in a separate window...
start "Appium Server" cmd /k appium --address 127.0.0.1 --port 4723 --relaxed-security
timeout /t 5 /nobreak >nul
echo Starting Device Agent...
"%PY%" device_agent\agent.py
pause
