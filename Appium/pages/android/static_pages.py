from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage

class StaticPages(BasePage):
    """Page Object for Static Legal and Info pages (About Us, Privacy Policy, Terms, Contact Us)."""

    HEADER_TXT = (AppiumBy.XPATH, "//*[contains(@resource-id, 'header_txt') or contains(@resource-id, 'tvHeader') or contains(@resource-id, 'toolbar_title')]")
    BACK_BTN = (AppiumBy.XPATH, "//*[contains(@resource-id, 'backBtn') or contains(@resource-id, 'back') or @content-desc='Navigate up']")

    PRIVACY_POLICY = (AppiumBy.XPATH, "//*[contains(@resource-id, 'privacyPolicy') or contains(@text, 'Privacy')]")
    REFUND_POLICY = (AppiumBy.XPATH, "//*[contains(@resource-id, 'refundCancellationPolicyText') or contains(@text, 'Refund')]")
    PRODUCTS_SERVICES = (AppiumBy.XPATH, "//*[contains(@resource-id, 'productAndServicesText') or contains(@text, 'Product')]")
    TERMS_CONDITIONS = (AppiumBy.XPATH, "//*[contains(@resource-id, 'termsAndConditionsText') or contains(@text, 'Terms')]")
    ABOUT_US = (AppiumBy.XPATH, "//*[contains(@resource-id, 'aboutUs') or contains(@text, 'About')]")
    FAQ_PAGE = (AppiumBy.XPATH, "//*[contains(@resource-id, 'faq') or contains(@text, 'FAQ')]")
    CONTACT_US = (AppiumBy.XPATH, "//*[contains(@resource-id, 'contactUs') or contains(@text, 'Contact')]")

    def get_header_title(self) -> str:
        """Returns the header text of current static page."""
        return self.get_text(self.HEADER_TXT) if self.is_displayed(self.HEADER_TXT) else ""

    def click_privacy_policy(self):
        """Clicks Privacy Policy link."""
        if self.is_displayed(self.PRIVACY_POLICY, timeout=3):
            self.click(self.PRIVACY_POLICY)

    def click_refund_policy(self):
        """Clicks Refund and Cancellation Policy link."""
        if self.is_displayed(self.REFUND_POLICY, timeout=3):
            self.click(self.REFUND_POLICY)

    def click_products_services(self):
        """Clicks Product and Services link."""
        if self.is_displayed(self.PRODUCTS_SERVICES, timeout=3):
            self.click(self.PRODUCTS_SERVICES)

    def click_terms_conditions(self):
        """Clicks Terms and Conditions link."""
        if self.is_displayed(self.TERMS_CONDITIONS, timeout=3):
            self.click(self.TERMS_CONDITIONS)

    def click_about_us(self):
        """Clicks About Us link."""
        if self.is_displayed(self.ABOUT_US, timeout=3):
            self.click(self.ABOUT_US)

    def click_faq(self):
        """Clicks FAQ link."""
        if self.is_displayed(self.FAQ_PAGE, timeout=3):
            self.click(self.FAQ_PAGE)

    def click_contact_us(self):
        """Clicks Contact Us link."""
        if self.is_displayed(self.CONTACT_US, timeout=3):
            self.click(self.CONTACT_US)

    def click_back(self):
        """Navigates back."""
        if self.is_displayed(self.BACK_BTN, timeout=3):
            self.click(self.BACK_BTN)
