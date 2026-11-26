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
        """Executes full login sequence, handles reCAPTCHA wait, and verifies dashboard."""
        self.navigate_to_login(login_url)
        self.enter_username(username)
        self.enter_password(password)

        # Check if Google reCAPTCHA is present before clicking Sign In
        has_recaptcha = self.page.locator(".g-recaptcha, iframe[src*='recaptcha'], #g-recaptcha-response").count() > 0
        if has_recaptcha:
            print("\n" + "=" * 65)
            print(f"🤖 [reCAPTCHA] Google reCAPTCHA detected for {client_name or 'CMS'} login.")
            print("👉 PLEASE CLICK THE reCAPTCHA CHECKBOX IN THE VISIBLE CHROME WINDOW!")
            print("Waiting up to 90s for manual verification...")
            print("=" * 65 + "\n")
            for _ in range(90):
                token = self.page.evaluate("""() => {
                    if (typeof grecaptcha !== 'undefined') {
                        try {
                            const r = grecaptcha.getResponse();
                            if (r && r.length > 0) return r;
                        } catch(e) {}
                    }
                    const el = document.getElementById('g-recaptcha-response');
                    return (el && el.value) ? el.value : '';
                }""")
                if token:
                    print("✅ [reCAPTCHA] Verified! Submitting login credentials...")
                    break
                self.wait_for_seconds(1.0)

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

        # Check if URL transitioned away from /Account/Login
        try:
            self.page.wait_for_url(lambda u: "/account/login" not in u.lower(), timeout=15000)
            print(f"[AUTH] Successfully logged into {client_name or 'CMS'} portal: {self.page.url}")
            return
        except Exception:
            pass

        # Verify dashboard indicator, navigation menu, map view, or logout element using pure CSS
        dashboard_css = (
            "a[href*='Logout'], a[href*='LogOff'], a[href*='SignOut'], "
            "#TenantID, a[href*='ChargingStation'], a[href*='GoogleMap'], "
            ".sidebar, #SuperParent_343, nav, #Parent_384"
        )
        try:
            self.page.wait_for_selector(dashboard_css, state="visible", timeout=timeout)
            print(f"[AUTH] Successfully logged into {client_name or 'CMS'} portal: {self.page.url}")
        except PlaywrightTimeoutError:
            current_url = self.page.url
            if "/account/login" not in current_url.lower():
                print(f"[AUTH] Logged into {client_name or 'CMS'} (URL: {current_url})")
                return
            self.take_screenshot("login_failure.png")
            alert_msg = self.get_alert_modal_text(timeout=2000)
            if alert_msg:
                raise AssertionError(f"Login failed for user: '{alert_msg}'")
            raise AssertionError(f"Dashboard failed to load after login within {timeout/1000}s (Current URL: {current_url}).")
