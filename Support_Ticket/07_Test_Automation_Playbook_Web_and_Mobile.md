# 07 - Test Automation Playbook (Web CMS & Mobile Apps)

This playbook contains the exact automation locators, Page Object Models (POM), and executable test scripts for **Playwright (Web CMS)** and **Appium (Android & iOS)** to achieve 100% automated regression coverage.

---

## 1. Automation Locators Dictionary

### Web CMS Portal Locators (Playwright / Selenium)

| UI Component | Selector Strategy | Exact Value / Selector |
| :--- | :--- | :--- |
| **Support Menu Item** | ID / CSS | `#SuperParent_343` or `a.Support.parent_343` |
| **Support Requests Submenu** | ID / CSS | `#Parent_384` or `a[href*="/Support/AssistanceNew"]` |
| **Create Ticket Button** | Text / CSS | `a:has-text("+ Create"), button:has-text("+ Create")` |
| **Export Background Button** | CSS | `button.btn-danger:has-text("Export (Background)")` |
| **Status Card: Open** | XPath / Text | `//div[contains(@class, 'card')]//div[text()='Open']/preceding-sibling::div` |
| **Status Card: Beyond Target** | XPath / Text | `//div[contains(@class, 'card')]//div[text()='Beyond Target']/preceding-sibling::div` |
| **Ticket Rows in Table** | CSS | `table.table tbody tr` |
| **First Ticket Edit Link** | XPath | `//table.table//tbody//tr[1]//a[contains(text(), 'Edit')]` |
| **Detail Tab: Ticket Details** | CSS | `a.nav-link:has-text("Ticket Details")` |
| **Detail Tab: Attachments** | CSS | `a.nav-link:has-text("Attachments")` |
| **Detail Tab: Tracker** | CSS | `a.nav-link:has-text("Tracker")` |
| **Detail Tab: Assignment History** | CSS | `a.nav-link:has-text("Assignment History")` |
| **Detail Tab: Call Log** | CSS | `a.nav-link:has-text("Call Log")` |
| **Click To Call Button** | CSS / XPath | `button.btn-success:has-text("Click To Call")` |
| **Pause Ticket Button** | CSS | `button:has-text("Pause Ticket")` |
| **Resume Ticket Button** | CSS | `button:has-text("Resume Ticket")` |
| **SLA Consumption Bar** | CSS | `.progress-bar, [style*="SLA time consumed"]` |
| **File Input (Attachments)** | CSS | `input[type="file"]` |
| **Upload Button** | CSS | `button.btn-danger:has-text("Upload")` |

---

### Mobile App Locators (Android & iOS - Appium)

| UI Component | Android Locator (`appium:id`) | iOS Locator (`accessibility id`) |
| :--- | :--- | :--- |
| **Help & Support Nav** | `id=com.mahindra.chargein:id/nav_help_support` | `accessibility_id=help_and_support_menu` |
| **Raise Ticket Button** | `id=com.mahindra.chargein:id/btn_raise_ticket` | `accessibility_id=btn_raise_ticket` |
| **Category Radio/Picker** | `id=com.mahindra.chargein:id/radio_complaint` | `accessibility_id=category_complaint` |
| **Sub-Category Dropdown** | `id=com.mahindra.chargein:id/spinner_sub_category`| `accessibility_id=picker_sub_category` |
| **Station Search Input** | `id=com.mahindra.chargein:id/input_station_search`| `accessibility_id=txt_station_search` |
| **Station Auto-Suggest Item**| `xpath=//android.widget.TextView[@text="M&M testing"]` | `xpath=//XCUIElementTypeCell[contains(@name, "M&M testing")]` |
| **Remarks TextArea** | `id=com.mahindra.chargein:id/txt_remarks` | `accessibility_id=txt_remarks_input` |
| **Attach Document Button** | `id=com.mahindra.chargein:id/btn_attach_doc` | `accessibility_id=btn_attach_document` |
| **Consent: Authorised to Call**| `id=com.mahindra.chargein:id/chk_auth_call` | `accessibility_id=chk_authorized_to_call` |
| **Consent: Declaration** | `id=com.mahindra.chargein:id/chk_declaration` | `accessibility_id=chk_legal_declaration` |
| **Submit Ticket Button** | `id=com.mahindra.chargein:id/btn_submit_ticket` | `accessibility_id=btn_submit_ticket` |
| **Success Modal Ticket ID** | `id=com.mahindra.chargein:id/lbl_ticket_id` | `accessibility_id=lbl_success_ticket_id` |

---

## 2. Playwright Web Automation Script (Python)

Below is the production-ready script testing ticket navigation, SLA tracker inspection, and Click-to-Call logging:

```python
import pytest
from playwright.sync_api import sync_playwright, expect

BASE_URL = "https://web-chargein.m-devsecops.com"

def test_cms_support_ticket_flow():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        # Step 1: Login
        page.goto(f"{BASE_URL}/Account/Login")
        page.fill("#Username", "amit.sheoran")
        page.fill("#Password", "SecurePassword123!")
        page.click("button[type='submit']")
        page.wait_for_load_state("networkidle")

        # Step 2: Navigate to Support -> Support Requests
        page.click("#SuperParent_343")
        page.wait_for_selector("#Parent_384", state="visible")
        page.click("#Parent_384")
        
        # Step 3: Verify Dashboard Grid and Metric Cards
        expect(page).to_have_url(f"{BASE_URL}/Support/AssistanceNew?moc=2%7CsettingsMenuItems%7CNA%7CSupport%20Requests%7C384")
        open_count_card = page.locator("//div[text()='Open']/preceding-sibling::div")
        expect(open_count_card).to_be_visible()
        print(f"Open Tickets Count: {open_count_card.inner_text()}")

        # Step 4: Open Ticket Details for Ticket #973
        first_ticket_edit = page.locator("table tbody tr:has-text('973') >> a:has-text('Edit')")
        first_ticket_edit.click()
        page.wait_for_load_state("networkidle")

        # Step 5: Validate Details Tab Elements
        expect(page.locator("text=Ticket No : 973")).to_be_visible()
        expect(page.locator("button:has-text('Click To Call')")).to_be_visible()

        # Step 6: Validate Tracker Tab and SLA Countdown
        page.click("a:has-text('Tracker')")
        expect(page.locator("text=SLA Duration:")).to_be_visible()
        expect(page.locator("button:has-text('Pause Ticket')")).to_be_visible()

        # Step 7: Validate Attachments Tab
        page.click("a:has-text('Attachments')")
        expect(page.locator("button:has-text('Upload')")).to_be_visible()

        print("CMS Web automation scenario completed successfully.")
        context.close()
        browser.close()
```

---

## 3. Appium Mobile Automation Script (Python)

Below is the automated Appium script for the mobile end-user ticket creation flow:

```python
import time
from appium import webdriver
from appium.options.android import UiAutomator2Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_mobile_raise_ticket_flow():
    options = UiAutomator2Options()
    options.platform_name = "Android"
    options.device_name = "Samsung_Galaxy_S23"
    options.app_package = "com.mahindra.chargein"
    options.app_activity = "com.mahindra.chargein.ui.MainActivity"
    options.no_reset = True

    driver = webdriver.Remote("http://127.0.0.1:4723", options=options)
    wait = WebDriverWait(driver, 15)

    try:
        # Step 1: Open Help & Support
        wait.until(EC.element_to_be_clickable((By.ID, "com.mahindra.chargein:id/nav_help_support"))).click()
        
        # Step 2: Click Raise a Ticket
        wait.until(EC.element_to_be_clickable((By.ID, "com.mahindra.chargein:id/btn_raise_ticket"))).click()

        # Step 3: Select Category: Complaint -> Payments -> Others
        wait.until(EC.element_to_be_clickable((By.ID, "com.mahindra.chargein:id/radio_complaint"))).click()
        
        sub_cat_dropdown = driver.find_element(By.ID, "com.mahindra.chargein:id/spinner_sub_category")
        sub_cat_dropdown.click()
        wait.until(EC.element_to_be_clickable((By.XPATH, "//android.widget.TextView[@text='Payments']"))).click()

        issue_dropdown = driver.find_element(By.ID, "com.mahindra.chargein:id/spinner_issue_type")
        issue_dropdown.click()
        wait.until(EC.element_to_be_clickable((By.XPATH, "//android.widget.TextView[@text='Others']"))).click()

        # Step 4: Search & Select Station Name
        search_input = driver.find_element(By.ID, "com.mahindra.chargein:id/input_station_search")
        search_input.send_keys("M&M testing")
        wait.until(EC.element_to_be_clickable((By.XPATH, "//android.widget.TextView[contains(@text, 'M&M testing')]"))).click()

        # Step 5: Enter Remarks
        remarks_field = driver.find_element(By.ID, "com.mahindra.chargein:id/txt_remarks")
        remarks_field.send_keys("Amount debited ₹450 but session did not start. Please refund.")

        # Step 6: Select Both Consent Checkboxes
        driver.find_element(By.ID, "com.mahindra.chargein:id/chk_auth_call").click()
        driver.find_element(By.ID, "com.mahindra.chargein:id/chk_declaration").click()

        # Step 7: Submit Ticket
        driver.find_element(By.ID, "com.mahindra.chargein:id/btn_submit_ticket").click()

        # Step 8: Verify Success Modal
        success_label = wait.until(EC.visibility_of_element_located((By.ID, "com.mahindra.chargein:id/lbl_ticket_id")))
        print(f"Ticket Created Successfully! Displayed: {success_label.text}")
        assert "Ticket #" in success_label.text

    finally:
        driver.quit()
```

---

## 4. API End-to-End Contract & Payload Validation

Before UI automation, backend API contracts should be verified:

### Ticket Creation API (`POST /api/v1/support/tickets`)

**Sample Request Payload:**
```json
{
  "category": "Complaint",
  "sub_category": "Payments",
  "issue_type": "Others",
  "station_name": "M&M testing",
  "station_id": "STN-MH-4012",
  "charger_id": "MPCMH103",
  "remarks": "Amount debited ₹450 via UPI but charging session failed to start.",
  "is_call_authorized": true,
  "declaration_accepted": true,
  "source": "Mobile_Android",
  "app_version": "v3.4.1",
  "attachments": [
    {
      "file_name": "payment_debit_slip.png",
      "s3_key": "support/attachments/2026/11/19/debit_slip_9921.png",
      "file_size_bytes": 1420550
    }
  ]
}
```

**Sample Response (`201 Created`):**
```json
{
  "success": true,
  "message": "Ticket created successfully.",
  "data": {
    "ticket_id": 974,
    "status": "Open",
    "priority": "High",
    "sla_hours": 24,
    "sla_deadline": "2026-11-20T18:45:00Z",
    "created_at": "2026-11-19T18:45:00Z"
  }
}
```
