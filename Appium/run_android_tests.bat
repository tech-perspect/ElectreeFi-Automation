@echo off
title Run Android Tests - ElectreeFi
echo ========================================================
echo             Running Android Appium Tests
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

call venv\Scripts\activate.bat

echo Checking for connected Android devices...
adb devices
echo --------------------------------------------------------

echo Running pytest for Android suite...
pytest tests/android -v -s

echo --------------------------------------------------------
echo Generating Silicon Valley Executive HTML Report...
python generate_executive_report.py

echo --------------------------------------------------------
echo Test execution complete.
echo Report available at: reports\report.html
pause
