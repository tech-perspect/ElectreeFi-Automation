"""
PricePage Object handling Step 3 (Price Configuration, Rates, and Draft/Publish actions).
"""
from pages.base_page import BasePage
from playwright.sync_api import Page, TimeoutError as PlaywrightTimeoutError


class PricePage(BasePage):
    TAB_PRICE = "a[href='#tab_4']"
    PRICE_CONTAINER = "div.ChargingPriceFormContainer"
    NEW_RECORD_BUTTON = "a[onclick*='LoadPriceDetailsForSelectedMonth']"
    PRICE_CATEGORY_DROPDOWN = "select[name='PriceHeader.PriceCategoryID']"
    PRICE_TYPE_DROPDOWN = "select[name='PriceHeader.PriceTypeID']"
    PRICE_RATE_INPUT = "#PriceHeader_PriceDetail_0__PriceX"
    APPLICABLE_FROM_INPUT = "#PriceHeader_ApplicableFrom"
    APPLICABLE_TILL_INPUT = "#PriceHeader_ApplicableTill"
    DRAFT_BUTTON = "#btnDraftPrice"
    PUBLISH_BUTTON = "#btnPublishPrice"

    def __init__(self, page: Page):
        super().__init__(page)

    def switch_to_price_tab(self):
        """Switches to Tab 4 (Price)."""
        self.page.wait_for_selector(self.TAB_PRICE, state="attached", timeout=20000)
        self.page.evaluate("() => { const el = document.querySelector(\"a[href='#tab_4']\"); if (el) { el.scrollIntoView({block: 'center'}); el.click(); } }")
        self.page.wait_for_selector(self.PRICE_CONTAINER, state="visible", timeout=25000)

    def configure_and_submit_price_draft(
        self,
        category_value: str = "1",
        type_value: str = "1",
        price_per_kwh: str = "15.00"
    ):
        """
        Step 3: Configures price (Category, Fixed Price Type, Rate 15.00/kWh) and submits as Draft.
        """
        self.switch_to_price_tab()
        self.page.wait_for_selector(self.NEW_RECORD_BUTTON, state="attached", timeout=15000)
        self.page.evaluate("() => { const el = document.querySelector(\"a[onclick*='LoadPriceDetailsForSelectedMonth']\"); if (el) el.click(); }")
        self.wait_for_seconds(2.0)

        # 1. Category
        self.select_dropdown_with_fallback(self.PRICE_CATEGORY_DROPDOWN, category_value, by_label=False)
        self.wait_for_seconds(1.0)

        # 2. Price Type
        self.select_dropdown_with_fallback(self.PRICE_TYPE_DROPDOWN, type_value, by_label=False)
        self.wait_for_seconds(1.5)

        # 3. Rate per kWh
        self.fill(self.PRICE_RATE_INPUT, str(price_per_kwh))

        # 4. Applicable Dates
        self.page.evaluate("""() => {
            const f = document.getElementById('PriceHeader_ApplicableFrom');
            const t = document.getElementById('PriceHeader_ApplicableTill');
            if (f) { $(f).val('01-01').trigger('input').trigger('change'); }
            if (t) { $(t).val('12-31').trigger('input').trigger('change'); }
        }""")
        self.wait_for_seconds(1.0)

        self.take_screenshot("price_form_filled.png")

        # Click Draft Button
        self.scroll_and_click(self.DRAFT_BUTTON)
        self.wait_for_seconds(2.0)

        # Handle secondary confirmation if prompted
        alert_text = self.get_alert_modal_text(timeout=4000)
        if alert_text and "saved successfully" not in alert_text.lower():
            self.dismiss_modal_ok()
            self.wait_for_seconds(1.5)

        self.verify_and_dismiss_success_modal(step_name="Step 3: Price Configuration", screenshot_name="step3_price_record_saved_successfully.png")
        print(f"[PASS] Step 3: Configured Price (Fixed {price_per_kwh}/kWh) and saved successfully!")
