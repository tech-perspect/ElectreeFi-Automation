@echo off
title E2E Step 1 - CMS Charger Onboarding (Interactive Chrome)
color 0B
echo =========================================================================
echo       ⚡ E2E STEP 1: ONBOARD NEW CHARGER FROM CMS (CHARGE_IN)
echo =========================================================================
echo  * Browser: VISIBLE Chrome Window
echo  * City: Gurgaon (DLF Cyber City, Sector 24)
echo  * Coordinates: 28.49062385, 77.08883492 (8 decimal places)
echo.
echo  [NOTE] When the login page opens, tick the reCAPTCHA box during
echo         the 30-second wait window.
echo =========================================================================
echo.

cd /d "D:\ElectreeFi"
"D:\ElectreeFi\appium\venv\Scripts\python.exe" "D:\ElectreeFi\run_e2e_charger_flow.py" --step 1
echo.
pause
