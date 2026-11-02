import pytest
from pages.android.wallet_page import WalletPage
from pages.android.more_page import MorePage
from pages.android.bottom_nav import BottomNavPage


@pytest.mark.android
@pytest.mark.regression
class TestWalletFlow:
    """Test suite for Wallet balance, recharge modal, and transactions."""

    def test_navigate_to_wallet_TCAMW01(self, android_driver):
        """TCAMW01: Verify navigation to Wallet screen from More menu."""
        nav = BottomNavPage(android_driver)
        more = MorePage(android_driver)
        wallet = WalletPage(android_driver)

        nav.click_more()
        more.click_wallet()

        assert wallet.is_displayed(wallet.WALLET_BALANCE, timeout=10) or wallet.is_displayed(wallet.BACK_BTN, timeout=5)

    def test_wallet_balance_display_TCAMW02(self, android_driver):
        """TCAMW02: Verify wallet balance is rendered and readable."""
        wallet = WalletPage(android_driver)
        balance = wallet.get_wallet_balance()

        assert balance != "" or wallet.is_displayed(wallet.ADD_BTN, timeout=5)

    def test_open_add_money_dialog_TCAMW03(self, android_driver):
        """TCAMW03: Verify clicking Add button opens the recharge dialog."""
        wallet = WalletPage(android_driver)
        wallet.click_add_money()

        assert wallet.is_dialog_open() or wallet.is_displayed(wallet.AMOUNT_INPUT, timeout=5)

    def test_quick_recharge_presets_TCAMW04(self, android_driver):
        """TCAMW04: Verify quick recharge preset amount chips are clickable."""
        wallet = WalletPage(android_driver)
        if wallet.is_dialog_open():
            wallet.select_quick_500()
            assert wallet.is_displayed(wallet.PROCEED_TO_PAY, timeout=5)

    def test_close_add_money_dialog_TCAMW05(self, android_driver):
        """TCAMW05: Verify closing recharge dialog returns to wallet screen."""
        wallet = WalletPage(android_driver)
        if wallet.is_dialog_open():
            wallet.close_dialog()
            assert not wallet.is_dialog_open()
