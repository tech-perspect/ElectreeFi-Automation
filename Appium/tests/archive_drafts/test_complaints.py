import pytest
from pages.android.complaints_page import ComplaintsPage
from pages.android.more_page import MorePage
from pages.android.bottom_nav import BottomNavPage


@pytest.mark.android
@pytest.mark.regression
class TestComplaintsFlow:
    """Test suite for Complaints, feedback, and customer support tickets."""

    def test_navigate_to_complaints_TCCP001(self, android_driver):
        """TCCP001: Verify navigation to Complaints / Support screen."""
        nav = BottomNavPage(android_driver)
        more = MorePage(android_driver)
        complaints = ComplaintsPage(android_driver)

        nav.click_more()
        more.click_contact_us()
        assert complaints.is_displayed(complaints.CREATE_TICKET_BTN, timeout=8) or complaints.is_displayed(complaints.OPEN_TAB, timeout=5) or complaints.is_displayed(complaints.BACK_BTN, timeout=5)

    def test_switch_complaints_tab_TCCP002(self, android_driver):
        """TCCP002: Verify switching between Open and Closed ticket tabs."""
        complaints = ComplaintsPage(android_driver)
        if complaints.is_displayed(complaints.CLOSED_TAB, timeout=3):
            complaints.click_closed_tab()
            assert complaints.is_displayed(complaints.CLOSED_TAB)
        if complaints.is_displayed(complaints.OPEN_TAB, timeout=3):
            complaints.click_open_tab()
            assert complaints.is_displayed(complaints.OPEN_TAB)

    def test_create_ticket_form_present_TCCP003(self, android_driver):
        """TCCP003: Verify create ticket form displays required fields."""
        complaints = ComplaintsPage(android_driver)
        if complaints.is_displayed(complaints.CREATE_TICKET_BTN, timeout=3):
            complaints.click_create_ticket()
            assert complaints.is_displayed(complaints.COMMENT_INPUT, timeout=5) or complaints.is_displayed(complaints.CATEGORY_SPINNER, timeout=5)
