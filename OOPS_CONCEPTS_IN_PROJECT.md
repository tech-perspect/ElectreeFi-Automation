# Object-Oriented Programming (OOP) Concepts in ElectreeFi Automation

This document explains the core Object-Oriented Programming (OOP) principles implemented across the **ElectreeFi Automation Framework** (Appium, Robot Framework, and Unified Cockpit).

---

## 1. Class

### Definition (13 words)
A class is a reusable blueprint defining attributes and methods for creating objects.

### Real Project Implementation
In this project, [`BasePage`](file:///D:/ElectreeFi/automation/Appium/pages/base_page.py#L9-L83) serves as the primary base class, and [`LoginPage`](file:///D:/ElectreeFi/automation/Appium/pages/android/login_page.py#L5-L114) serves as the class blueprint for the Android login screen.

```python
# File: Appium/pages/android/login_page.py
from pages.base_page import BasePage
from appium.webdriver.common.appiumby import AppiumBy

class LoginPage(BasePage):
    """Page Object blueprint for ElectreeFi / Charge_IN Android Login Screen."""

    # Class Attributes (Locators)
    LOGIN_INPUT = (AppiumBy.XPATH, "//*[contains(@resource-id, 'loginID_edtxt') or contains(@hint, 'Mobile Number')]")
    LOGIN_SUBMIT_BTN = (AppiumBy.XPATH, "//*[contains(@resource-id, 'login_btn') or @text='Login']")

    # Class Methods (Behaviors)
    def enter_mobile_number(self, mobile_number):
        self.send_keys(self.LOGIN_INPUT, mobile_number)

    def click_login(self):
        self.click(self.LOGIN_SUBMIT_BTN)
```

---

## 2. Object

### Definition (14 words)
An object is a specific runtime instance created from a class holding actual data.

### Real Project Implementation
In test execution suites like [`test_live_auth_pin.py`](file:///D:/ElectreeFi/automation/Appium/tests/android/live/test_live_auth_pin.py), we instantiate concrete objects from page classes by passing the active Appium driver instance.

```python
# File: Appium/tests/android/live/test_live_auth_pin.py
from pages.android.login_page import LoginPage
from pages.android.pin_page import PinVerificationPage

def test_login_flow(driver):
    # 'login_page' is an object (instance) of the LoginPage class
    login_page = LoginPage(driver)
    
    # 'pin_page' is an object (instance) of the PinVerificationPage class
    pin_page = PinVerificationPage(driver)

    # Calling methods on the instantiated objects
    login_page.enter_mobile_number("8824444866")
    login_page.click_login()
    pin_page.enter_pin("2233")
```

---

## 3. Encapsulation

### Definition (13 words)
Encapsulation binds data and methods together while restricting direct access to internal components.

### Real Project Implementation
In [`BasePage`](file:///D:/ElectreeFi/automation/Appium/pages/base_page.py#L9-L83) and [`LoginPage`](file:///D:/ElectreeFi/automation/Appium/pages/android/login_page.py#L5-L114), locators and raw WebDriver operations are bundled together inside the class. Test scripts never touch raw `driver.find_element` calls directly. Instead, they interact only through safe, encapsulated methods.

```python
# File: Appium/pages/base_page.py
class BasePage:
    def __init__(self, driver):
        # Internal state is encapsulated within the class instance
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def click(self, locator):
        """Encapsulated click handling with explicit waits and retry logic."""
        try:
            element = self.wait.until(EC.element_to_be_clickable(locator))
            element.click()
        except StaleElementReferenceException:
            time.sleep(1)
            element = self.wait.until(EC.element_to_be_clickable(locator))
            element.click()
```

---

## 4. Inheritance

### Definition (14 words)
Inheritance allows a child class to inherit common attributes and methods from a parent.

### Real Project Implementation
All specific page objects (like [`LoginPage`](file:///D:/ElectreeFi/automation/Appium/pages/android/login_page.py#L5-L114), [`BottomNavPage`](file:///D:/ElectreeFi/automation/Appium/pages/android/bottom_nav.py#L6-L89), and [`ChargingStationPage`](file:///D:/ElectreeFi/automation/Appium/pages/android/charging_station_page.py#L5-L120)) inherit directly from [`BasePage`](file:///D:/ElectreeFi/automation/Appium/pages/base_page.py#L9-L83). They immediately get access to `find_element`, `click`, `send_keys`, `get_text`, and `is_displayed` without re-writing code.

```python
# Parent Class (Appium/pages/base_page.py)
class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def click(self, locator):
        ...

# Child Class 1 inheriting from BasePage
class LoginPage(BasePage):
    def submit_credentials(self, mobile):
        # Directly uses inherited self.click and self.send_keys
        self.send_keys(self.LOGIN_INPUT, mobile)
        self.click(self.LOGIN_SUBMIT_BTN)

# Child Class 2 inheriting from BasePage
class BottomNavPage(BasePage):
    def open_home(self):
        # Inherits the exact same click mechanism
        self.click(self.NAV_HOME)
```

---

## 5. Abstraction

### Definition (14 words)
Abstraction hides complex background implementation details and exposes only essential features to the user.

### Real Project Implementation
When a test calls `login_page.handle_initial_screens()`, the caller does not need to know about Google Play Service dialogues, multi-level OS notification permissions, language selection popups, or timeout exceptions. The complexity is abstracted into one simple method call.

```python
# File: Appium/pages/android/login_page.py
class LoginPage(BasePage):
    def handle_initial_screens(self):
        """Abstracts away complex multi-step dialog dismissals into one simple action."""
        # 1. Dismiss Google Smart Lock if present
        if self.is_displayed(self.GOOGLE_CANCEL_BTN, timeout=2):
            try:
                self.click(self.GOOGLE_CANCEL_BTN)
            except Exception:
                pass

        # 2. Skip Intro screens
        if self.is_displayed(self.INTRO_SKIP_BTN, timeout=2):
            try:
                self.click(self.INTRO_SKIP_BTN)
            except Exception:
                pass

        # 3. Handle Android runtime permissions
        if self.is_displayed(self.PERMISSION_WHILE_USING, timeout=2):
            try:
                self.click(self.PERMISSION_WHILE_USING)
            except Exception:
                pass
```

The test case simply calls:
```python
# The test author sees only the clean, high-level action
login_page.handle_initial_screens()
```

---

## 6. Polymorphism

### Definition (13 words)
Polymorphism allows different classes to execute the same method name with distinct behaviors.

### Real Project Implementation
In our framework, multiple page objects implement shared navigation or validation interfaces (such as `is_loaded()`, `handle_initial_screens()`, or dismiss popups). For example, dismissing popups takes on different behaviors depending on whether you are on [`LoginPage`](file:///D:/ElectreeFi/automation/Appium/pages/android/login_page.py) or [`BottomNavPage`](file:///D:/ElectreeFi/automation/Appium/pages/android/bottom_nav.py):

```python
# In BottomNavPage: dismisses wallet balance popup
class BottomNavPage(BasePage):
    def dismiss_popup(self):
        # Checks for and closes wallet credit dialog
        btns = self.driver.find_elements(AppiumBy.XPATH, "//*[@text='May be later']")
        if btns and btns[0].is_displayed():
            btns[0].click()

# In LoginPage: dismisses OS permissions and Google Smart Lock dialog
class LoginPage(BasePage):
    def dismiss_popup(self):
        # Checks for and closes OS account/permission prompts
        if self.is_displayed(self.GOOGLE_CANCEL_BTN, timeout=2):
            self.click(self.GOOGLE_CANCEL_BTN)

# Polymorphic usage across pages
pages = [LoginPage(driver), BottomNavPage(driver)]
for page in pages:
    page.dismiss_popup()  # Same method call, different underlying behaviors
```

---

## Summary Matrix

| OOP Concept | 10 to 15 Word Definition | Real File in Project |
| :--- | :--- | :--- |
| **Class** | A class is a reusable blueprint defining attributes and methods for creating objects. | [`Appium/pages/base_page.py`](file:///D:/ElectreeFi/automation/Appium/pages/base_page.py) |
| **Object** | An object is a specific runtime instance created from a class holding actual data. | [`Appium/tests/android/live/test_live_auth_pin.py`](file:///D:/ElectreeFi/automation/Appium/tests/android/live/test_live_auth_pin.py) |
| **Encapsulation** | Encapsulation binds data and methods together while restricting direct access to internal components. | [`Appium/pages/base_page.py`](file:///D:/ElectreeFi/automation/Appium/pages/base_page.py) |
| **Inheritance** | Inheritance allows a child class to inherit common attributes and methods from a parent. | [`Appium/pages/android/login_page.py`](file:///D:/ElectreeFi/automation/Appium/pages/android/login_page.py) |
| **Abstraction** | Abstraction hides complex background implementation details and exposes only essential features to the user. | [`Appium/pages/android/login_page.py`](file:///D:/ElectreeFi/automation/Appium/pages/android/login_page.py) |
| **Polymorphism** | Polymorphism allows different classes to execute the same method name with distinct behaviors. | [`Appium/pages/android/bottom_nav.py`](file:///D:/ElectreeFi/automation/Appium/pages/android/bottom_nav.py) |
