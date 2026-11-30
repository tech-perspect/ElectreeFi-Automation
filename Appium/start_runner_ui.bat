@echo off
title ElectreeFi Android Test Runner UI
echo ========================================================
echo        Starting ElectreeFi Android Test Runner UI
echo ========================================================

cd /d "%~dp0"

set "JAVA_HOME=C:\Program Files\Java\jdk-21.0.11"
set "ANDROID_HOME=D:\Android\Sdk"
set "ANDROID_SDK_ROOT=D:\Android\Sdk"
set "PATH=%JAVA_HOME%\bin;%ANDROID_HOME%\platform-tools;%ANDROID_HOME%\cmdline-tools\latest\bin;%ANDROID_HOME%\emulator;C:\Program Files\nodejs;%APPDATA%\npm;%PATH%"

if not exist "venv\Scripts\activate.bat" (
    echo [ERROR] Virtual environment not found at venv!
    pause
    exit /b 1
)

echo.
echo [1/3] Checking connected Android devices via ADB...
adb devices
echo.

echo [2/3] Starting Runner Web Server on http://127.0.0.1:5050 ...
echo Opening browser in 3 seconds...
start "" http://127.0.0.1:5050

echo.
echo [3/3] Running Python Server (Keep this window open while testing)...
venv\Scripts\python.exe runner_app.py

pause
