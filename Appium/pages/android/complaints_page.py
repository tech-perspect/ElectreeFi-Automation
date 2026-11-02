from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage


class ComplaintsPage(BasePage):
    """Page Object for Complaints and Support Tickets."""

    OPEN_TAB = (AppiumBy.XPATH, "//*[@content-desc='Open' or @text='OPEN' or @text='Open']")
    CLOSED_TAB = (AppiumBy.XPATH, "//*[@content-desc='Closed' or @text='CLOSED' or @text='Closed']")
    CREATE_TICKET_BTN = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/create_ticket_txt' or @text='Create Ticket' or @text='+ Create Ticket']")
    CATEGORY_SPINNER = (AppiumBy.XPATH, "//*[@resource-id='android:id/text1' and contains(@text, 'Category')]")
    CHARGER_CATEGORY = (AppiumBy.XPATH, "//*[@resource-id='android:id/text1' and @text='Charger']")
    STATION_NAME_INPUT = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/autoCompleteFilterByName']")
    COMMENT_INPUT = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/remark_edit_txt']")
    TERMS_CHECKBOX = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/here_by_decleration']")
    SUBMIT_BTN = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/submit_btn' or @text='Submit']")
    BACK_BTN = (AppiumBy.XPATH, "//*[@resource-id='com.electreefi.techperspect:id/backBtn' or @resource-id='com.incharz.servotech:id/backBtn']")

    def click_open_tab(self):
        """Switches to the Open complaints tab."""
        self.click(self.OPEN_TAB)

    def click_closed_tab(self):
        """Switches to the Closed complaints tab."""
        self.click(self.CLOSED_TAB)

    def click_create_ticket(self):
        """Opens the ticket creation form."""
        self.click(self.CREATE_TICKET_BTN)

    def enter_comment(self, comment: str):
        """Enters problem description or remarks."""
        self.send_keys(self.COMMENT_INPUT, comment)

    def toggle_declaration(self):
        """Checks the consent/declaration checkbox."""
        self.click(self.TERMS_CHECKBOX)

    def click_submit(self):
        """Submits the complaint."""
        self.click(self.SUBMIT_BTN)

    def click_back(self):
        """Navigates back to previous screen."""
        self.click(self.BACK_BTN)
