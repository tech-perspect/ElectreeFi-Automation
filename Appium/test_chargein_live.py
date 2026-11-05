import sys
import time
from pathlib import Path

BASE_DIR = Path(r"D:\ElectreeFi\Automation\Appium")
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from utils.driver_factory import DriverFactory
from pages.android.login_page import LoginPage
from appium.webdriver.common.appiumby import AppiumBy

driver = None
try:
    print("[1] Launching Charge_IN Staging App...")
    driver = DriverFactory.create_driver(platform="android")
    lp = LoginPage(driver)
    time.sleep(3)
    print(f"[2] Current Activity: {driver.current_activity}")

    # Enter mobile number
    test_mobile = "8824444866"
    print(f"[3] Entering mobile: {test_mobile}")
    lp.clear_mobile_number()
    lp.enter_mobile_number(test_mobile)
    time.sleep(1)

    print("[4] Clicking Login button...")
    lp.click_login()
    time.sleep(4)

    print(f"[5] After Login Activity: {driver.current_activity}")
    
    # Check for any alerts, toasts, or error messages
    elements = driver.find_elements(AppiumBy.XPATH, "//*[contains(@text, 'Error') or contains(@text, 'error') or contains(@text, 'Invalid') or contains(@text, 'not found') or contains(@text, 'OTP') or contains(@text, 'PIN') or contains(@resource-id, 'message') or contains(@resource-id, 'alertTitle')]")
    for el in elements:
        print(f"  Visible text/alert: {el.text} (id: {el.get_attribute('resource-id')})")

    # Capture screenshot
    shot_path = BASE_DIR / "chargein_login_result.png"
    driver.save_screenshot(str(shot_path))
    print(f"[6] Screenshot saved to: {shot_path}")

    # Dump page source
    page_txt = driver.page_source
    print(f"[7] Page source length: {len(page_txt)}")

except Exception as e:
    print(f"[ERROR]: {e}")
    import traceback
    traceback.print_exc()
finally:
    if driver:
        driver.quit()
        print("[8] Driver closed cleanly.")
