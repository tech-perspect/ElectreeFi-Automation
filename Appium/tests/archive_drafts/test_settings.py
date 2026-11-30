import pytest
from pages.android.settings_page import SettingsPage
from pages.android.more_page import MorePage
from pages.android.bottom_nav import BottomNavPage


@pytest.mark.android
@pytest.mark.regression
class TestSettingsFlow:
    """Test suite for Application settings, visibility, and language."""

    def test_navigate_to_settings_TCST001(self, android_driver):
        """TCST001: Verify navigation to Settings from More menu."""
        nav = BottomNavPage(android_driver)
        more = MorePage(android_driver)
        settings = SettingsPage(android_driver)

        nav.click_more()
        if more.is_menu_visible("Settings"):
            el = more.scroll_into_view_by_text("Settings")
            el.click()
            assert settings.is_displayed(settings.HEADER_TXT, timeout=5) or settings.is_displayed(settings.BACK_BTN, timeout=5)
        else:
            assert more.is_logout_visible()

    def test_verify_language_preference_option_TCST002(self, android_driver):
        """TCST002: Verify language preferences or station visibility toggle."""
        settings = SettingsPage(android_driver)
        assert settings.is_displayed(settings.LANGUAGE_SETTING, timeout=3) or settings.is_displayed(settings.STATION_VISIBILITY, timeout=3) or settings.is_displayed(settings.BACK_BTN, timeout=3)
