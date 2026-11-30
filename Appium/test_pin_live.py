import sys
import time
from pathlib import Path

BASE_DIR = Path(r"D:\ElectreeFi\Automation\Appium")
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from utils.driver_factory import DriverFactory
from appium.webdriver.common.appiumby import AppiumBy

driver = None
try:
    print("[1] Connecting to device...")
    driver = DriverFactory.create_driver(platform="android")
    time.sleep(2)
    print(f"[2] Current Activity: {driver.current_activity}")

    # If on Login screen, enter 8824444866
    if "LoginActivity" in driver.current_activity:
        input_el = driver.find_element(AppiumBy.XPATH, "//*[contains(@resource-id, 'loginID_edtxt')]")
        input_el.clear()
        input_el.send_keys("8824444866")
        btn = driver.find_element(AppiumBy.XPATH, "//*[contains(@resource-id, 'login_btn')]")
        btn.click()
        time.sleep(3)

    print(f"[3] On Activity: {driver.current_activity}")

    # On PinActivity
    pin_field = driver.find_element(AppiumBy.XPATH, "//*[contains(@resource-id, 'edt_1Txt')]")
    print("[4] Entering PIN 1234...")
    pin_field.send_keys("1234")
    time.sleep(1)

    verify_btn = driver.find_element(AppiumBy.XPATH, "//*[contains(@resource-id, 'verify')]")
    verify_btn.click()
    print("[5] Clicked Verify button!")
    time.sleep(5)

    print(f"[6] Activity after Verify: {driver.current_activity}")

    # Check for toasts or alerts or dashboard
    alerts = driver.find_elements(AppiumBy.XPATH, "//*[contains(@resource-id, 'message') or contains(@resource-id, 'alertTitle') or contains(@class, 'Toast')]")
    for a in alerts:
        print(f"  Alert: {a.text}")

    # Save screenshot
    shot_path = BASE_DIR / "chargein_pin_result.png"
    driver.save_screenshot(str(shot_path))
    print(f"[7] Screenshot saved: {shot_path}")

except Exception as e:
    print(f"[ERROR]: {e}")
    import traceback
    traceback.print_exc()
finally:
    if driver:
        driver.quit()
