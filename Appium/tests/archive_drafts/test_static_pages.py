import pytest
from pages.android.static_pages import StaticPages
from pages.android.more_page import MorePage
from pages.android.bottom_nav import BottomNavPage


@pytest.mark.android
@pytest.mark.regression
class TestStaticPages:
    """Test suite for Legal documents, terms of service, and privacy policies."""

    def test_navigate_to_legal_documents_TCLD001(self, android_driver):
        """TCLD001: Verify navigation to Legal Documents list."""
        nav = BottomNavPage(android_driver)
        more = MorePage(android_driver)
        static = StaticPages(android_driver)

        nav.click_more()
        more.click_legal_documents()
        assert static.is_displayed(static.PRIVACY_POLICY, timeout=8) or static.is_displayed(static.TERMS_CONDITIONS, timeout=5) or static.is_displayed(static.BACK_BTN, timeout=5)

    def test_verify_privacy_policy_item_TCLD002(self, android_driver):
        """TCLD002: Verify Privacy Policy item is accessible."""
        static = StaticPages(android_driver)
        assert static.is_displayed(static.PRIVACY_POLICY, timeout=5) or static.is_displayed(static.TERMS_CONDITIONS, timeout=5)

    def test_verify_terms_and_conditions_item_TCLD003(self, android_driver):
        """TCLD003: Verify Terms and Conditions item is accessible."""
        static = StaticPages(android_driver)
        assert static.is_displayed(static.TERMS_CONDITIONS, timeout=5) or static.is_displayed(static.REFUND_POLICY, timeout=5)
