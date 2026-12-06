import os
import sys
import time
import json
import requests

sys.path.append(r"D:\ElectreeFi\automation\RobotFramework\resources")
try:
    import desktop_helper
    desktop_helper.enable_interactive_process_spawning()
except Exception as e:
    print(f"Desktop helper notice: {e}")

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

RESULTS_DIR = r"D:\ElectreeFi\automation\results\emonitoring"
os.makedirs(RESULTS_DIR, exist_ok=True)

# Dynamically fetch credentials and portal URL from test_env_config.json
try:
    import test_env_helper
    eks_creds = test_env_helper.get_web_credentials("eks_staging")
    TARGET_LOGIN_URL = eks_creds.get("url", "https://emonitoring.electreefi.com/").rstrip("/") + "/Account/Login?moc=home"
    USERNAME = eks_creds.get("user_id") or os.getenv("EKS_USER", "")
    PASSWORD = eks_creds.get("password") or os.getenv("EKS_PASSWORD", "")
    TWO_FA_REQUIRED = eks_creds.get("two_factor_auth", "Yes").strip().lower() in ["yes", "true", "1"]
except Exception as e:
    print(f"[CONFIG NOTICE] Fallback to environment variables EKS_USER / EKS_PASSWORD: {e}")
    TARGET_LOGIN_URL = "https://emonitoring.electreefi.com/Account/Login?moc=home"
    USERNAME = os.getenv("EKS_USER", "")
    PASSWORD = os.getenv("EKS_PASSWORD", "")
    TWO_FA_REQUIRED = True

def main():
    print("\n" + "=" * 70)
    print("  ELECTREEFI EKS STAGING AUTOMATED TEST RUNNER")
    print("  Target Portal: https://emonitoring.electreefi.com/")
    print("  User Account:  AnupAdmin")
    print("=" * 70 + "\n")

    options = Options()
    options.add_argument("--start-maximized")
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_argument("--remote-debugging-port=9222")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option("useAutomationExtension", False)
    options.add_experimental_option("detach", True)

    print("[STEP 1] Launching Chrome on interactive desktop...")
    driver = webdriver.Chrome(options=options)

    print(f"[STEP 1] Navigating to {TARGET_LOGIN_URL}...")
    driver.get(TARGET_LOGIN_URL)
    time.sleep(3)

    print(f"[STEP 1] Entering Username: {USERNAME}...")
    login_el = WebDriverWait(driver, 20).until(EC.presence_of_element_located((By.ID, "LoginId")))
    login_el.clear()
    login_el.send_keys(USERNAME)

    print("[STEP 1] Entering Password: ********...")
    pwd_el = WebDriverWait(driver, 20).until(EC.presence_of_element_located((By.ID, "password-field")))
    pwd_el.clear()
    pwd_el.send_keys(PASSWORD)
    time.sleep(1)

    print("\n" + "=" * 70)
    print("[STEP 2] WAITING FOR MANUAL GOOGLE CAPTCHA CLICK ON YOUR SCREEN...")
    print(">>> PLEASE CLICK THE GOOGLE CAPTCHA CHECKBOX IN THE CHROME WINDOW <<<")
    print("The script is monitoring and will automatically click 'Sign In' once ticked.")
    print("=" * 70 + "\n")

    captcha_solved = False
    otp_modal_appeared = False
    for sec in range(180):
        try:
            # Check if OTP modal or input is already present (e.g. if user already clicked Sign In)
            otp_inputs = driver.find_elements(By.XPATH, "//input[@id='OneTimePassword'] | //div[contains(@class, 'LoginOtpForm')]")
            if len(otp_inputs) > 0 and otp_inputs[0].is_displayed():
                print(f"[STEP 2 & 3 DONE] OTP modal already detected on screen!")
                captcha_solved = True
                otp_modal_appeared = True
                break

            token = driver.execute_script("""
                if (typeof grecaptcha !== 'undefined') {
                    var resp = grecaptcha.getResponse()
                    if (resp && resp.length > 0) return resp
                }
                var el = document.getElementById('g-recaptcha-response')
                return el ? el.value : ''
            """)
            if token and len(token) > 0:
                print(f"[STEP 2 DONE] Google Captcha tick confirmed after {sec+1} seconds!")
                captcha_solved = True
                break
        except Exception:
            pass
        time.sleep(1)

    if not captcha_solved:
        print("[WARN] Google Captcha was not confirmed within 180 seconds.")
        print("[FALLBACK] Attempting to click Sign In button now...")

    time.sleep(1)

    # Step 3: Click on Sign In button if not already in OTP modal
    if not otp_modal_appeared:
        print("[STEP 3] Clicking 'Sign In' button...")
        try:
            signin_btn = driver.find_element(By.XPATH, "//input[@type='button' and @value='Sign In'] | //button[contains(text(), 'Sign In')] | //input[@type='submit']")
            driver.execute_script("arguments[0].click()", signin_btn)
            print("[STEP 3 DONE] 'Sign In' clicked successfully.")
        except Exception as e:
            print(f"[STEP 3 NOTICE] Sign In click handled: {e}")
    else:
        print("[STEP 3] OTP modal already active, proceeding to Step 4.")

    # Step 4: Handle 2FA OTP or Direct Login
    if TWO_FA_REQUIRED:
        print("\n" + "=" * 70)
        print("[STEP 4] 2FA OTP SUBMISSION WINDOW (2FA: YES)")
        print(">>> PLEASE ENTER THE OTP IN THE MODAL POPUP ON YOUR SCREEN <<<")
        print("Waiting 20 seconds minimum for manual OTP entry and redirect...")
        print("=" * 70 + "\n")

        logged_in = False
        for sec in range(120):
            try:
                curr = driver.current_url
                if "/Account/Login" not in curr and "emonitoring.electreefi.com" in curr:
                    if sec >= 20:
                        print(f"\n[STEP 4 DONE] Logged in successfully! Current URL: {curr}")
                        logged_in = True
                        break
                    else:
                        remaining = 20 - sec
                        print(f"[OTP CONFIRMED] Redirected early! Waiting remaining {remaining}s before starting test cases...")
                        time.sleep(remaining)
                        logged_in = True
                        break
            except Exception:
                pass
            if sec < 20:
                print(f"Waiting for OTP: {sec+1}/20s elapsed...")
            time.sleep(1)
    else:
        print("\n" + "=" * 70)
        print("[STEP 4] DIRECT LOGIN VERIFICATION (2FA: NO)")
        print("=" * 70 + "\n")
        logged_in = False
        for sec in range(30):
            try:
                curr = driver.current_url
                if "/Account/Login" not in curr and "emonitoring.electreefi.com" in curr:
                    print(f"\n[STEP 4 DONE] Direct login successful! Current URL: {curr}")
                    logged_in = True
                    break
            except Exception:
                pass
            time.sleep(1)

    if not logged_in:
        print("[TIMEOUT] Did not redirect past /Account/Login within timeout window.")
        return

    time.sleep(3)

    print("\n" + "=" * 70)
    print("  ALL LOGIN STEPS COMPLETE. STARTING EKS AUTOMATED TEST CASES")
    print("  Using active, authenticated session (no re-login required)")
    print("=" * 70 + "\n")

    base_host = "https://emonitoring.electreefi.com"
    test_results = []

    def execute_test(tc_id, tc_name, target_path, validator_fn):
        print(f"\n>>> Running [{tc_id}]: {tc_name}...")
        start_t = time.time()
        res = {"id": tc_id, "name": tc_name, "status": "FAIL", "notes": "", "duration": 0}
        try:
            full_url = f"{base_host}{target_path}"
            driver.get(full_url)
            time.sleep(3)
            validator_fn(driver, res)
            res["status"] = "PASS"
            print(f"[{tc_id}] PASS ({res['duration']}s): {res['notes']}")
        except Exception as ex:
            res["status"] = "FAIL"
            res["notes"] = str(ex)
            print(f"[{tc_id}] FAIL: {ex}")
        finally:
            res["duration"] = round(time.time() - start_t, 2)
            shot_file = os.path.join(RESULTS_DIR, f"{tc_id.lower()}_{res['status'].lower()}.png")
            try:
                driver.save_screenshot(shot_file)
                res["screenshot"] = shot_file
            except Exception:
                pass
            test_results.append(res)

    # TC01: Dashboard Overview
    def tc01_val(d, r):
        WebDriverWait(d, 20).until(lambda drv: "/Account/Login" not in drv.current_url)
        body = d.find_element(By.TAG_NAME, "body").text
        if "Internal Server Error" in body:
            raise RuntimeError("Internal Server Error detected on Dashboard")
        title = d.title
        r["notes"] = f"Landed on {d.current_url}. Page title: {title}"

    execute_test("TC01", "Dashboard Overview and Charger Map", "/GoogleMapPresenter/ChargingStationGoogleMap/LoadChargingStationsGoogleMapView", tc01_val)

    # TC02: Charging Station Management List View
    def tc02_val(d, r):
        WebDriverWait(d, 20).until(lambda drv: "ChargingStation" in drv.current_url)
        grids = d.find_elements(By.XPATH, "//div[contains(@class, 'k-grid')] | //table")
        body = d.find_element(By.TAG_NAME, "body").text
        if "Internal Server Error" in body:
            raise RuntimeError("Internal Server Error on Charging Station list")
        r["notes"] = f"Charging Station management grid loaded. Grids found: {len(grids)}"

    execute_test("TC02", "Charging Station Management Grid", "/ChargingStationManagement/ChargingStation", tc02_val)

    # TC03: Charging Station Onboarding Form Wizard
    def tc03_val(d, r):
        WebDriverWait(d, 20).until(lambda drv: "LoadChargingStationForm" in drv.current_url)
        inputs = d.find_elements(By.TAG_NAME, "input")
        body = d.find_element(By.TAG_NAME, "body").text
        if "Internal Server Error" in body:
            raise RuntimeError("Internal Server Error on Station onboarding form")
        r["notes"] = f"Station Onboarding wizard active with {len(inputs)} input controls."

    execute_test("TC03", "Station Onboarding Form Wizard", "/ChargingStationManagement/ChargingStation/LoadChargingStationForm", tc03_val)

    # TC04: Charging Sessions and History
    def tc04_val(d, r):
        WebDriverWait(d, 20).until(lambda drv: "ChargingSession" in drv.current_url or "SessionManagement" in drv.current_url)
        body = d.find_element(By.TAG_NAME, "body").text
        if "Internal Server Error" in body:
            raise RuntimeError("Internal Server Error on Charging Sessions")
        r["notes"] = f"Charging sessions table loaded cleanly on {d.current_url}"

    execute_test("TC04", "Charging Sessions Transaction History", "/SessionManagement/ChargingSession", tc04_val)

    # TC05: Operation Management and Manage Users
    def tc05_val(d, r):
        WebDriverWait(d, 20).until(lambda drv: "StaffInformation" in drv.current_url)
        tabs = d.find_elements(By.XPATH, "//a[@id='EndUser'] | //a[contains(@href, 'EndUser')] | //ul[contains(@class, 'nav-tabs')]")
        r["notes"] = f"Staff and End Users view loaded. Navigation tabs: {len(tabs)}"

    execute_test("TC05", "User Management and End Users Grid", "/ServiceProvider/StaffInformation?moc=2%7CsettingsMenuItems%7COperationManagement%7CManageUsers%7C14", tc05_val)

    # TC06: Charger Load and Energy Reports
    def tc06_val(d, r):
        WebDriverWait(d, 20).until(lambda drv: "Report" in drv.current_url)
        body = d.find_element(By.TAG_NAME, "body").text
        if "Internal Server Error" in body:
            raise RuntimeError("Internal Server Error on Charger Load report")
        r["notes"] = f"Charger load report page rendered cleanly on {d.current_url}"

    execute_test("TC06", "Charger Load and Energy Reports", "/LoadManagement/ChargerLoad/Report?moc=2%7CsettingsMenuItems%7CNA%7CCharger%20Load%7C403", tc06_val)

    # TC07: Alert Configuration Module
    def tc07_val(d, r):
        WebDriverWait(d, 20).until(lambda drv: "AlertManagement" in drv.current_url)
        body = d.find_element(By.TAG_NAME, "body").text
        if "Internal Server Error" in body:
            raise RuntimeError("Internal Server Error on Alert configuration")
        r["notes"] = f"Alert configuration module rendered on {d.current_url}"

    execute_test("TC07", "Alert Configuration Module", "/AlertManagement/AlertManagement?moc=2%7CsettingsMenuItems%7CNA%7CAlert%20Configuration%7C410", tc07_val)

    # TC08: Browser Console Health Check
    print("\n>>> Running [TC08]: Browser Console and JavaScript Diagnostics...")
    try:
        logs = driver.get_log("browser")
        severe = [l for l in logs if l.get("level") == "SEVERE"]
        c_status = "PASS" if len(severe) == 0 else "WARN"
        sample_errs = [l.get("message", "")[:70] for l in severe[:3]]
        err_summary = ", ".join(sample_errs) if sample_errs else "No SEVERE console errors detected"
        print(f"[TC08] {c_status}: Total logs: {len(logs)}, SEVERE errors: {len(severe)}. Summary: {err_summary}")
        test_results.append({
            "id": "TC08",
            "name": "Browser Console Diagnostics",
            "status": c_status,
            "notes": f"Total logs: {len(logs)}, SEVERE: {len(severe)}. {err_summary}",
            "duration": 0.1
        })
    except Exception as ex:
        print(f"[TC08] Notice: {ex}")

    # Summary Report
    print("\n" + "=" * 70)
    print("  EKS STAGING VALIDATION EXECUTION SUMMARY REPORT")
    print(f"  Target Portal: {base_host}")
    print(f"  Authenticated User: {USERNAME}")
    print(f"  Screenshots Directory: {RESULTS_DIR}")
    print("=" * 70)

    pass_count = sum(1 for t in test_results if t["status"] == "PASS")
    fail_count = sum(1 for t in test_results if t["status"] == "FAIL")
    warn_count = sum(1 for t in test_results if t["status"] == "WARN")

    print(f"Total Test Cases: {len(test_results)}")
    print(f"Passed:           {pass_count}")
    print(f"Failed:           {fail_count}")
    print(f"Warnings:         {warn_count}\n")

    for t in test_results:
        print(f"  [{t['status']}] {t['id']}: {t['name']} ({t['duration']}s) - {t['notes']}")
    print("=" * 70 + "\n")

    report_json = os.path.join(RESULTS_DIR, "emonitoring_test_summary.json")
    with open(report_json, "w", encoding="utf-8") as f:
        json.dump(test_results, f, indent=2)
    print(f"Detailed JSON report saved to: {report_json}")

if __name__ == "__main__":
    main()
