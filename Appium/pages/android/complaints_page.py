from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage

class ComplaintsPage(BasePage):
    """Page Object for Complaints and Support Tickets."""

    OPEN_TAB = (AppiumBy.XPATH, "//*[@content-desc='Open' or @text='OPEN' or @text='Open']")
    CLOSED_TAB = (AppiumBy.XPATH, "//*[@content-desc='Closed' or @text='CLOSED' or @text='Closed']")
    CREATE_TICKET_BTN = (AppiumBy.XPATH, "//*[contains(@resource-id, 'create_ticket_txt') or contains(@resource-id, 'btnCreateTicket') or @text='Create Ticket' or @text='+ Create Ticket']")
    CATEGORY_SPINNER = (AppiumBy.XPATH, "//*[@resource-id='android:id/text1' and contains(@text, 'Category')] | //*[contains(@resource-id, 'spnCategory')]")
    CHARGER_CATEGORY = (AppiumBy.XPATH, "//*[@resource-id='android:id/text1' and @text='Charger'] | //*[@text='Charger']")
    STATION_NAME_INPUT = (AppiumBy.XPATH, "//*[contains(@resource-id, 'autoCompleteFilterByName') or contains(@resource-id, 'etStationName')]")
    COMMENT_INPUT = (AppiumBy.XPATH, "//*[contains(@resource-id, 'remark_edit_txt') or contains(@resource-id, 'etComment')]")
    TERMS_CHECKBOX = (AppiumBy.XPATH, "//*[contains(@resource-id, 'here_by_decleration') or contains(@resource-id, 'cbDeclaration')]")
    SUBMIT_BTN = (AppiumBy.XPATH, "//*[contains(@resource-id, 'submit_btn') or @text='Submit']")
    BACK_BTN = (AppiumBy.XPATH, "//*[contains(@resource-id, 'backBtn') or contains(@resource-id, 'back') or @content-desc='Navigate up']")

    def click_open_tab(self):
        """Switches to the Open complaints tab."""
        if self.is_displayed(self.OPEN_TAB, timeout=3):
            self.click(self.OPEN_TAB)

    def click_closed_tab(self):
        """Switches to the Closed complaints tab."""
        if self.is_displayed(self.CLOSED_TAB, timeout=3):
            self.click(self.CLOSED_TAB)

    def click_create_ticket(self):
        """Opens the ticket creation form."""
        if self.is_displayed(self.CREATE_TICKET_BTN, timeout=3):
            self.click(self.CREATE_TICKET_BTN)

    def enter_comment(self, comment: str):
        """Enters problem description or remarks."""
        if self.is_displayed(self.COMMENT_INPUT, timeout=3):
            self.send_keys(self.COMMENT_INPUT, comment)

    def toggle_declaration(self):
        """Checks the consent/declaration checkbox."""
        if self.is_displayed(self.TERMS_CHECKBOX, timeout=3):
            self.click(self.TERMS_CHECKBOX)

    def click_submit(self):
        """Submits the complaint."""
        if self.is_displayed(self.SUBMIT_BTN, timeout=3):
            self.click(self.SUBMIT_BTN)

    def click_back(self):
        """Navigates back to previous screen."""
        if self.is_displayed(self.BACK_BTN, timeout=3):
            self.click(self.BACK_BTN)
