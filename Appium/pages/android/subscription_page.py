from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage


class SubscriptionPage(BasePage):
    """Page Object for Subscriptions & EV Charging Plans."""

    BACK_BTN = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/backBtn' or @resource-id='com.incharz.servotech:id/backBtn']")
    EXPLORE_MORE = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/explore_more_txt' or contains(@text, 'Explore')]")
    MONTHLY_PACK = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/monthly_subsction_type_name' or contains(@text, 'Monthly')]")
    YEARLY_PACK = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/yearly_subsction_type_name' or contains(@text, 'Yearly')]")
    BUY_NOW_BTN = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/buy_now_btn' or contains(@text, 'Buy Now')]")
    PAY_VIA_WALLET = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/usingWallet' or contains(@text, 'Wallet')]")
    PAY_VIA_GATEWAY = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/usingOther' or contains(@text, 'Gateway')]")
    PAY_BUTTON = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/payButton' or contains(@text, 'Pay')]")
    ACTIVE_CARD = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/active_subscription_recyclerview']")

    def click_explore_more(self):
        """Clicks Explore More to view available subscription plans."""
        self.click(self.EXPLORE_MORE)

    def select_monthly_pack(self):
        """Selects monthly billing cycle."""
        self.click(self.MONTHLY_PACK)

    def select_yearly_pack(self):
        """Selects yearly billing cycle."""
        self.click(self.YEARLY_PACK)

    def click_buy_now(self):
        """Clicks Buy Now button."""
        self.click(self.BUY_NOW_BTN)

    def select_wallet_payment(self):
        """Chooses Wallet balance as payment source."""
        self.click(self.PAY_VIA_WALLET)

    def has_active_subscription(self) -> bool:
        """Verifies if an active subscription card is visible."""
        return self.is_displayed(self.ACTIVE_CARD, timeout=5)

    def click_back(self):
        """Navigates back."""
        self.click(self.BACK_BTN)
