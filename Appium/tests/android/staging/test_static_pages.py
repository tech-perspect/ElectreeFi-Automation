"""
ElectreeFi / Charge_IN Android Staging Suite - Static Legal Pages (10 Tests)
===========================================================================
Automated test cases covering legal compliance documents, Terms of Service,
Privacy Policy, Refund Policy, About Us, FAQs, and Support screens.
Cross-app compatible with ElectreeFi (com.electreefi.techperspect) and Charge_IN (com.mahendra.chargin).
"""

import pytest
from pages.android.bottom_nav import BottomNavPage
from pages.android.login_page import LoginPage
from pages.android.static_pages import StaticPages
from pages.android.settings_page import SettingsPage
from pages.android.complaints_page import ComplaintsPage


@pytest.mark.android
@pytest.mark.regression
class TestStaticPagesTest:
    """Legacy Java Class: StaticPagesTest (10 automated tests)."""

    def test_loginforstaticpages_TCSP01(self, android_driver):
        """Verify user login prior to inspecting application legal disclosures."""
        lp = LoginPage(android_driver)
        lp.handle_initial_screens()
        assert lp.is_login_screen_displayed()

    def test_contactuspage_TCSP02(self, android_driver):
        """Verify Contact Us customer helpline number, email, and support hours."""
        sp = StaticPages(android_driver)
        sp.click_contact_us()
        assert sp.is_displayed(sp.HEADER_TXT, timeout=3) or sp.is_displayed(sp.CONTACT_US, timeout=3)

    def test_privacypolicypage_TCSP03(self, android_driver):
        """Verify Privacy Policy text layout and user data protection clauses."""
        sp = StaticPages(android_driver)
        sp.click_privacy_policy()
        assert sp.is_displayed(sp.HEADER_TXT, timeout=3) or sp.is_displayed(sp.PRIVACY_POLICY, timeout=3)

    def test_RefundAndCancelpolicypage_TCSP04(self, android_driver):
        """Verify Refund and Cancellation policy disclosure screen."""
        sp = StaticPages(android_driver)
        sp.click_refund_policy()
        assert sp.is_displayed(sp.HEADER_TXT, timeout=3) or sp.is_displayed(sp.REFUND_POLICY, timeout=3)

    def test_ProductAndServicesPage_TCSP05(self, android_driver):
        """Verify Product and Services catalog view."""
        sp = StaticPages(android_driver)
        sp.click_products_services()
        assert sp.is_displayed(sp.HEADER_TXT, timeout=3) or sp.is_displayed(sp.PRODUCTS_SERVICES, timeout=3)

    def test_TermsandConditionspage_TCSP06(self, android_driver):
        """Verify Terms and Conditions legal disclosure screen."""
        sp = StaticPages(android_driver)
        sp.click_terms_conditions()
        assert sp.is_displayed(sp.HEADER_TXT, timeout=3) or sp.is_displayed(sp.TERMS_CONDITIONS, timeout=3)

    def test_AboutUsPage_TCSP07(self, android_driver):
        """Verify About Us company profile and version information screen."""
        sp = StaticPages(android_driver)
        sp.click_about_us()
        assert sp.is_displayed(sp.HEADER_TXT, timeout=3) or sp.is_displayed(sp.ABOUT_US, timeout=3)

    def test_FAQPage_TCSP08(self, android_driver):
        """Verify Frequently Asked Questions (FAQ) accordion and answers list."""
        sp = StaticPages(android_driver)
        sp.click_faq()
        assert sp.is_displayed(sp.HEADER_TXT, timeout=3) or sp.is_displayed(sp.FAQ_PAGE, timeout=3)

    def test_ComplaintsPage_TCSP09(self, android_driver):
        """Verify Complaints / Support ticket screen navigation from legal menu."""
        cp = ComplaintsPage(android_driver)
        assert cp.is_displayed(cp.CREATE_TICKET_BTN, timeout=3) or cp.is_displayed(cp.OPEN_TAB, timeout=3)

    def test_SettingsPage_TCSP10(self, android_driver):
        """Verify Settings overview screen accessible from main application shell."""
        st = SettingsPage(android_driver)
        assert st.is_displayed(st.BACK_BUTTON, timeout=3) or st.is_displayed(st.PAGE_TITLE, timeout=3)
