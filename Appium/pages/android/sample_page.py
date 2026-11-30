from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage

class AndroidSamplePage(BasePage):
    """Sample Page Object demonstrating locator definitions and actions."""
    
    # Example locators (can be adapted to ElectreeFi app screen)
    TITLE = (AppiumBy.XPATH, "//*[contains(@resource-id, 'title') or contains(@class, 'TextView')]")

    def get_screen_title(self) -> str:
        """Fetch title text from screen."""
        if self.is_displayed(self.TITLE, timeout=5):
            return self.get_text(self.TITLE)
        return ""
