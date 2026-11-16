import time
from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage

class WalletPage(BasePage):
    """Page Object for Wallet and Recharge screen."""

    WALLET_BALANCE = (AppiumBy.XPATH, "//*[contains(@resource-id, 'wallet_balance_txt') or contains(@resource-id, 'tvWalletBalance') or contains(@text, '₹') or contains(@text, 'Balance')]")
    ADD_BTN = (AppiumBy.XPATH, "//*[contains(@resource-id, 'add_money_btn') or contains(@resource-id, 'btnAddMoney') or @text='Add' or @text='ADD' or contains(@text, 'Add Money')]")
    ADD_MONEY_BTN = ADD_BTN

    AMOUNT_INPUT = (AppiumBy.XPATH, "//*[contains(@resource-id, 'amount') or contains(@resource-id, 'enter_amount') or contains(@hint, 'Amount') or contains(@hint, 'Enter Amount')]")
    QUICK_500 = (AppiumBy.XPATH, "//*[contains(@resource-id, 'five_hun_txt') or contains(@text, '500')]")
    QUICK_1000 = (AppiumBy.XPATH, "//*[contains(@resource-id, 'one_thounsand_txt') or contains(@text, '1000')]")
    QUICK_1500 = (AppiumBy.XPATH, "//*[contains(@resource-id, 'fifteen_hund_txt') or contains(@text, '1500')]")
    PROCEED_TO_PAY = (AppiumBy.XPATH, "//*[contains(@resource-id, 'proceed_to_pay') or contains(@resource-id, 'btnProceed') or @text='Proceed to pay' or contains(@text, 'Proceed')]")
    CLOSE_DIALOG = (AppiumBy.XPATH, "//*[contains(@resource-id, 'close_dialog_img') or contains(@resource-id, 'ivClose') or @content-desc='Close']")
    BACK_BTN = (AppiumBy.XPATH, "//*[contains(@resource-id, 'backBtn') or contains(@resource-id, 'back') or @content-desc='Navigate up']")

    PAYMENT_PHONEPE = (AppiumBy.XPATH, "//*[contains(@resource-id, 'payment_gateway_name') and @text='PhonePe'] | //*[@text='PhonePe']")
    PAYMENT_RAZORPAY = (AppiumBy.XPATH, "//*[contains(@resource-id, 'payment_gateway_name') and @text='RazorPay'] | //*[@text='RazorPay']")
    PAYMENT_PAYTM = (AppiumBy.XPATH, "//*[contains(@resource-id, 'payment_gateway_name') and @text='Paytm'] | //*[@text='Paytm']")

    TRANSACTION_DETAILS = (AppiumBy.XPATH, "//*[contains(@resource-id, 'transaction_details') or contains(@resource-id, 'tvTransaction')]")
    TRANSACTION_AMOUNT = (AppiumBy.XPATH, "//*[contains(@resource-id, 'transaction_amount') or contains(@resource-id, 'tvAmount')]")

    def get_wallet_balance(self) -> str:
        """Returns the visible wallet balance text."""
        return self.get_text(self.WALLET_BALANCE) if self.is_displayed(self.WALLET_BALANCE) else ""

    def click_add_money(self):
        """Clicks the Add money button to open the recharge dialog."""
        if self.is_displayed(self.ADD_BTN, timeout=3):
            self.click(self.ADD_BTN)

    def enter_amount(self, amount: str):
        """Enters top-up amount into the input field."""
        if self.is_displayed(self.AMOUNT_INPUT, timeout=3):
            self.send_keys(self.AMOUNT_INPUT, amount)

    def select_quick_500(self):
        """Selects the pre-set 500 amount chip."""
        if self.is_displayed(self.QUICK_500, timeout=3):
            self.click(self.QUICK_500)

    def select_quick_1000(self):
        """Selects the pre-set 1000 amount chip."""
        if self.is_displayed(self.QUICK_1000, timeout=3):
            self.click(self.QUICK_1000)

    def select_quick_1500(self):
        """Selects the pre-set 1500 amount chip."""
        if self.is_displayed(self.QUICK_1500, timeout=3):
            self.click(self.QUICK_1500)

    def click_proceed_to_pay(self):
        """Clicks the Proceed to pay button."""
        if self.is_displayed(self.PROCEED_TO_PAY, timeout=3):
            self.click(self.PROCEED_TO_PAY)

    def close_dialog(self):
        """Closes the add money dialog."""
        if self.is_displayed(self.CLOSE_DIALOG, timeout=3):
            self.click(self.CLOSE_DIALOG)

    def click_back(self):
        """Clicks the back button to return to previous screen."""
        if self.is_displayed(self.BACK_BTN, timeout=3):
            self.click(self.BACK_BTN)

    def is_dialog_open(self) -> bool:
        """Checks if the Add Money dialog is visible."""
        return self.is_displayed(self.CLOSE_DIALOG, timeout=3)
