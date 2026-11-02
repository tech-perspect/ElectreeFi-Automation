import time
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage

class BottomNavPage(BasePage):
    """Page Object for the bottom navigation bar across all main screens."""

    NAV_HOME = (AppiumBy.XPATH, "//*[@resource-id='com.incharz.servotech:id/navigation_home' or @content-desc='Home']")
    NAV_HISTORY = (AppiumBy.XPATH, "//*[@resource-id='com.incharz.servotech:id/transactions' or @content-desc='History']")
    NAV_SCAN_QR = (AppiumBy.XPATH, "//*[@resource-id='com.incharz.servotech:id/navigation_scan_qr' or @content-desc='Scan QR']")
    NAV_MORE = (AppiumBy.XPATH, "//*[@resource-id='com.incharz.servotech:id/menu' or @content-desc='More']")
    MAY_BE_LATER_BTN = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/may_be_later_btn' or @resource-id='com.incharz.servotech:id/may_be_later_btn' or @text='May be later']")
    SEARCH_INPUT = (AppiumBy.ID, "com.electreefi.techperspect:id/autoCompleteTextViewMap")

    USER_NAME = (AppiumBy.ID, "com.electreefi.techperspect:id/user_name_txt")

    def dismiss_wallet_popup_if_present(self):
        """Dismiss the 'Add Credits to Your Wallet' modal if it appears."""
        try:
            btns = self.driver.find_elements(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("May be later")')
            if not btns:
                btns = self.driver.find_elements(AppiumBy.ID, "com.electreefi.techperspect:id/may_be_later_btn")
            if not btns:
                btns = self.driver.find_elements(AppiumBy.ID, "com.incharz.servotech:id/may_be_later_btn")
            if not btns:
                btns = self.driver.find_elements(AppiumBy.XPATH, "//*[@text='May be later']")

            if btns and btns[0].is_displayed():
                try:
                    btns[0].click()
                except Exception:
                    loc = btns[0].location
                    size = btns[0].size
                    x = loc['x'] + size['width'] // 2
                    y = loc['y'] + size['height'] // 2
                    self.driver.tap([(x, y)])
                time.sleep(1)
        except Exception:
            pass

    def click_home(self):
        self.dismiss_wallet_popup_if_present()
        try:
            self.click(self.NAV_HOME)
        except Exception:
            pass
        time.sleep(1)
        self.dismiss_wallet_popup_if_present()

    def click_history(self):
        self.dismiss_wallet_popup_if_present()
        try:
            self.click(self.NAV_HISTORY)
        except Exception:
            pass
        time.sleep(1)

    def click_scan_qr(self):
        self.dismiss_wallet_popup_if_present()
        try:
            self.click(self.NAV_SCAN_QR)
        except Exception:
            pass
        time.sleep(1)

    def click_more(self):
        self.dismiss_wallet_popup_if_present()
        try:
            self.click(self.NAV_MORE)
        except Exception:
            pass
        time.sleep(1)

    def is_home_visible(self, timeout=3) -> bool:
        self.dismiss_wallet_popup_if_present()
        return self.is_displayed(self.NAV_HOME, timeout=timeout) or self.is_displayed(self.SEARCH_INPUT, timeout=timeout)

    def is_history_visible(self, timeout=3) -> bool:
        return self.is_displayed(self.NAV_HISTORY, timeout=timeout)

    def is_scan_qr_visible(self, timeout=3) -> bool:
        return self.is_displayed(self.NAV_SCAN_QR, timeout=timeout)

    def is_more_visible(self, timeout=3) -> bool:
        self.dismiss_wallet_popup_if_present()
        return self.is_displayed(self.NAV_MORE, timeout=timeout) or self.is_displayed(self.USER_NAME, timeout=timeout)


