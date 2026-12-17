import sys
from pathlib import Path
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions

# Ensure interactive desktop attachment on Windows
try:
    resources_dir = Path(__file__).resolve().parent
    if str(resources_dir) not in sys.path:
        sys.path.insert(0, str(resources_dir))
    import desktop_helper
except Exception:
    pass

# Every page screenshot gets a Chrome-style address bar with the page URL (see url_bar_screenshot.py)
try:
    import url_bar_screenshot  # noqa: F401  (installs itself on import)
except Exception:
    pass

def get_browser_options(browser='chrome', headless=False):
    b = str(browser).lower()
    is_headless = str(headless).lower() in ['true', '1', 'yes']
    if 'firefox' in b:
        options = FirefoxOptions()
        if is_headless:
            options.add_argument('-headless')
        return options
    
    # Chrome options
    options = ChromeOptions()
    if is_headless:
        options.add_argument('--headless=new')
        options.add_argument('--disable-gpu')
        options.add_argument('--window-size=1920,1080')
    else:
        options.add_argument('--start-maximized')
        options.add_argument('--window-size=1920,1080')
        options.add_argument('--window-position=0,0')
    
    # Prevent info bars, search choice, save password bubbles, and notifications
    options.add_argument('--remote-allow-origins=*')
    options.add_argument('--no-first-run')
    options.add_argument('--no-default-browser-check')
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    options.add_argument('--disable-search-engine-choice-screen')
    options.add_argument('--disable-save-password-bubble')
    options.add_argument('--disable-notifications')
    options.add_argument('--disable-blink-features=AutomationControlled')
    options.add_argument('--disable-features=PasswordCheck,PasswordLeakDetection,AutofillServerCommunication')
    options.add_experimental_option('excludeSwitches', ['enable-automation'])
    options.add_experimental_option('useAutomationExtension', False)
    
    # Completely disable Google Password Manager and data breach leak detection
    prefs = {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False,
        "safebrowsing.enabled": False,
        "autofill.profile_enabled": False,
        "autofill.credit_card_enabled": False
    }
    options.add_experimental_option("prefs", prefs)
    # Expose browser console logs so failed tests can attach them to bugs
    options.set_capability("goog:loggingPrefs", {"browser": "ALL"})
    return options

def validate_station_deletion_status(message: str):
    """
    Validates station deletion response modal message.
    Raises an AssertionError if the message indicates an error or active chargers.
    """
    msg = str(message or "").strip().lower()
    error_patterns = [
        'can not delete', 'cannot delete', 'active state',
        'active charger', 'error', 'failed', 'not deleted',
        'unable to delete', 'not allowed'
    ]
    for pattern in error_patterns:
        if pattern in msg:
            raise AssertionError(f"Charging Station could not be deleted: \"{message}\"")
    
    success_patterns = ['success', 'deleted successfully', 'record deleted']
    if any(succ in msg for succ in success_patterns):
        return True
    
    raise AssertionError(f"Charging Station deletion did not return success: \"{message}\"")

