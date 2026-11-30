@echo off
title E2E Step 2 - OCPP 1.6 Charger Simulator Handshake
color 0A
echo =========================================================================
echo       ⚡ E2E STEP 2: OCPP 1.6 CHARGER SIMULATOR HANDSHAKE
echo =========================================================================
echo  * Target Simulator: TP.OCPP.Simulator.exe (\\192.168.1.159\sdk)
echo  * Server: wss://ocpp-chargein.m-devsecops.com
echo  * Actions: Disconnect - Set Charger ID - Connect - 6x Boot - 6x Heartbeat
echo =========================================================================
echo.

cd /d "D:\ElectreeFi"
"D:\ElectreeFi\appium\venv\Scripts\python.exe" "D:\ElectreeFi\run_e2e_charger_flow.py" --step 2
echo.
pause
