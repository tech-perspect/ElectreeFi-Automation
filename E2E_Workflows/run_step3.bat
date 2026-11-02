@echo off
title E2E Step 3 - CMS Web Map Visibility Toggle
color 0E
echo =========================================================================
echo       ⚡ E2E STEP 3: TOGGLE 'SHOW STATION ON MAP' TO ON IN CMS
echo =========================================================================
echo  * Target Platform: CMS Web (Charge_IN)
echo  * Actions: Filter Station Name - Open Edit - Toggle Map Slider - Submit
echo =========================================================================
echo.

cd /d "D:\ElectreeFi"
"D:\ElectreeFi\appium\venv\Scripts\python.exe" "D:\ElectreeFi\run_e2e_charger_flow.py" --step 3
echo.
pause
