from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage


class StaticPages(BasePage):
    """Page Object for Static Legal and Info pages (About Us, Privacy Policy, Terms, Contact Us)."""

    HEADER_TXT = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/header_txt' or @resource-id='com.incharz.servotech:id/header_txt']")
    BACK_BTN = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/backBtn' or @resource-id='com.incharz.servotech:id/backBtn']")

    PRIVACY_POLICY = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/privacyPolicy' or contains(@text, 'Privacy')]")
    REFUND_POLICY = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/refundCancellationPolicyText' or contains(@text, 'Refund')]")
    PRODUCTS_SERVICES = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/productAndServicesText' or contains(@text, 'Product')]")
    TERMS_CONDITIONS = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/termsAndConditionsText' or contains(@text, 'Terms')]")
    ABOUT_US = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/aboutUs' or contains(@text, 'About')]")

    def get_header_title(self) -> str:
        """Returns the header text of current static page."""
        return self.get_text(self.HEADER_TXT) if self.is_displayed(self.HEADER_TXT) else ""

    def click_privacy_policy(self):
        """Clicks Privacy Policy link."""
        self.click(self.PRIVACY_POLICY)

    def click_refund_policy(self):
        """Clicks Refund and Cancellation Policy link."""
        self.click(self.REFUND_POLICY)

    def click_products_services(self):
        """Clicks Product and Services link."""
        self.click(self.PRODUCTS_SERVICES)

    def click_terms_conditions(self):
        """Clicks Terms and Conditions link."""
        self.click(self.TERMS_CONDITIONS)

    def click_about_us(self):
        """Clicks About Us link."""
        self.click(self.ABOUT_US)

    def click_back(self):
        """Navigates back."""
        self.click(self.BACK_BTN)
