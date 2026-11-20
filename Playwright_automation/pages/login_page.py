"""
LoginPage Object handling user authentication, captcha detection, and session validation.
"""
from pages.base_page import BasePage
from playwright.sync_api import Page, expect, TimeoutError as PlaywrightTimeoutError


class LoginPage(BasePage):
    # Locators
    USERNAME_INPUT = "#LoginId"
    PASSWORD_INPUT = "#password-field"
    SIGN_IN_BUTTON = "input[value='Sign In'], button[type='submit']"
    DASHBOARD_INDICATOR = "text=Charger Status"
    ALERT_MESSAGE = "p.messagePara"
    ALERT_OK_BUTTON = "#okButton"

    def __init__(self, page: Page):
        super().__init__(page)

    def navigate_to_login(self, login_url: str):
        """Navigates to portal login page."""
        self.navigate(login_url)
        self.page.wait_for_selector(self.USERNAME_INPUT, state="visible", timeout=30000)

    def enter_username(self, username: str):
        self.fill(self.USERNAME_INPUT, username)

    def enter_password(self, password: str):
        self.fill(self.PASSWORD_INPUT, password)

    def click_sign_in(self):
        self.page.click(self.SIGN_IN_BUTTON)

    def login(self, login_url: str, username: str, password: str, client_name: str = ""):
        """Executes full login sequence and verifies dashboard."""
        self.navigate_to_login(login_url)
        self.enter_username(username)
        self.enter_password(password)
        self.click_sign_in()
        self.verify_login_successful(client_name=client_name)

    def verify_login_successful(self, client_name: str = "", timeout: int = 30000):
        """Verifies that authentication succeeded and dashboard loaded."""
        # Check if blocked by reCAPTCHA
        recaptcha_count = self.page.locator(".g-recaptcha, iframe[src*='recaptcha']").count()
        if recaptcha_count > 0:
            try:
                alert_text = self.get_alert_modal_text(timeout=4000)
                if "captcha" in alert_text.lower():
                    raise AssertionError(
                        f"{client_name or 'Portal'} login is blocked by Google reCAPTCHA: '{alert_text}'. "
                        "Please complete reCAPTCHA or request the dev team to bypass on this environment."
                    )
            except PlaywrightTimeoutError:
                pass

        # Verify dashboard indicator or URL
        try:
            self.page.wait_for_selector("text=Charger Status, text=Dashboard, #TenantID, a[href*='ChargingStation']", state="visible", timeout=timeout)
            print(f"[AUTH] Successfully logged into {client_name or 'CMS'} portal.")
        except PlaywrightTimeoutError:
            self.take_screenshot("login_failure.png")
            alert_msg = self.get_alert_modal_text(timeout=2000)
            if alert_msg:
                raise AssertionError(f"Login failed for user: '{alert_msg}'")
            raise AssertionError(f"Dashboard failed to load after login within {timeout/1000}s.")
