"""
ElectreeFi CMS (web) automation with Selenium - Phase 2.

Known from read-only inspection of https://ev.electreefi.com:
  login: #LoginId, #password-field, input[type=button][value='Sign In']
  Manage Users: /ServiceProvider/StaffInformation, tab a#EndUser, Kendo grid #ManageStaffDetails
  (server filtering on MobileNumber), row action a.roleMenuCanDeleteAccess -> UpdateStatusUserById(id,'3','deleted'),
  confirmation textarea.ConfirmComment.
"""
import os
import time
from pathlib import Path

from selenium import webdriver
from selenium.webdriver.common.by import By

from config import config  # noqa: F401  (loads .env)


def _add_url_bar(path, driver):
    """Draws the Chrome-style address bar (page URL) on the screenshot; shared helper of the Robot suite."""
    try:
        import sys
        root = Path(__file__).resolve().parents[2]
        for cand in (root / "RobotFramework" / "resources", root / "resources"):
            if (cand / "url_bar_screenshot.py").is_file() and str(cand) not in sys.path:
                sys.path.insert(0, str(cand))
        from url_bar_screenshot import add_url_bar
        add_url_bar(path, driver.current_url)
    except Exception:
        pass


class CMSError(Exception):
    pass


def protected_mobiles():
    """Accounts the CMS helper must never delete (read at call time so Test Data edits apply)."""
    return {m for m in (os.getenv(k, "") for k in ("EF_USER_MOBILE", "EF_CORP_MOBILE", "EF_NEWUSER_MOBILE",
            "EF_CAPTIVE_MOBILE", "EF_NONCAPTIVE_MOBILE", "EF_SUB_MOBILE", "EF_POSTPAY_MOBILE", "EF_NOPIN_MOBILE")) if m}


class CMS:
    def __init__(self, base_url, user, password, artifacts: Path, emit, headless=False):
        self.base = base_url.split("/Account")[0].rstrip("/")
        self.user, self.password, self.art, self.emit = user, password, artifacts, emit
        opts = webdriver.ChromeOptions()
        if headless:
            opts.add_argument("--headless=new")
        opts.add_argument("--window-size=1500,950")
        self.d = webdriver.Chrome(options=opts)
        self.d.implicitly_wait(4)
        self.n = 0

    def shot(self, name):
        self.n += 1
        self.art.mkdir(parents=True, exist_ok=True)
        p = str(self.art / f"cms_{self.n:02d}_{name}.png")
        self.d.save_screenshot(p)
        _add_url_bar(p, self.d)

    def close(self):
        try:
            self.d.quit()
        except Exception:
            pass

    def login(self):
        self.emit(f"   🌐 [CMS] Opening {self.base} and signing in as {self.user}")
        self.d.get(self.base + "/Account/Login")
        self.d.find_element(By.ID, "LoginId").send_keys(self.user)
        self.d.find_element(By.ID, "password-field").send_keys(self.password)
        self.d.find_element(By.CSS_SELECTOR, "input[type=button][value='Sign In']").click()
        for _ in range(20):
            time.sleep(1)
            if "/Account/Login" not in self.d.current_url:
                self.shot("logged_in")
                return
        self.shot("login_failed")
        raise CMSError("CMS login failed (still on the login page) - check CMS credentials in .env.")

    def open_end_users(self):
        self.emit("   🌐 [CMS] Manage Users -> End Users")
        self.d.get(self.base + "/ServiceProvider/StaffInformation")
        time.sleep(4)
        tab = self.d.find_element(By.ID, "EndUser")
        for attempt in (lambda: tab.click(),
                        lambda: self.d.execute_script("arguments[0].click();", tab),
                        lambda: self.d.execute_script("bootstrap.Tab.getOrCreateInstance(arguments[0]).show();", tab),
                        lambda: self.d.execute_script("$(arguments[0]).tab('show');", tab)):
            try:
                attempt()
            except Exception:
                continue
            time.sleep(4)
            if tab.get_attribute("aria-selected") == "true":
                break
        self.shot("end_users")
        if tab.get_attribute("aria-selected") != "true":
            self.emit("   ⚠️ [CMS] End Users tab did not report as selected - searching the visible grid")

    def _grid_id(self):
        return self.d.execute_script(
            "var g=$('.tab-pane.active .k-grid:visible').first(); if(!g.length) g=$('.k-grid:visible').first(); return g.attr('id');")

    def find_users(self, mobile):
        gid = self._grid_id()
        if not gid:
            raise CMSError("No user grid visible on Manage Users.")
        self.d.execute_script(
            "$('#'+arguments[0]).data('kendoGrid').dataSource.filter({field:'MobileNumber',operator:'contains',value:arguments[1]});",
            gid, mobile)
        time.sleep(4)
        rows = self.d.execute_script("""
            var ds=$('#'+arguments[0]).data('kendoGrid').dataSource;
            return ds.view().map(function(r){return {uid:r.uid, name:r.EmployeeDisplayName,
                mobile:(r.DecryptedMobileNumber||r.MobileNumber||'')+'', role:r.RoleName, status:r.StatusName,
                endUser:r.IsEndUser};});""", gid)
        self.shot(f"search_{mobile}")
        return gid, [r for r in rows if mobile in r["mobile"].replace(" ", "")]

    def delete_user(self, mobile, comment="Deleted by automation after sign-up test"):
        if mobile in protected_mobiles():
            raise CMSError(f"Refusing to delete protected test account {mobile}.")
        gid, matches = self.find_users(mobile)
        if not matches:
            raise CMSError(f"User with mobile {mobile} not found in CMS End Users.")
        if len(matches) > 1:
            raise CMSError(f"{len(matches)} users match {mobile} - refusing to delete ambiguously: {matches}")
        m = matches[0]
        self.emit(f"   🗑️ [CMS] Deleting '{m['name']}' ({m['mobile']}, {m['role']}, {m['status']})")
        row = self.d.find_element(By.CSS_SELECTOR, f"#{gid} tr[data-uid='{m['uid']}']")
        row.find_element(By.CSS_SELECTOR, "a.roleMenuCanDeleteAccess").click()
        time.sleep(2)
        box = next((t for t in self.d.find_elements(By.CSS_SELECTOR, "textarea.ConfirmComment") if t.is_displayed()), None)
        if box is None:
            self.shot("no_confirm_box")
            raise CMSError("Delete confirmation comment box did not appear.")
        box.send_keys(comment)
        self.shot("confirm_dialog")
        confirm = None
        for b in self.d.find_elements(By.CSS_SELECTOR, "button, input[type=button], a.btn"):
            label = (b.text or b.get_attribute("value") or "").strip().lower()
            if b.is_displayed() and label in ("yes", "confirm", "ok", "submit", "delete", "proceed"):
                confirm = b
                break
        if confirm is None:
            raise CMSError("Confirm button not found in the delete dialog.")
        confirm.click()
        time.sleep(4)
        self.shot("after_delete")
        page = self.d.find_element(By.TAG_NAME, "body").text
        _, still = self.find_users(mobile)
        if any(s["status"] and "delet" not in str(s["status"]).lower() for s in still):
            raise CMSError(f"User {mobile} is still listed after delete (status: {[s['status'] for s in still]}).")
        msg = next((ln for ln in page.splitlines() if "success" in ln.lower() or "deleted" in ln.lower()), "")
        return msg or "user no longer listed"
