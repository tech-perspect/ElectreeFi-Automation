@echo off
title Connect Wireless Android Device - ElectreeFi
echo ========================================================
echo       Connecting Android Device Wirelessly over Wi-Fi
echo ========================================================

set "DEVICE_IP=10.158.56.180"
set "DEVICE_PORT=5555"

echo [1/3] Pinging phone at %DEVICE_IP%...
ping -n 2 %DEVICE_IP% >nul
if %errorlevel% neq 0 (
    echo [WARNING] Cannot reach phone at %DEVICE_IP%!
    echo Please make sure your phone is awake and connected to the office Wi-Fi.
    echo.
    pause
    exit /b 1
)
echo [OK] Phone is reachable.

echo.
echo [2/3] Connecting ADB to %DEVICE_IP%:%DEVICE_PORT%...
adb connect %DEVICE_IP%:%DEVICE_PORT%

echo.
echo [3/3] Connected devices:
adb devices

echo ========================================================
echo Wireless ADB is ready! You can run your Appium tests now.
echo ========================================================
pause
