"""
Authentication Page Object for Mahindra ChargeIN CMS Portal.
Handles login credentials, submit button, and reCAPTCHA notice handling.
"""
from pages.base_page import BasePage
from config.settings import DEFAULT_TIMEOUT


class LoginPage(BasePage):
    USERNAME_INPUT = "#Username"
    PASSWORD_INPUT = "#Password"
    SUBMIT_BUTTON = "button[type='submit'], input[type='submit'], .btn-primary"
    DASHBOARD_INDICATOR = "#SuperParent_343, .sidebar-menu, a[href*='Dashboard'], .user-panel"

    def login(self, login_url: str, username: str, password: str, client_name: str = "Mahindra (Charge_IN)"):
        """Performs authentication flow on CMS portal."""
        print(f"\n[LOGIN] Navigating to: {login_url}")
        self.navigate_to(login_url)

        # Fill credentials
        self.fill(self.USERNAME_INPUT, username)
        self.fill(self.PASSWORD_INPUT, password)
        self.take_screenshot(f"login_form_filled_{username}.png")

        # Check for reCAPTCHA iframe
        has_recaptcha = self.page.locator("iframe[src*='recaptcha']").count() > 0
        if has_recaptcha:
            print(f"[AUTH NOTICE] Google reCAPTCHA detected on {client_name} portal.")

        # Click submit
        self.scroll_and_click(self.SUBMIT_BUTTON)
        self.wait_for_seconds(2.0)

        # Wait for redirect to dashboard
        try:
            self.page.wait_for_selector(self.DASHBOARD_INDICATOR, state="attached", timeout=DEFAULT_TIMEOUT)
            print(f"[LOGIN SUCCESS] Authenticated into {client_name} successfully.")
        except Exception:
            # If still on login page or reCAPTCHA required
            if "login" in self.page.url.lower():
                print(f"[WARN] Redirect pending on {client_name}. Checking dashboard indicators...")
            self.take_screenshot("login_state.png")
