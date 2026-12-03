"""
Charge_IN Web CMS helper for the Sign Up end-to-end checks: delete an app End User by mobile number.

Steps (agreed with QA, 2026-12-03):
  1. Open https://web-chargein.m-devsecops.com/Account/Login and fill Login ID / Password.
  2. The page has a Google reCAPTCHA: a person ticks it by hand (the browser is headed and waits).
  3. Sign In.
  4-6. Manage CPO > Manage Users > End Users tab.
  7-10. Mobile Number column filter: type the number, press Filter.
  11. Exactly one row must match the number (its name is reported).
  12-16. Delete > comment "Test Delete" > Yes > "user deleted successfully." > Ok.

The browser session is kept for the whole pytest process, so the captcha is ticked once per run.
Credentials: CIA_CMS_URL / CIA_CMS_USER / CIA_CMS_PASSWORD, else the "chargein_web" entry of
test_env_config.json. No credentials are kept in this file.
"""
import atexit
import os
import time

def _env_config():
    """The 'chargein_web' entry of test_env_config.json (searched upwards from this file), or {}."""
    import json
    from pathlib import Path
    for p in Path(__file__).resolve().parents:
        f = p / "test_env_config.json"
        if f.is_file():
            try:
                return json.loads(f.read_text(encoding="utf-8")).get("environments", {}).get("chargein_web", {})
            except Exception:
                return {}
    return {}


_CFG = _env_config()
CMS_URL = (os.getenv("CIA_CMS_URL") or _CFG.get("url") or "https://web-chargein.m-devsecops.com").rstrip("/")
CMS_USER = os.getenv("CIA_CMS_USER") or _CFG.get("user_id", "")
CMS_PASSWORD = os.getenv("CIA_CMS_PASSWORD") or _CFG.get("password", "")
CAPTCHA_TIMEOUT = int(os.getenv("CIA_CMS_CAPTCHA_TIMEOUT", "300"))     # seconds a person has to tick the captcha
USERS_PATH = "/ServiceProvider/StaffInformation?moc=2%7CsettingsMenuItems%7CManageServiceProvider%7CStaffInformation%7C204"

_DRIVER = None


class CmsError(Exception):
    pass


def _by():
    from selenium.webdriver.common.by import By
    return By


def _visible(d, css, timeout=15):
    end = time.time() + timeout
    while time.time() < end:
        for e in d.find_elements(_by().CSS_SELECTOR, css):
            try:
                if e.is_displayed():
                    return e
            except Exception:
                pass
        time.sleep(0.4)
    return None


def _click(d, el):
    try:
        el.click()
    except Exception:
        d.execute_script("arguments[0].click();", el)


def _logged_in(d):
    return "/account/login" not in d.current_url.lower()


def session(log=print):
    """Return a logged-in Selenium driver (opens Chrome and waits for the captcha the first time)."""
    global _DRIVER
    if _DRIVER is not None:
        try:
            _DRIVER.current_url
            return _DRIVER
        except Exception:
            _DRIVER = None
    if not (CMS_USER and CMS_PASSWORD):
        raise CmsError("CMS credentials missing: set CIA_CMS_USER / CIA_CMS_PASSWORD.")
    from selenium import webdriver
    opts = webdriver.ChromeOptions()
    opts.add_argument("--start-maximized")
    opts.add_argument("--ignore-certificate-errors")
    d = webdriver.Chrome(options=opts)
    d.get(f"{CMS_URL}/Account/Login")
    user = _visible(d, "#LoginId", 30)
    if not user:
        d.quit()
        raise CmsError("CMS login page did not load (Login ID field not found).")
    user.clear(); user.send_keys(CMS_USER)
    pwd = d.find_element(_by().ID, "password-field")
    pwd.clear(); pwd.send_keys(CMS_PASSWORD)
    log(f"CMS: tick the reCAPTCHA in the Chrome window within {CAPTCHA_TIMEOUT}s (Sign In is pressed automatically).")
    end = time.time() + CAPTCHA_TIMEOUT
    while time.time() < end and not _logged_in(d):
        token = d.execute_script(
            "try{return (window.grecaptcha && grecaptcha.getResponse()) || "
            "(document.getElementById('CaptchaResponse')||{}).value || ''}catch(e){return ''}")
        if token:
            btn = _visible(d, "input[type=button][value='Sign In'], button.signin, #btnLogin", 5)
            if btn:
                _click(d, btn)
            for _ in range(30):
                if _logged_in(d):
                    break
                time.sleep(0.5)
            break
        time.sleep(1)
    if not _logged_in(d):
        d.quit()
        raise CmsError(f"CMS login not completed: the reCAPTCHA was not ticked within {CAPTCHA_TIMEOUT}s.")
    log("CMS: signed in.")
    _DRIVER = d
    atexit.register(close)
    return d


def close():
    global _DRIVER
    if _DRIVER is not None:
        try:
            _DRIVER.quit()
        except Exception:
            pass
        _DRIVER = None


def _open_end_users(d):
    # Steps 4-5: Manage CPO > Manage Users (falls back to the menu link's own URL)
    try:
        cpo = _visible(d, "a#SuperParent_202, a.ManageServiceProvider", 10)
        if cpo:
            _click(d, cpo); time.sleep(1)
        users = _visible(d, "a#Parent_204, a.StaffInformation", 5)
        if users:
            _click(d, users)
        else:
            d.get(CMS_URL + USERS_PATH)
    except Exception:
        d.get(CMS_URL + USERS_PATH)
    tab = _visible(d, "a#EndUser", 30)                       # step 6
    if not tab:
        raise CmsError("Manage Users page did not show the End Users tab.")
    _click(d, tab); time.sleep(2.5)


def _masked(mobile):
    """The grid shows numbers masked, e.g. 9025092760 -> 9025XXX760."""
    return f"{mobile[:4]}XXX{mobile[-3:]}"


def _matches(row_text, mobile):
    return mobile in row_text or _masked(mobile) in row_text


def _grid_rows(d):
    rows = []
    for tr in d.find_elements(_by().CSS_SELECTOR, "#ManageEndUserDetails tbody tr, #tab_2 .k-grid tbody tr"):
        try:
            if tr.is_displayed() and tr.text.strip():
                rows.append(tr)
        except Exception:
            pass
    return rows


def _filter_mobile(d, mobile):
    By = _by()
    heads = [th for th in d.find_elements(By.CSS_SELECTOR, "#tab_2 th")
             if "mobile" in ((th.get_attribute("data-title") or "") + " " + th.text).lower()]
    if not heads:
        raise CmsError("End Users grid has no Mobile Number column.")
    flt = heads[0].find_elements(By.CSS_SELECTOR, "a.k-grid-filter")
    if not flt:
        raise CmsError("Mobile Number column has no filter icon.")
    _click(d, flt[0])                                       # step 7
    box = _visible(d, ".k-filter-menu input.k-textbox, .k-animation-container input.k-textbox", 10)   # step 8
    if not box:
        raise CmsError("Mobile Number filter box did not open.")
    box.clear(); box.send_keys(mobile)                      # step 9
    btn = _visible(d, ".k-filter-menu button[type=submit].k-primary, .k-animation-container button[type=submit]", 5)
    if not btn:
        raise CmsError("Filter button not found in the Mobile Number filter.")
    _click(d, btn)                                          # step 10
    time.sleep(3)
    seen, out = set(), []
    for r in _grid_rows(d):
        if _matches(r.text, mobile) and r.id not in seen:
            seen.add(r.id); out.append(r)
    return out


def find_end_user(mobile, log=print):
    """Return the End Users grid row text for this mobile number, or '' when no user has it."""
    d = session(log)
    _open_end_users(d)
    rows = _filter_mobile(d, mobile)
    return rows[0].text.replace("\n", " | ") if rows else ""


def delete_end_user(mobile, allowed, comment="Test Delete", log=print):
    """Delete the app End User with this mobile number. `allowed` is the explicit set of numbers the owner
    approved for deletion (QA: only the tester's own number); any other number is refused before the CMS opens.
    Returns (status, message, row_text): status True = deleted, None = no such user, False = failed."""
    if not mobile or mobile not in set(allowed or ()):
        return False, f"Refused: {mobile} is not an approved test number for CMS deletion.", ""
    d = session(log)
    _open_end_users(d)
    rows = _filter_mobile(d, mobile)                        # step 11: verify the right user
    if not rows:
        return None, f"No End User with mobile {mobile} in the CMS.", ""
    if len(rows) > 1:
        return False, f"{len(rows)} End Users match {mobile}; refusing to delete.", ""
    row = rows[0]
    row_text = row.text.replace("\n", " | ")
    links = row.find_elements(_by().CSS_SELECTOR, "a.roleMenuCanDeleteAccess")
    if not links:
        return False, "The matching row has no Delete link (no delete permission?).", row_text
    _click(d, links[0])                                     # step 12
    note = _visible(d, "textarea.ConfirmComment", 10)
    if not note:
        return False, "Delete confirmation did not open (no comment box).", row_text
    note.clear(); note.send_keys(comment)                   # step 13
    yes = [b for b in d.find_elements(_by().CSS_SELECTOR, "button#okButton, button.alertButtons")
           if b.is_displayed() and b.text.strip().lower() == "yes"]
    if not yes:
        return False, "Yes button not found on the delete confirmation.", row_text
    _click(d, yes[0])                                       # step 14
    msg_el = None
    end = time.time() + 15
    while time.time() < end and not msg_el:
        for p in d.find_elements(_by().CSS_SELECTOR, "p.messagePara"):
            if p.is_displayed() and p.text.strip():
                msg_el = p
        time.sleep(0.5)
    msg = msg_el.text.strip() if msg_el else ""
    for b in d.find_elements(_by().CSS_SELECTOR, "button#okButton, button.alertButtons"):   # step 16
        if b.is_displayed() and b.text.strip().lower() == "ok":
            _click(d, b)
            break
    if "deleted successfully" in msg.lower():               # step 15
        return True, msg, row_text
    return False, f"CMS did not confirm the delete (message: {msg or 'none'}).", row_text
