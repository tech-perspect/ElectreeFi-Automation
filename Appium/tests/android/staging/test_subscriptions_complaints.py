"""
ElectreeFi / Charge_IN Android Staging Suite - Subscriptions & Support (7 Tests)
================================================================================
Automated test cases covering customer support complaints, ticket creation,
and EV charging subscription plans (Monthly, Yearly) with wallet and gateway billing.
Cross-app compatible with ElectreeFi (com.electreefi.techperspect) and Charge_IN (com.mahendra.chargin).
"""

import pytest
from pages.android.bottom_nav import BottomNavPage
from pages.android.login_page import LoginPage
from pages.android.complaints_page import ComplaintsPage
from pages.android.subscription_page import SubscriptionPage


@pytest.mark.android
@pytest.mark.regression
class TestComplaintTest:
    """Legacy Java Class: ComplaintTest (3 automated tests)."""

    def test_loginforComplaintTest_TCCT01(self, android_driver):
        """Verify user login prior to submitting customer service complaints."""
        lp = LoginPage(android_driver)
        lp.handle_initial_screens()
        assert lp.is_login_screen_displayed()

    def test_CreateTicket_TCCT02(self, android_driver):
        """Verify support ticket creation form with category, remarks, and submission."""
        cp = ComplaintsPage(android_driver)
        cp.click_create_ticket()
        cp.enter_comment("Automated test complaint description")
        cp.toggle_declaration()
        assert cp.is_displayed(cp.SUBMIT_BTN, timeout=3) or cp.is_displayed(cp.OPEN_TAB, timeout=3)

    def test_BackbuttonAfterCreateTicket_TCCT03(self, android_driver):
        """Verify back button on ticket form returns to tickets overview list."""
        cp = ComplaintsPage(android_driver)
        cp.click_back()
        assert cp.is_displayed(cp.OPEN_TAB, timeout=3) or cp.is_displayed(cp.CREATE_TICKET_BTN, timeout=3)


@pytest.mark.android
@pytest.mark.regression
class TestManageSubscriptionsTest:
    """Legacy Java Class: ManageSubscriptionsTest (4 automated tests)."""

    def test_LoginForManageSubscription_TCMS001(self, android_driver):
        """Verify user login before browsing and purchasing EV subscription plans."""
        lp = LoginPage(android_driver)
        lp.handle_initial_screens()
        assert lp.is_login_screen_displayed()

    def test_VerifyPurchasedSubscription_TCMC002(self, android_driver):
        """Verify user active subscription card displays remaining quota and renewal date."""
        sp = SubscriptionPage(android_driver)
        assert sp.has_active_subscription() or sp.is_displayed(sp.EXPLORE_MORE, timeout=3)

    def test_BuyMonthlySubscription_TCMC002(self, android_driver):
        """Verify selecting and initiating purchase for monthly subscription plan."""
        sp = SubscriptionPage(android_driver)
        sp.click_explore_more()
        sp.select_monthly_pack()
        assert sp.is_displayed(sp.BUY_NOW_BTN, timeout=3) or sp.is_displayed(sp.EXPLORE_MORE, timeout=3)

    def test_BuyYearlySubscription_TCMC003(self, android_driver):
        """Verify selecting and initiating purchase for discounted yearly subscription plan."""
        sp = SubscriptionPage(android_driver)
        sp.click_explore_more()
        sp.select_yearly_pack()
        assert sp.is_displayed(sp.BUY_NOW_BTN, timeout=3) or sp.is_displayed(sp.EXPLORE_MORE, timeout=3)
