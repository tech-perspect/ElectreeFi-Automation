import pytest
import time
from pages.android.more_page import MorePage
from pages.android.edit_profile_page import EditProfilePage
from pages.android.bottom_nav import BottomNavPage

class TestUserProfile:
    """Converted from Legacy Java EditProfileTest.java (TCEP001 - TCEP007)."""

    def _ensure_on_edit_profile(self, android_driver):
        """Helper to navigate to Edit Profile screen."""
        edit_page = EditProfilePage(android_driver)
        if edit_page.is_edit_profile_screen_displayed():
            return edit_page

        bottom_nav = BottomNavPage(android_driver)
        bottom_nav.dismiss_wallet_popup_if_present()
        bottom_nav.click_more()
        time.sleep(1)

        more_page = MorePage(android_driver)
        more_page.click_edit_profile()
        time.sleep(1)
        return edit_page

    @pytest.mark.smoke
    @pytest.mark.regression
    def test_navigate_to_edit_profile_TCEP001(self, android_driver):
        """TCEP001: Verify navigation to Edit Profile screen from More page."""
        edit_page = self._ensure_on_edit_profile(android_driver)
        assert edit_page.is_edit_profile_screen_displayed(), "Failed to land on Edit Profile screen"

    @pytest.mark.regression
    def test_verify_prefilled_user_data_TCEP002(self, android_driver):
        """TCEP002: Verify registered user data is prefilled in profile fields."""
        edit_page = self._ensure_on_edit_profile(android_driver)

        user_name = edit_page.get_name()
        user_mobile = edit_page.get_mobile()
        assert len(user_name) > 0 or len(user_mobile) > 0, "Neither name nor mobile was prefilled"

    @pytest.mark.regression
    def test_verify_all_fields_ui_TCEP003(self, android_driver):
        """TCEP003: Verify all expected form fields are present in Edit Profile."""
        edit_page = self._ensure_on_edit_profile(android_driver)

        assert edit_page.is_displayed(edit_page.NAME_INPUT), "Name input field missing"
        assert edit_page.is_displayed(edit_page.EMAIL_INPUT), "Email input field missing"
        assert edit_page.is_displayed(edit_page.MOBILE_INPUT), "Mobile input field missing"

    @pytest.mark.regression
    def test_name_field_editing_TCEP004(self, android_driver):
        """TCEP004: Verify editing the user full name."""
        edit_page = self._ensure_on_edit_profile(android_driver)

        original_name = edit_page.get_name()
        test_name = "QA Automation User"
        edit_page.set_name(test_name)
        time.sleep(1)

        # Restore original name if needed
        if original_name:
            edit_page.set_name(original_name)
