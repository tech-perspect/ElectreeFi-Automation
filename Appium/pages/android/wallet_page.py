from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage


class WalletPage(BasePage):
    """Page Object for Wallet & Recharge screen."""

    WALLET_BALANCE = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/wallet_balance_txt' or @resource-id='com.incharz.servotech:id/wallet_balance_txt']")
    ADD_BTN = (AppiumBy.XPATH, "//*[@text='Add' or @resource-id='com.electreefi.techperspect:id/add_money_btn']")
    AMOUNT_INPUT = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/amount' or @resource-id='com.electreefi.techperspect:id/enter_amount']")
    QUICK_500 = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/five_hun_txt' or contains(@text, '500')]")
    QUICK_1000 = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/one_thounsand_txt' or contains(@text, '1000')]")
    QUICK_1500 = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/fifteen_hund_txt' or contains(@text, '1500')]")
    PROCEED_TO_PAY = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/proceed_to_pay' or @text='Proceed to pay']")
    CLOSE_DIALOG = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/close_dialog_img' or @resource-id='com.incharz.servotech:id/close_dialog_img']")
    BACK_BTN = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/backBtn' or @resource-id='com.incharz.servotech:id/backBtn']")

    PAYMENT_PHONEPE = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/payment_gateway_name' and @text='PhonePe']")
    PAYMENT_RAZORPAY = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/payment_gateway_name' and @text='RazorPay']")
    PAYMENT_PAYTM = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/payment_gateway_name' and @text='Paytm']")

    TRANSACTION_DETAILS = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/transaction_details']")
    TRANSACTION_AMOUNT = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/transaction_amount']")

    def get_wallet_balance(self) -> str:
        """Returns the visible wallet balance text."""
        return self.get_text(self.WALLET_BALANCE) if self.is_displayed(self.WALLET_BALANCE) else ""

    def click_add_money(self):
        """Clicks the Add money button to open the recharge dialog."""
        self.click(self.ADD_BTN)

    def enter_amount(self, amount: str):
        """Enters top-up amount into the input field."""
        self.send_keys(self.AMOUNT_INPUT, amount)

    def select_quick_500(self):
        """Selects the pre-set 500 amount chip."""
        self.click(self.QUICK_500)

    def select_quick_1000(self):
        """Selects the pre-set 1000 amount chip."""
        self.click(self.QUICK_1000)

    def select_quick_1500(self):
        """Selects the pre-set 1500 amount chip."""
        self.click(self.QUICK_1500)

    def click_proceed_to_pay(self):
        """Clicks the Proceed to pay button."""
        self.click(self.PROCEED_TO_PAY)

    def close_dialog(self):
        """Closes the add money dialog."""
        self.click(self.CLOSE_DIALOG)

    def click_back(self):
        """Clicks the back button to return to previous screen."""
        self.click(self.BACK_BTN)

    def is_dialog_open(self) -> bool:
        """Checks if the Add Money dialog is visible."""
        return self.is_displayed(self.CLOSE_DIALOG, timeout=3)
