import time
from pathlib import Path
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException, StaleElementReferenceException
from appium.webdriver.common.appiumby import AppiumBy


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def find_element(self, locator):
        """Find single element with explicit wait."""
        try:
            return self.wait.until(EC.presence_of_element_located(locator))
        except (TimeoutException, StaleElementReferenceException):
            time.sleep(1)
            return self.wait.until(EC.presence_of_element_located(locator))

    def click(self, locator):
        """Wait for element to be clickable and click."""
        try:
            element = self.wait.until(EC.element_to_be_clickable(locator))
            element.click()
        except StaleElementReferenceException:
            time.sleep(1)
            element = self.wait.until(EC.element_to_be_clickable(locator))
            element.click()

    def send_keys(self, locator, text, clear=True):
        """Send text to input field."""
        element = self.find_element(locator)
        if clear:
            element.clear()
        element.send_keys(text)

    def get_text(self, locator):
        """Get visible text from element."""
        try:
            element = self.find_element(locator)
            return element.text
        except StaleElementReferenceException:
            time.sleep(1)
            return self.find_element(locator).text

    def is_displayed(self, locator, timeout=5):
        """Check if element is displayed within given timeout."""
        try:
            return WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            ).is_displayed()
        except (TimeoutException, NoSuchElementException, StaleElementReferenceException):
            return False

    def scroll_into_view_by_text(self, text: str):
        """Scrolls scrollable container until text is in view."""
        try:
            selector = f'new UiScrollable(new UiSelector().scrollable(true).instance(0)).scrollIntoView(new UiSelector().textContains("{text}"))'
            return self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, selector)
        except Exception:
            return self.find_element((AppiumBy.XPATH, f"//*[contains(@text, '{text}')]"))

    def scroll_to_top(self):
        """Scrolls scrollable container back to top."""
        try:
            self.driver.find_element(
                AppiumBy.ANDROID_UIAUTOMATOR,
                'new UiScrollable(new UiSelector().scrollable(true).instance(0)).scrollToBeginning(5)'
            )
        except Exception:
            pass

    def take_screenshot(self, name: str) -> str:
        """Capture screenshot and save to reports/screenshots."""
        screenshot_dir = Path(__file__).resolve().parent.parent / "reports" / "screenshots"
        screenshot_dir.mkdir(parents=True, exist_ok=True)
        filename = f"{name}_{int(time.time())}.png"
        file_path = screenshot_dir / filename
        self.driver.save_screenshot(str(file_path))
        return str(file_path)

