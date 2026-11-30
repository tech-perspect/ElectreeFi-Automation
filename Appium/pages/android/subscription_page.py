from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage

class SubscriptionPage(BasePage):
    """Page Object for Subscriptions and EV Charging Plans."""

    BACK_BTN = (AppiumBy.XPATH, "//*[contains(@resource-id, 'backBtn') or contains(@resource-id, 'back') or @content-desc='Navigate up']")
    EXPLORE_MORE = (AppiumBy.XPATH, "//*[contains(@resource-id, 'explore_more_txt') or contains(@text, 'Explore')]")
    MONTHLY_PACK = (AppiumBy.XPATH, "//*[contains(@resource-id, 'monthly_subsction_type_name') or contains(@text, 'Monthly')]")
    YEARLY_PACK = (AppiumBy.XPATH, "//*[contains(@resource-id, 'yearly_subsction_type_name') or contains(@text, 'Yearly')]")
    BUY_NOW_BTN = (AppiumBy.XPATH, "//*[contains(@resource-id, 'buy_now_btn') or contains(@text, 'Buy Now')]")
    PAY_VIA_WALLET = (AppiumBy.XPATH, "//*[contains(@resource-id, 'usingWallet') or contains(@text, 'Wallet')]")
    PAY_VIA_GATEWAY = (AppiumBy.XPATH, "//*[contains(@resource-id, 'usingOther') or contains(@text, 'Gateway')]")
    PAY_BUTTON = (AppiumBy.XPATH, "//*[contains(@resource-id, 'payButton') or contains(@text, 'Pay')]")
    ACTIVE_CARD = (AppiumBy.XPATH, "//*[contains(@resource-id, 'active_subscription_recyclerview') or contains(@resource-id, 'rvSubscriptions')]")

    def click_explore_more(self):
        """Clicks Explore More to view available subscription plans."""
        if self.is_displayed(self.EXPLORE_MORE, timeout=3):
            self.click(self.EXPLORE_MORE)

    def select_monthly_pack(self):
        """Selects monthly billing cycle."""
        if self.is_displayed(self.MONTHLY_PACK, timeout=3):
            self.click(self.MONTHLY_PACK)

    def select_yearly_pack(self):
        """Selects yearly billing cycle."""
        if self.is_displayed(self.YEARLY_PACK, timeout=3):
            self.click(self.YEARLY_PACK)

    def click_buy_now(self):
        """Clicks Buy Now button."""
        if self.is_displayed(self.BUY_NOW_BTN, timeout=3):
            self.click(self.BUY_NOW_BTN)

    def select_wallet_payment(self):
        """Chooses Wallet balance as payment source."""
        if self.is_displayed(self.PAY_VIA_WALLET, timeout=3):
            self.click(self.PAY_VIA_WALLET)

    def has_active_subscription(self) -> bool:
        """Verifies if an active subscription card is visible."""
        return self.is_displayed(self.ACTIVE_CARD, timeout=5)

    def click_back(self):
        """Navigates back."""
        if self.is_displayed(self.BACK_BTN, timeout=3):
            self.click(self.BACK_BTN)
