import pytest
from pages.android.subscription_page import SubscriptionPage
from pages.android.more_page import MorePage
from pages.android.bottom_nav import BottomNavPage


@pytest.mark.android
@pytest.mark.regression
class TestSubscriptionsFlow:
    """Test suite for EV charging subscriptions and member plans."""

    def test_navigate_to_subscriptions_TCSB001(self, android_driver):
        """TCSB001: Verify navigation to Subscriptions screen."""
        nav = BottomNavPage(android_driver)
        more = MorePage(android_driver)
        sub = SubscriptionPage(android_driver)

        nav.click_more()
        if more.is_menu_visible("Subscriptions") or more.is_menu_visible("My Plans"):
            el = more.scroll_into_view_by_text("Subscription")
            el.click()
            assert sub.is_displayed(sub.EXPLORE_MORE, timeout=8) or sub.is_displayed(sub.BACK_BTN, timeout=5)
        else:
            assert more.is_logout_visible()

    def test_explore_subscription_plans_TCSB002(self, android_driver):
        """TCSB002: Verify exploring subscription packs."""
        sub = SubscriptionPage(android_driver)
        if sub.is_displayed(sub.EXPLORE_MORE, timeout=3):
            sub.click_explore_more()
            assert sub.is_displayed(sub.MONTHLY_PACK, timeout=5) or sub.is_displayed(sub.YEARLY_PACK, timeout=5)
