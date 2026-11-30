@echo off
title Complete E2E Workflow - Onboard + OCPP Handshake + Map Toggle
color 0B
echo =========================================================================
echo       ⚡ ELECTREEFI COMPLETE E2E WORKFLOW (STEPS 1 - 3)
echo =========================================================================
echo  * Step 1: Onboard New Station, Charger, Connectors & Publish Price
echo  * Step 2: OCPP 1.6-J Simulator Online Handshake
echo  * Step 3: CMS Web Toggle 'Show Station on Map'
echo =========================================================================
echo.
echo [NOTE] When Chrome opens in Step 1, tick the reCAPTCHA on the login page.
echo.

cd /d "D:\ElectreeFi"
"D:\ElectreeFi\appium\venv\Scripts\python.exe" "D:\ElectreeFi\run_e2e_charger_flow.py" --step 0
echo.
pause
