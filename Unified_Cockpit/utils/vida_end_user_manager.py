import os
import sys
from pathlib import Path
import time
import json
import re
import random
import openpyxl

sys.path.append(r"D:\ElectreeFi\automation\RobotFramework\resources")
try:
    import desktop_helper
    desktop_helper.enable_interactive_process_spawning()
except Exception:
    pass

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

EXCEL_PATH = r"D:\Vida\Prod End User Data\VIDA_Subscribe.xlsx"
LOGIN_URL = "https://charging.vidaworld.com/Account/Login"
MANAGE_USERS_URL = "https://charging.vidaworld.com/ServiceProvider/StaffInformation?moc=2%7CsettingsMenuItems%7COperationManagement%7CManageUsers%7C14"
COMPLETED_FILE = os.path.join(os.path.dirname(__file__), "vida_subscribe_completed_users.json")
SCREENSHOTS_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "static", "screenshots", "vida_prod")
os.makedirs(SCREENSHOTS_DIR, exist_ok=True)

def clean_username_for_display(email, customer_name=""):
    prefix = email.split("@")[0] if "@" in email else email
    # Trim all digits / numbers from prefix to avoid 'Invalid Display Name.(Only alphabets are allowed)'
    cleaned = re.sub(r'\d+', '', prefix)
    # Ensure only alphabetic characters are kept
    cleaned = re.sub(r'[^a-zA-Z]', '', cleaned)
    if len(cleaned) < 2 and customer_name:
        cleaned = re.sub(r'[^a-zA-Z]', '', customer_name)
    if len(cleaned) < 2:
        cleaned = "EndUser"
    return cleaned

# Cached parsed Excel data
_cached_excel_data = None
_cached_excel_mtime = 0

def get_completed_users():
    if os.path.exists(COMPLETED_FILE):
        try:
            with open(COMPLETED_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return {}
    return {}

def mark_user_completed(sno, notes="Record saved successfully.", vin=None, screenshot=None):
    completed = get_completed_users()
    key = str(sno)
    completed[key] = {
        "status": "DONE",
        "vin": vin or "",
        "updated_at": time.strftime("%Y-%m-%d %H:%M:%S"),
        "screenshot": screenshot or "",
        "notes": notes
    }
    if vin:
        completed[vin] = completed[key]
    try:
        with open(COMPLETED_FILE, "w", encoding="utf-8") as f:
            json.dump(completed, f, indent=2)
    except Exception as e:
        print(f"[WARN] Error saving completed user {sno}: {e}")

    # Also update in-memory cache
    global _cached_excel_data
    target_excel_row = None
    if _cached_excel_data:
        for r in _cached_excel_data:
            if r["sno"] == sno or (vin and r.get("vin") == vin):
                r["status"] = "DONE"
                r["updated_at"] = time.strftime("%Y-%m-%d %H:%M:%S")
                if screenshot:
                    r["screenshot"] = screenshot
                target_excel_row = r.get("excel_row")
                break

    # Also update Excel file (VIDA_Subscribe.xlsx)
    try:
        if os.path.exists(EXCEL_PATH):
            from openpyxl.styles import Font, PatternFill
            wb = openpyxl.load_workbook(EXCEL_PATH)
            try:
                sheet = wb.active
                row_idx = target_excel_row
                if not row_idx and vin:
                    for r in range(2, sheet.max_row + 1):
                        if str(sheet.cell(r, 6).value or "").strip().lower() == vin.strip().lower():
                            row_idx = r
                            break

                if row_idx and row_idx <= sheet.max_row:
                    # Column 17: VIN Subscription Status
                    c17 = sheet.cell(row=row_idx, column=17)
                    c17.value = "Subscribed"
                    c17.font = Font(name="Arial", size=10, bold=True, color="276A3C")
                    c17.fill = PatternFill(start_color="E2F0D9", end_color="E2F0D9", fill_type="solid")

                    # Column 18: Subscribed On
                    c18 = sheet.cell(row=row_idx, column=18)
                    c18.value = time.strftime("%Y-%m-%d %H:%M:%S")
                    c18.font = Font(name="Arial", size=10)

                    wb.save(EXCEL_PATH)
                    print(f"[EXCEL] Row {row_idx} (VIN: {vin}) marked Subscribed in {EXCEL_PATH}")
            finally:
                wb.close()
    except Exception as ex:
        print(f"[WARN] Could not sync Excel for S.No {sno} / VIN {vin}: {ex}")

def reset_all_records():
    global _cached_excel_data, _cached_excel_mtime
    # 1. Reset JSON completed users database
    try:
        with open(COMPLETED_FILE, "w", encoding="utf-8") as f:
            json.dump({}, f, indent=2)
        print(f"[RESET] Reset {COMPLETED_FILE} to empty {{}}")
    except Exception as e:
        print(f"[WARN] Could not reset completed file: {e}")

    # 2. Reset Excel file if needed (clear columns 17 and 18)
    try:
        if os.path.exists(EXCEL_PATH):
            wb = openpyxl.load_workbook(EXCEL_PATH)
            try:
                sheet = wb.active
                cleared_cnt = 0
                for r in range(2, sheet.max_row + 1):
                    c17 = sheet.cell(row=r, column=17)
                    c18 = sheet.cell(row=r, column=18)
                    if c17.value is not None or c18.value is not None:
                        c17.value = None
                        c18.value = None
                        cleared_cnt += 1
                if cleared_cnt > 0:
                    wb.save(EXCEL_PATH)
                    print(f"[RESET] Cleared subscription status for {cleared_cnt} rows in {EXCEL_PATH}")
            finally:
                wb.close()
    except Exception as ex:
        print(f"[WARN] Notice resetting Excel columns (file may be open): {ex}")

    # 3. Invalidate cache and reload all records fresh as READY
    _cached_excel_data = None
    _cached_excel_mtime = 0
    return load_excel_records(force_reload=True)

def load_excel_records(force_reload=False):
    global _cached_excel_data, _cached_excel_mtime
    if not os.path.exists(EXCEL_PATH):
        return []

    current_mtime = os.path.getmtime(EXCEL_PATH)
    if not force_reload and _cached_excel_data and current_mtime == _cached_excel_mtime:
        return _cached_excel_data

    completed = get_completed_users()
    wb = openpyxl.load_workbook(EXCEL_PATH, read_only=True)
    records = []
    seq_sno = 1
    try:
        sheet = wb.active
        for row_idx, row in enumerate(sheet.iter_rows(values_only=True), start=1):
            if row_idx == 1:
                continue
            vin = str(row[5] or "").strip()
            email = str(row[7] or "").strip()

            raw_phone = row[6]
            if isinstance(raw_phone, (int, float)):
                phone = str(int(raw_phone)).strip()
            elif raw_phone:
                phone = str(raw_phone).strip()
                if phone.endswith(".0"):
                    phone = phone[:-2]
            else:
                phone = ""

            model = str(row[8] or "").strip()
            days = str(row[9] or "").strip()
            customer_name = str(row[4] or "").strip()
            sub_status = str(row[16] or "").strip() if len(row) > 16 else ""

            if not vin and not email:
                continue

            username = clean_username_for_display(email, customer_name)
            status = "READY"
            updated_at = None
            screenshot = None

            if str(seq_sno) in completed:
                status = completed[str(seq_sno)].get("status", "DONE")
                updated_at = completed[str(seq_sno)].get("updated_at")
                screenshot = completed[str(seq_sno)].get("screenshot")
            elif vin in completed:
                status = completed[vin].get("status", "DONE")
                updated_at = completed[vin].get("updated_at")
                screenshot = completed[vin].get("screenshot")
            elif sub_status.lower() in ["subscribed", "done"]:
                status = "DONE"

            records.append({
                "sno": seq_sno,
                "excel_row": row_idx,
                "vin": vin,
                "email": email,
                "username": username,
                "phone": phone,
                "model": model,
                "days": days,
                "customer_name": customer_name,
                "cms_update": sub_status,
                "status": status,
                "updated_at": updated_at,
                "screenshot": screenshot
            })
            seq_sno += 1
    finally:
        wb.close()

    _cached_excel_data = records
    _cached_excel_mtime = current_mtime
    return records


class VidaSessionManager:
    def __init__(self):
        self.driver = None
        self.is_logged_in = False
        self.stop_requested = False

    def request_stop(self):
        self.stop_requested = True

    def reset_stop(self):
        self.stop_requested = False

    def check_stop(self):
        if self.stop_requested:
            raise InterruptedError("Execution stopped by user request.")

    def interruptible_sleep(self, seconds, step=0.2):
        end_time = time.time() + seconds
        while time.time() < end_time:
            self.check_stop()
            time.sleep(min(step, max(0.0, end_time - time.time())))
        self.check_stop()

    def wait_for(self, driver, timeout, condition, message=""):
        def _predicate(d):
            self.check_stop()
            return condition(d)
        return WebDriverWait(driver, timeout, poll_frequency=0.5).until(_predicate, message=message)

    def is_alive(self):
        if not self.driver:
            return False
        try:
            _ = self.driver.current_url
            return True
        except Exception:
            self.driver = None
            self.is_logged_in = False
            return False

    def get_or_create_driver(self, log_fn):
        if self.is_alive():
            try:
                curr = self.driver.current_url
                if "/Account/Login" not in curr:
                    log_fn("[SESSION] Active logged in Vida Chrome session detected. Reusing existing browser.")
                    return self.driver, False
            except Exception:
                pass

        # Check if an existing Chrome is already running on remote debugging port 9222
        try:
            import urllib.request
            resp = urllib.request.urlopen("http://127.0.0.1:9222/json/version", timeout=1)
            if resp.status == 200:
                log_fn("[SESSION] Detected existing Chrome on port 9222. Attaching session...")
                attach_opts = Options()
                attach_opts.add_experimental_option("debuggerAddress", "127.0.0.1:9222")
                self.driver = webdriver.Chrome(options=attach_opts)
                curr_url = self.driver.current_url
                if "/Account/Login" not in curr_url and "charging.vidaworld.com" in curr_url:
                    log_fn(f"[SESSION] Successfully attached to active Vida tab ({curr_url}).")
                    self.is_logged_in = True
                    return self.driver, False
                return self.driver, True
        except Exception:
            pass

        log_fn("[SESSION] Launching interactive Chrome session on user desktop (WinSta0\\Default)...")
        try:
            import desktop_helper
            desktop_helper.enable_interactive_process_spawning()
        except Exception as e:
            log_fn(f"[WARN] Desktop helper note: {e}")

        options = Options()
        options.add_argument("--start-maximized")
        options.add_argument("--disable-blink-features=AutomationControlled")
        options.add_argument("--remote-debugging-port=9222")
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        options.add_experimental_option("useAutomationExtension", False)
        options.add_experimental_option("detach", True)

        self.driver = webdriver.Chrome(options=options)
        self.is_logged_in = False
        return self.driver, True

    def login_one_time(self, log_fn):
        self.check_stop()
        driver, needs_login = self.get_or_create_driver(log_fn)
        if not needs_login and self.is_logged_in:
            return driver

        # Check if already past login
        try:
            if "/Account/Login" not in driver.current_url and "charging.vidaworld.com" in driver.current_url:
                log_fn(f"[LOGIN] Current page is already past login ({driver.current_url}). Session ready.")
                self.is_logged_in = True
                return driver
        except Exception:
            pass

        self.check_stop()
        log_fn(f"[LOGIN] Navigating to: {LOGIN_URL}")
        driver.get(LOGIN_URL)

        # Fill credentials
        self.wait_for(driver, 20, EC.presence_of_element_located((By.ID, "LoginId")))
        login_input = driver.find_element(By.ID, "LoginId")
        password_input = driver.find_element(By.ID, "password-field")

        login_input.clear()
        login_input.send_keys("amitvida123")
        log_fn("[LOGIN] Filled Username: amitvida123")

        password_input.clear()
        password_input.send_keys("Admin@123")
        log_fn("[LOGIN] Filled Password: Admin@123")

        log_fn("\n" + "=" * 60)
        log_fn(">>> PLEASE CLICK THE GOOGLE RECAPTCHA TICK BUTTON ON YOUR SCREEN <<<")
        log_fn("Script is actively waiting for reCAPTCHA tick click...")
        log_fn("=" * 60)

        recaptcha_solved = False
        for sec in range(180):
            self.check_stop()
            try:
                token = driver.execute_script("""
                    if (typeof grecaptcha !== 'undefined') {
                        var resp = grecaptcha.getResponse()
                        if (resp && resp.length > 0) return resp
                    }
                    var el = document.getElementById('g-recaptcha-response')
                    return el ? el.value : ''
                """)
                if token and len(token) > 0:
                    log_fn(f"[LOGIN] Google reCAPTCHA tick confirmed after {sec+1} seconds!")
                    recaptcha_solved = True
                    break
            except Exception:
                pass
            self.interruptible_sleep(1)

        self.check_stop()
        if not recaptcha_solved:
            raise RuntimeError("Timeout waiting for manual reCAPTCHA tick click")

        self.interruptible_sleep(1)
        log_fn("[LOGIN] Clicking Sign In button...")
        signin_btn = driver.find_element(By.XPATH, "//input[@type='button' and @value='Sign In']")
        driver.execute_script("arguments[0].click()", signin_btn)

        log_fn("[LOGIN] Waiting for redirect...")
        self.wait_for(driver, 30, lambda d: "/Account/Login" not in d.current_url)
        log_fn(f"[LOGIN] Successfully logged in! Current URL: {driver.current_url}")
        self.is_logged_in = True
        self.interruptible_sleep(3)
        return driver

    def update_single_user(self, user_record, log_fn):
        self.check_stop()
        sno = user_record["sno"]
        target_vin = user_record["vin"]
        target_email = user_record["email"]
        target_phone = str(user_record.get("phone", "")).strip()
        target_username = clean_username_for_display(target_email, user_record.get("customer_name", ""))

        log_fn("\n" + "=" * 65)
        log_fn(f"[START] Processing S.No {sno} | VIN: {target_vin}")
        log_fn(f"        Email: {target_email} | Phone: {target_phone} | Username: {target_username}")
        log_fn("=" * 65)

        driver = self.login_one_time(log_fn)
        self.check_stop()

        # 1. Navigate to Manage Users
        log_fn("[NAV] Navigating to Manage Users page...")
        driver.get(MANAGE_USERS_URL)
        self.interruptible_sleep(3)

        # 2. Switch to 'End Users' tab (#EndUser -> #tab_2)
        log_fn("[NAV] Switching to 'End Users' tab (#EndUser)...")
        self.wait_for(driver, 20, EC.presence_of_element_located((By.ID, "EndUser")))
        driver.execute_script("""
            var el = document.getElementById('EndUser')
            if (el) el.click()
            if (typeof window.jQuery !== 'undefined') {
                window.jQuery('#EndUser').tab('show')
            }
        """)
        self.interruptible_sleep(2)

        # 3. Check if End User Data loads. If not loaded, refresh page and click End Users tab again
        log_fn("[WAIT] Checking if End Users data loads on screen...")
        data_loaded = False
        for _ in range(8):
            self.check_stop()
            is_ready = driver.execute_script("""
                var rows = window.jQuery('#ManageEndUserDetails .k-grid-content tbody tr:not(.k-no-data)')
                var mask = window.jQuery('#tab_2 .k-loading-mask:visible')
                return mask.length === 0 && rows.length > 0
            """)
            if is_ready:
                data_loaded = True
                break
            self.interruptible_sleep(1)

        if not data_loaded:
            self.check_stop()
            log_fn("[NAV] Data not loaded yet. Refreshing the page and clicking End Users tab again as requested...")
            driver.refresh()
            self.interruptible_sleep(3)
            self.wait_for(driver, 20, EC.presence_of_element_located((By.ID, "EndUser")))
            driver.execute_script("""
                var el = document.getElementById('EndUser')
                if (el) el.click()
                if (typeof window.jQuery !== 'undefined') {
                    window.jQuery('#EndUser').tab('show')
                }
            """)
            self.interruptible_sleep(2)

        # Wait until End Users data is fully loaded on the page
        log_fn("[WAIT] Waiting on screen for End Users data to fully load and render rows...")
        row_count = 0
        first_row_sample = ""
        for sec in range(35):
            self.check_stop()
            res = driver.execute_script("""
                var g = window.jQuery('#ManageEndUserDetails').data('kendoGrid')
                var mask = window.jQuery('#tab_2 .k-loading-mask:visible')
                var rows = window.jQuery('#ManageEndUserDetails .k-grid-content tbody tr:not(.k-no-data)')
                if (mask.length > 0) return { ready: false, reason: 'mask visible' }
                if (rows.length === 0) return { ready: false, reason: 'zero rows' }
                var sample = rows.eq(0).text().trim().replace(/\\s+/g, ' ')
                return { ready: true, count: rows.length, sample: sample }
            """)
            if res and res.get("ready"):
                row_count = res.get("count", 0)
                first_row_sample = res.get("sample", "")[:65]
                log_fn(f"[NAV] End User data loaded on page ({row_count} rows rendered). Sample: {first_row_sample}")
                break
            self.interruptible_sleep(1)

        self.check_stop()
        if row_count == 0:
            raise RuntimeError("End Users grid data failed to load after page refresh and tab click")

        self.interruptible_sleep(2)

        # 4. Search user from the provided VIN using 'eq' filter
        log_fn(f"[SEARCH] Searching for VIN: {target_vin} in grid...")
        driver.execute_script("""
            var g = window.jQuery('#ManageEndUserDetails').data('kendoGrid')
            if (g) {
                g.dataSource.filter({ field: 'VINNumber', operator: 'eq', value: arguments[0] })
            }
        """, target_vin)

        self.interruptible_sleep(2)

        # Wait for filtered matching row to load
        log_fn(f"[WAIT] Waiting for matching row for VIN {target_vin} to appear...")
        matched = False
        matched_index = 0
        row_info = ""
        for attempt in range(30):
            self.check_stop()
            res = driver.execute_script("""
                var g = window.jQuery('#ManageEndUserDetails').data('kendoGrid')
                if (!g) return { ready: false, reason: 'grid missing' }
                
                var mask = window.jQuery('#tab_2 .k-loading-mask:visible')
                if (mask.length > 0) return { ready: false, reason: 'loading mask visible' }
                
                var view = g.dataSource.view()
                if (!view || view.length === 0) return { ready: false, reason: 'view empty' }
                
                var rows = window.jQuery('#ManageEndUserDetails .k-grid-content tbody tr:not(.k-no-data)')
                if (rows.length === 0) return { ready: false, reason: 'rows not rendered' }
                
                var target = arguments[0].toLowerCase()
                var i = 0
                while (i < view.length) {
                    var v = (view[i].VINNumber || '').toLowerCase()
                    if (v === target || view.length === 1) {
                        return {
                            ready: true,
                            index: i,
                            vin: view[i].VINNumber,
                            name: view[i].EmployeeDisplayName,
                            email: view[i].EmailID,
                            mobile: view[i].MobileNumber,
                            rowCount: rows.length
                        }
                    }
                    i++
                }
                return { ready: false, reason: 'vin not matched in view' }
            """, target_vin)
            if res and res.get("ready"):
                matched = True
                matched_index = res.get("index", 0)
                row_info = f"VIN: {res.get('vin')} | Name: {res.get('name')} | Mobile: {res.get('mobile')}"
                log_fn(f"[GRID] Found matching row on attempt {attempt+1}: {row_info}")
                break
            self.interruptible_sleep(1)

        self.check_stop()
        if not matched:
            raise RuntimeError(f"Could not locate matching row for VIN {target_vin} in End Users grid after waiting")

        # 5. Click on the Edit button
        log_fn(f"[GRID] Clicking Edit button for VIN {target_vin} (row index {matched_index})...")
        clicked_edit = driver.execute_script("""
            var rows = window.jQuery('#ManageEndUserDetails .k-grid-content tbody tr:not(.k-no-data)')
            var idx = arguments[0]
            var targetRow = rows.eq(idx)
            if (!targetRow.length) targetRow = rows.eq(0)
            
            var editBtn = targetRow.find('a.roleMenuCanEditAccess, a[onclick*="Edit"]').filter(function() {
                return $(this).text().indexOf('Edit') !== -1
            })
            if (editBtn.length) {
                editBtn[0].click()
                return true
            }
            return false
        """, matched_index)

        if not clicked_edit:
            raise RuntimeError(f"Edit button could not be clicked for VIN {target_vin}")

        # 6. Wait to open the edit page (LoadCPOEndUserEditForm)
        log_fn("[FORM] Waiting for Edit Page (LoadCPOEndUserEditForm) to open...")
        self.wait_for(driver, 30, lambda d: "LoadCPOEndUserEditForm" in d.current_url)
        log_fn(f"[FORM] Edit page loaded successfully: {driver.current_url}")

        # 7. Enter Email ID (#UpdatedEmail)
        log_fn(f"[EDIT] Entering Email ID: {target_email}...")
        email_el = self.wait_for(driver, 20, EC.presence_of_element_located((By.ID, "UpdatedEmail")))
        driver.execute_script("arguments[0].value = ''", email_el)
        email_el.clear()
        email_el.send_keys(target_email)
        driver.execute_script("""
            arguments[0].value = arguments[1]
            arguments[0].dispatchEvent(new Event('input', { bubbles: true }))
            arguments[0].dispatchEvent(new Event('change', { bubbles: true }))
        """, email_el, target_email)
        log_fn(f"[EDIT] Email ID field populated -> {target_email}")

        # 7B. Enter Mobile Number
        if target_phone:
            log_fn(f"[EDIT] Entering Mobile Number: {target_phone}...")
            mobile_found = False
            try:
                res_mob = driver.execute_script("""
                    var phoneVal = arguments[0];
                    var candidates = [
                        '#UpdatedMobileNumber',
                        '#MobileNumber',
                        '#UpdatedMobile',
                        '#UserMobileNumber',
                        '#ContactNumber',
                        'input[name="UpdatedMobileNumber"]',
                        'input[name="MobileNumber"]',
                        'input[name="UserMobileNumber"]',
                        'input[name="ContactNumber"]',
                        'input[name="MobileNo"]',
                        'input[id*="Mobile" i]',
                        'input[name*="Mobile" i]',
                        'input[id*="Phone" i]',
                        'input[name*="Phone" i]'
                    ];
                    for (var i = 0; i < candidates.length; i++) {
                        var el = document.querySelector(candidates[i]);
                        if (el && el.offsetParent !== null) {
                            el.focus();
                            el.value = phoneVal;
                            el.dispatchEvent(new Event('input', { bubbles: true }));
                            el.dispatchEvent(new Event('change', { bubbles: true }));
                            return { found: true, selector: candidates[i], val: el.value };
                        }
                    }
                    return { found: false };
                """, target_phone)
                if res_mob and res_mob.get("found"):
                    mobile_found = True
                    log_fn(f"[EDIT] Mobile Number field populated -> {target_phone} (selector: {res_mob.get('selector')})")
                else:
                    for sel_id in ["UpdatedMobileNumber", "MobileNumber", "UpdatedMobile", "UserMobileNumber"]:
                        try:
                            el_m = driver.find_element(By.ID, sel_id)
                            if el_m.is_displayed():
                                el_m.clear()
                                el_m.send_keys(target_phone)
                                driver.execute_script("arguments[0].dispatchEvent(new Event('change', { bubbles: true }))", el_m)
                                mobile_found = True
                                log_fn(f"[EDIT] Mobile Number field populated -> {target_phone} (By.ID '{sel_id}')")
                                break
                        except Exception:
                            continue
            except Exception as ex_m:
                log_fn(f"[WARN] Exception while updating mobile number: {ex_m}")

            if not mobile_found:
                log_fn(f"[WARN] Notice: Mobile number input element was not detected on Edit form for: {target_phone}")

        # 8. Enter Display Name / Username (#EmployeeDisplayName)
        log_fn(f"[EDIT] Entering Display Name: {target_username}...")
        name_el = self.wait_for(driver, 20, EC.presence_of_element_located((By.ID, "EmployeeDisplayName")))
        driver.execute_script("arguments[0].value = ''", name_el)
        name_el.clear()
        name_el.send_keys(target_username)
        driver.execute_script("""
            arguments[0].value = arguments[1]
            arguments[0].dispatchEvent(new Event('input', { bubbles: true }))
            arguments[0].dispatchEvent(new Event('change', { bubbles: true }))
        """, name_el, target_username)
        log_fn(f"[EDIT] Display Name field populated -> {target_username}")

        # 9. Make the 'Is Subscriber' toggle ON (#IsSubscriber)
        log_fn("[EDIT] Verifying and setting 'Is Subscriber' toggle to ON...")
        sub_chk = self.wait_for(driver, 20, EC.presence_of_element_located((By.ID, "IsSubscriber")))
        is_on = sub_chk.is_selected()
        log_fn(f"[EDIT] Current 'Is Subscriber' status: {is_on}")

        if not is_on:
            log_fn("[EDIT] Toggling 'Is Subscriber' switch to ON...")
            driver.execute_script("""
                var chk = document.getElementById('IsSubscriber')
                if (chk && !chk.checked) {
                    chk.checked = true
                    chk.dispatchEvent(new Event('change', { bubbles: true }))
                }
            """)
            self.interruptible_sleep(1)
            if not sub_chk.is_selected():
                slider = driver.find_element(By.XPATH, "//input[@id='IsSubscriber']/following-sibling::span | //label[contains(@class, 'switch')]")
                driver.execute_script("arguments[0].click()", slider)
                self.interruptible_sleep(1)

        final_sub = sub_chk.is_selected()
        log_fn(f"[EDIT] 'Is Subscriber' toggle confirmed ON: {final_sub}")

        # 10. Click the Submit button and handle any 'Email already exist.' issues
        current_email = target_email
        final_name = name_el.get_attribute("value")

        log_fn("\n" + "=" * 70)
        log_fn(f"[PREPARED] S.No {sno} (VIN: {target_vin}) FORM PREPARED ON SCREEN:")
        log_fn(f"  Target VIN:                 {target_vin}")
        log_fn(f"  Email ID:                   {current_email}")
        log_fn(f"  Mobile Number:              {target_phone}")
        log_fn(f"  Employee Display Name:      {final_name}")
        log_fn(f"  Is Subscriber Toggle ON:    {final_sub}")
        log_fn("=" * 70)

        popup_confirmed = False
        popup_message = ""
        success_screenshot_path = None
        max_email_retries = 5

        for retry_idx in range(max_email_retries):
            self.check_stop()
            log_fn("[SUBMIT] Locating and clicking the Submit button (#btnValidate)...")
            self.interruptible_sleep(1)
            submit_btn = self.wait_for(driver, 20, 
                EC.element_to_be_clickable((By.XPATH, "//button[@id='btnValidate' and contains(., 'Submit')] | //button[contains(@onclick, 'UserDetailsInsertUpdateDelete')]"))
            )
            driver.execute_script("arguments[0].scrollIntoView(true)", submit_btn)
            self.interruptible_sleep(1)
            driver.execute_script("arguments[0].click()", submit_btn)
            log_fn("[SUBMIT] Submit button clicked. Monitoring screen for confirmation modal containing BOTH 'User Profile' and 'Record saved successfully.'...")

            # 11. Monitor screen for response modal
            # STRICT REQUIREMENT: Must contain BOTH 'User Profile' AND 'Record saved successfully.'
            email_collision = False
            for attempt in range(30):
                self.check_stop()
                res = driver.execute_script("""
                    function checkModalHasBoth(txt) {
                        if (!txt) return false;
                        var lower = txt.toLowerCase();
                        return (lower.indexOf('user profile') !== -1) && (lower.indexOf('record saved successfully') !== -1);
                    }

                    // 1. Check all visible dialog and modal containers
                    var containers = window.jQuery('.modal:visible, .sweet-alert:visible, .swal2-container:visible, .swal2-modal:visible, .bootbox:visible, div[role="dialog"]:visible, div[role="alertdialog"]:visible, .k-window:visible');
                    for (var i = 0; i < containers.length; i++) {
                        var cText = containers.eq(i).text() || '';
                        if (checkModalHasBoth(cText)) {
                            return {
                                status: 'success',
                                text: cText.trim().replace(/\\s+/g, ' ')
                            };
                        }
                    }

                    // 2. Check all visible elements on screen
                    var elements = window.jQuery('div:visible, p:visible, span:visible, h2:visible, h3:visible, h4:visible');
                    for (var j = 0; j < elements.length; j++) {
                        var el = elements.eq(j);
                        if (el.is(':visible') && el.width() > 80 && el.height() > 40) {
                            var t = el.text() || '';
                            if (checkModalHasBoth(t)) {
                                return {
                                    status: 'success',
                                    text: t.trim().replace(/\\s+/g, ' ')
                                };
                            }
                        }
                    }

                    // 3. Document body innerText check
                    var bodyText = (document.body && document.body.innerText) ? document.body.innerText : '';
                    if (checkModalHasBoth(bodyText)) {
                        return {
                            status: 'success',
                            text: 'User Profile - Record saved successfully.'
                        };
                    }

                    // 4. Check for duplicate email conflict
                    var bodyLower = bodyText.toLowerCase();
                    if (bodyLower.indexOf('email already exist') !== -1 || bodyLower.indexOf('already exist') !== -1) {
                        var okBtn = window.jQuery('button:visible, a:visible, input[type="button"]:visible').filter(function() {
                            var bt = $(this).text().trim().toLowerCase();
                            return bt === 'ok';
                        });
                        if (okBtn.length) {
                            okBtn[0].click();
                            return { status: 'email_exists', clickedOk: true, msg: 'Email already exist.' };
                        }
                        return { status: 'email_exists', clickedOk: false, msg: 'Email already exist.' };
                    }

                    return { status: 'none' };
                """)

                if res and res.get("status") == "success":
                    popup_confirmed = True
                    popup_message = res.get("text", "User Profile: Record saved successfully.")
                    log_fn(f"[POPUP] Confirmation modal detected with BOTH 'User Profile' and 'Record saved successfully.'!")
                    log_fn(f"[POPUP] Modal Details: {popup_message}")
                    self.interruptible_sleep(0.6)

                    # Capture success screenshot while the modal containing BOTH messages is visible on screen
                    ts = time.strftime("%Y%m%d_%H%M%S")
                    ss_filename = f"vida_success_sno_{sno}_{target_vin}_{ts}.png"
                    ss_filepath = os.path.join(SCREENSHOTS_DIR, ss_filename)
                    ss_web_url = f"/static/screenshots/vida_prod/{ss_filename}"

                    log_fn(f"[SCREENSHOT] Capturing success evidence screenshot (with 'User Profile' and 'Record saved successfully.'): {ss_filename}...")
                    try:
                        driver.save_screenshot(ss_filepath)
                    except Exception as ss_ex:
                        log_fn(f"[ERROR] Exception during driver.save_screenshot: {ss_ex}")

                    if os.path.exists(ss_filepath) and os.path.getsize(ss_filepath) > 1000:
                        success_screenshot_path = ss_web_url
                        log_fn(f"[VERIFIED] Success screenshot captured and verified ({os.path.getsize(ss_filepath)} bytes): {ss_filename}")
                    else:
                        success_screenshot_path = None
                        log_fn(f"[ERROR] Success screenshot capture failed or file empty: {ss_filepath}")

                    # Dismiss the success popup by clicking 'Ok'
                    log_fn("[POPUP] Dismissing 'User Profile' modal with 'Ok' button...")
                    driver.execute_script("""
                        var okBtn = window.jQuery('.modal:visible, .sweet-alert:visible, .swal2-container:visible, .bootbox:visible, div[role="dialog"]:visible, body')
                            .find('button:visible, a:visible, input[type="button"]:visible')
                            .filter(function() {
                                var bt = $(this).text().trim().toLowerCase();
                                return bt === 'ok';
                            });
                        if (okBtn.length) {
                            okBtn[0].click();
                        }
                    """)
                    try:
                        ok_el = driver.find_element(By.XPATH, "//button[translate(normalize-space(), 'ok', 'OK')='OK'] | //input[translate(@value, 'ok', 'OK')='OK']")
                        driver.execute_script("arguments[0].click()", ok_el)
                    except Exception:
                        pass
                    break

                elif res and res.get("status") == "email_exists":
                    email_collision = True
                    dup_msg = res.get("msg", "Email already exist.")
                    log_fn(f"[WARN] Portal returned conflict: '{dup_msg}'")
                    if res.get("clickedOk"):
                        log_fn("[POPUP] Dismissed 'Email already exist.' popup with 'Ok' button.")
                    else:
                        try:
                            ok_el = driver.find_element(By.XPATH, "//button[translate(normalize-space(), 'ok', 'OK')='OK']")
                            driver.execute_script("arguments[0].click()", ok_el)
                        except Exception:
                            pass
                    break

                self.interruptible_sleep(1)

            if popup_confirmed:
                break

            if email_collision:
                # Add 2-3 random digits before @ in email
                rand_num = random.randint(10, 999)
                if "@" in target_email:
                    local_part, domain = target_email.split("@", 1)
                    current_email = f"{local_part}{rand_num}@{domain}"
                else:
                    current_email = f"{target_email}{rand_num}"

                log_fn(f"[RETRY {retry_idx+1}/{max_email_retries}] Modifying Email ID to resolve duplicate conflict: {current_email}...")
                self.interruptible_sleep(1)
                email_el = self.wait_for(driver, 15, EC.presence_of_element_located((By.ID, "UpdatedEmail")))
                driver.execute_script("arguments[0].value = ''", email_el)
                email_el.clear()
                email_el.send_keys(current_email)
                driver.execute_script("""
                    arguments[0].value = arguments[1];
                    arguments[0].dispatchEvent(new Event('input', { bubbles: true }));
                    arguments[0].dispatchEvent(new Event('change', { bubbles: true }));
                """, email_el, current_email)
                log_fn(f"[EDIT] Updated Email ID field with randomized email -> {current_email}")
                self.interruptible_sleep(1)
                continue

        self.check_stop()
        if not popup_confirmed:
            # Capture failure screenshot
            ts = time.strftime("%Y%m%d_%H%M%S")
            fail_filename = f"vida_failure_sno_{sno}_{target_vin}_{ts}.png"
            fail_filepath = os.path.join(SCREENSHOTS_DIR, fail_filename)
            try:
                driver.save_screenshot(fail_filepath)
                log_fn(f"[SCREENSHOT] Failure screenshot captured: {fail_filename}")
            except Exception:
                pass
            raise RuntimeError(f"Submit failed: Modal containing BOTH 'User Profile' and 'Record saved successfully.' was not displayed. Test case marked as FAILED.")

        # STRICT REQUIREMENT: Only mark as PASS / DONE if success screenshot was captured and verified!
        if not success_screenshot_path:
            raise RuntimeError(f"Success screenshot could not be captured or verified for S.No {sno} (VIN: {target_vin}). Test case marked as FAILED.")

        # Mark user as permanently completed with screenshot proof
        mark_user_completed(sno, notes=f"User Profile: Record saved successfully with email {current_email}", vin=target_vin, screenshot=success_screenshot_path)
        log_fn(f"[DONE] S.No {sno} (VIN: {target_vin}) successfully verified with screenshot and marked PASS (Email: {current_email}, Phone: {target_phone}).")
        self.interruptible_sleep(2)

        return {
            "sno": sno,
            "vin": target_vin,
            "email": current_email,
            "phone": target_phone,
            "username": final_name,
            "is_subscriber": final_sub,
            "screenshot": success_screenshot_path,
            "status": "DONE"
        }

# Global singleton
vida_session = VidaSessionManager()
