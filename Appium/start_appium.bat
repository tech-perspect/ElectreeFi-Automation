@echo off
title Appium Server - ElectreeFi
echo ========================================================
echo               Starting Appium Server
echo ========================================================

set "JAVA_HOME=C:\Program Files\Java\jdk-21.0.11"
set "ANDROID_HOME=D:\Android\Sdk"
set "ANDROID_SDK_ROOT=D:\Android\Sdk"
set "PATH=%JAVA_HOME%\bin;%ANDROID_HOME%\platform-tools;%ANDROID_HOME%\cmdline-tools\latest\bin;%ANDROID_HOME%\emulator;C:\Program Files\nodejs;%APPDATA%\npm;%PATH%"

echo JAVA_HOME: %JAVA_HOME%
echo ANDROID_HOME: %ANDROID_HOME%
echo Appium URL: http://127.0.0.1:4723
echo --------------------------------------------------------

appium server --address 127.0.0.1 --port 4723 --use-drivers uiautomator2
pause
