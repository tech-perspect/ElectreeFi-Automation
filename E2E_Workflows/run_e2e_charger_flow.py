"""
ElectreeFi Master Cross-Platform E2E Pipeline Orchestrator
===========================================================
Pipeline: WF-01 - Full-Cycle Charger Onboarding & Live Mobile Verification

Chains:
  Step 1: 🌐 CMS Onboard Charger (Robot Framework)
  Step 2: 🔌 OCPP 1.6-J Online Handshake (Virtual EVSE Simulator)
  Step 3: 🗺️ CMS Map Visibility Toggle (Robot Framework)
  Step 4: 📱 Charge_IN App Live Verification (Appium on OnePlus 11R 5G)
"""

import os
import sys
import json
import time
import argparse
import subprocess
from pathlib import Path

# Setup UTF-8 Output on Windows
if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding='utf-8')
        sys.stderr.reconfigure(encoding='utf-8')
    except Exception:
        pass

ROOT_DIR = Path(r"D:\ElectreeFi")
AUTOMATION_DIR = ROOT_DIR / "automation"
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

# Ensure interactive desktop attachment
try:
    import desktop_helper
except Exception as _ex:
    print(f"[WARN] Could not load desktop_helper: {_ex}")
APPIUM_DIR = ROOT_DIR / "appium"
VENV_ROBOT = str(AUTOMATION_DIR / "venv" / "Scripts" / "robot.exe")
PYTHON_APPIUM = str(APPIUM_DIR / "venv" / "Scripts" / "python.exe")
CONTEXT_FILE = ROOT_DIR / "e2e_context.json"

def log(msg, prefix="[E2E-ORCHESTRATOR]"):
    ts = time.strftime("%H:%M:%S")
    print(f"[{ts}] {prefix} {msg}", flush=True)

def load_context():
    if CONTEXT_FILE.exists():
        try:
            return json.loads(CONTEXT_FILE.read_text(encoding="utf-8"))
        except Exception:
            pass
    return {}

def save_context(data):
    CONTEXT_FILE.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")

# ==============================================================================
# STEP 1: CMS ONBOARD CHARGER (ROBOT FRAMEWORK)
# ==============================================================================
def execute_step_1(client="chargein", headless=False, city=""):
    log("====================================================================")
    log("▶ STARTING STEP 1: Onboard New Charging Station & Charger via Robot Framework")
    log("====================================================================")
    
    test_robot = AUTOMATION_DIR / "tests" / "chargein" / "e2e_onboarding_test.robot"
    out_dir = AUTOMATION_DIR / "results" / "e2e_step1"
    out_dir.mkdir(parents=True, exist_ok=True)

    cmd = [
        VENV_ROBOT,
        "--outputdir", str(out_dir),
        "--console", "verbose",
        "--variable", f"CLIENT:{client}",
        "--variable", f"HEADLESS:{str(headless).lower()}",
        "--variable", f"TARGET_CITY:{city}",
        "--test", "TC*Master End-to-End Onboarding*",
        str(test_robot)
    ]

    log(f"Executing: {' '.join(cmd)}")
    log(f"Browser Visibility: {'HEADLESS (Background)' if headless else 'VISIBLE CHROME WINDOW (Interactive)'}")
    proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf-8", errors="replace", cwd=str(AUTOMATION_DIR), bufsize=1)

    for line in iter(proc.stdout.readline, ''):
        if line.strip():
            log(line.strip(), prefix="[CMS-WEB]")

    proc.wait()
    code = proc.returncode

    ctx = load_context()
    if code == 0:
        log(f"✅ STEP 1 PASSED! Created Station: '{ctx.get('station_name')}' (ID: {ctx.get('station_id')}), Charger: '{ctx.get('charger_code')}' in {ctx.get('city')}.")
        ctx["step1_status"] = "PASSED"
        save_context(ctx)
        return True, ctx
    else:
        log(f"❌ STEP 1 FAILED with exit code {code}.")
        ctx["step1_status"] = "FAILED"
        save_context(ctx)
        return False, ctx

# ==============================================================================
# STEP 2: OCPP ONLINE HANDSHAKE (TP.OCPP.Simulator.exe)
# ==============================================================================
def execute_step_2(charger_code=None):
    log("====================================================================")
    log("▶ STARTING STEP 2: Configure & Handshake via OCPP 1.6 Virtual EVSE")
    log("====================================================================")
    ctx = load_context()
    target_charger = charger_code or ctx.get("charger_code", "PCS155040")
    log(f"Target Charger ID for OCPP handshake: {target_charger}")

    sim_script = ROOT_DIR / "ocpp_simulator_runner.py"
    cmd = [PYTHON_APPIUM, str(sim_script), str(target_charger)]

    log(f"Executing: {' '.join(cmd)}")
    proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf-8", errors="replace", cwd=str(ROOT_DIR), bufsize=1)

    for line in iter(proc.stdout.readline, ''):
        if line.strip():
            log(line.strip(), prefix="[SIMULATOR]")

    proc.wait()
    code = proc.returncode

    ctx = load_context()
    if code == 0:
        log(f"✅ STEP 2 PASSED! Charger '{target_charger}' successfully brought ONLINE via OCPP 1.6-J.")
        ctx["step2_status"] = "PASSED"
        ctx["ocpp_status"] = "ONLINE"
        save_context(ctx)
        return True, ctx
    else:
        log(f"❌ STEP 2 FAILED with exit code {code}.")
        ctx["step2_status"] = "FAILED"
        save_context(ctx)
        return False, ctx

# ==============================================================================
# STEP 3: CMS MAP TOGGLE (ROBOT FRAMEWORK)
# ==============================================================================
def execute_step_3(client="chargein", headless=False):
    log("====================================================================")
    log("▶ STARTING STEP 3: Toggle 'Show Station on Map' to ON in CMS")
    log("====================================================================")
    ctx = load_context()
    target_station = ctx.get("station_name", "")
    target_id = ctx.get("station_id", "")
    log(f"Target Station: '{target_station}' (ID: {target_id})")

    test_robot = AUTOMATION_DIR / "tests" / "chargein" / "e2e_toggle_map_test.robot"
    out_dir = AUTOMATION_DIR / "results" / "e2e_step3"
    out_dir.mkdir(parents=True, exist_ok=True)

    cmd = [
        VENV_ROBOT,
        "--outputdir", str(out_dir),
        "--console", "verbose",
        "--variable", f"CLIENT:{client}",
        "--variable", f"HEADLESS:{str(headless).lower()}",
        "--test", "TC03*Toggle Show Station On Map*",
        str(test_robot)
    ]

    log(f"Executing: {' '.join(cmd)}")
    proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf-8", errors="replace", cwd=str(AUTOMATION_DIR), bufsize=1)

    for line in iter(proc.stdout.readline, ''):
        if line.strip():
            log(line.strip(), prefix="[CMS-MAP]")

    proc.wait()
    code = proc.returncode

    ctx = load_context()
    if code == 0:
        log(f"✅ STEP 3 PASSED! 'Show Station on Map' toggled ON for Station '{target_station}'.")
        ctx["step3_status"] = "PASSED"
        ctx["map_enabled"] = True
        save_context(ctx)
        return True, ctx
    else:
        log(f"❌ STEP 3 FAILED with exit code {code}.")
        ctx["step3_status"] = "FAILED"
        save_context(ctx)
        return False, ctx

# ==============================================================================
# STEP 4: MOBILE VERIFICATION (STANDBY FOR APPIUM FLOW)
# ==============================================================================
def execute_step_4(station_name=None):
    log("====================================================================")
    log("▶ STARTING STEP 4: Live Verification on Charge_IN Android/iOS App")
    log("====================================================================")
    ctx = load_context()
    target_name = station_name or ctx.get("station_name")
    city = ctx.get("city", "India")
    log(f"Target Station Name to search on Map: '{target_name}' in {city}")
    log("ℹ️ [STEP 4 READY] Pipeline ready to receive mobile verification instructions from user.")
    return True

# ==============================================================================
# MASTER RUNNER PIPELINE
# ==============================================================================
def main():
    parser = argparse.ArgumentParser(description="Master E2E Charger Pipeline")
    parser.add_argument("--step", type=int, choices=[1, 2, 3, 4, 0], default=0, help="Run specific step (0 = all steps)")
    parser.add_argument("--client", default="chargein", help="Client key (chargein / electreefi)")
    parser.add_argument("--city", default="", help="Preferred city (Gurgaon / Noida / Bengaluru / Jaipur / empty for random)")
    parser.add_argument("--headless", action="store_true", default=False, help="Run browser in headless mode (default: False/Visible Chrome)")
    parser.add_argument("--visible", action="store_true", default=True, help="Run browser in visible mode (default: True)")
    parser.add_argument("--device", default="", help="Target mobile device for Step 4")
    parser.add_argument("--charger", help="Override Charger Code")
    parser.add_argument("--station", help="Override Station Name")

    args = parser.parse_args()

    log("⚡ ELECTREEFI CROSS-PLATFORM E2E ORCHESTRATOR LAUNCHED")
    
    if args.step == 1 or args.step == 0:
        ok, ctx = execute_step_1(client=args.client, headless=args.headless, city=args.city)
        if not ok and args.step == 0:
            log("🛑 Aborting pipeline because Step 1 failed.")
            sys.exit(1)

    if args.step == 2 or args.step == 0:
        ok, ctx = execute_step_2(charger_code=args.charger)
        if not ok and args.step == 0:
            log("🛑 Aborting pipeline because Step 2 failed.")
            sys.exit(1)

    if args.step == 3 or args.step == 0:
        ok, ctx = execute_step_3(client=args.client, headless=args.headless)
        if not ok and args.step == 0:
            log("🛑 Aborting pipeline because Step 3 failed.")
            sys.exit(1)

    if args.step == 4 or args.step == 0:
        execute_step_4(station_name=args.station)

    log("🏁 Execution complete.")

if __name__ == "__main__":
    main()
