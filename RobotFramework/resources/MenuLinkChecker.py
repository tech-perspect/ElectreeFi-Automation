"""
Robot Framework keyword library: checks that every link in the ElectreeFi sidebar menu opens without error.

Links are requested with the logged-in browser session (see resources/js/check_menu_links.js).
Links whose direct request fails are re-checked by actually opening them in the browser.
Every broken link is opened and screenshotted, and the test fails with one line per broken link.
"""
import html
import json
import os
import re

from robot.api import logger
from robot.libraries.BuiltIn import BuiltIn

SCRIPT_PATH = os.path.join(os.path.dirname(__file__), "js", "check_menu_links.js")
ERROR_TEXT = re.compile(r"page not found|page can.t be found|resource cannot be found|server error in|"
                        r"runtime error|an unhandled exception|an error occurred while processing|"
                        r"http error \d{3}|404 not found|403 forbidden|401 unauthorized|400 bad request|"
                        r"bad gateway|service unavailable|gateway time-?out|internal server error|"
                        r"site can.t be reached|refused to connect|took too long to respond", re.I)

# Reads the real HTTP status of the page that is currently open (works across redirects to other hosts)
NAVIGATION_STATUS_JS = ("var n = performance.getEntriesByType('navigation')[0];"
                        "return n && n.responseStatus ? n.responseStatus : 0;")


class MenuLinkChecker:
    ROBOT_LIBRARY_SCOPE = "SUITE"

    def __init__(self):
        self.home_url = None

    @property
    def _selenium(self):
        return BuiltIn().get_library_instance("SeleniumLibrary")

    def remember_menu_home_page(self):
        """Stores the current page (with the sidebar menu) to return to between checks."""
        self.home_url = self._selenium.driver.current_url

    def get_sidebar_menu_group_ids(self):
        """Returns the ids of all top-level sidebar menu groups (SuperParent_*) on the current page."""
        return self._selenium.driver.execute_script(
            "return Array.from(document.querySelectorAll('a[id^=\"SuperParent_\"]')).map(function (a) { return a.id; });")

    def check_sidebar_menu_links(self, *group_ids, others=False):
        """Checks all links of the given SuperParent group ids.

        With others=True, checks every group NOT listed instead (catches newly added menus).
        """
        selector = ("OTHERS:" if others else "") + json.dumps(list(group_ids))
        self._check(selector, f"Menu group(s) {', '.join(group_ids)}", others)

    def check_sidebar_menu_page(self, *link_ids, others=False):
        """Checks the menu page(s) with the given link element ids (e.g. Parent_403).

        With others=True, checks every menu page NOT listed instead (catches pages added later).
        """
        selector = ("LINKS_OTHERS:" if others else "LINKS:") + json.dumps(list(link_ids))
        self._check(selector, f"Menu item(s) {', '.join(link_ids)}", others)

    def _check(self, selector, label, others):
        links = self._collect_and_request(selector)

        if not links and not others:
            raise AssertionError(f"{label} not found in the sidebar. "
                                 f"The page may have been removed or renamed; update this test.")
        if not links:
            logger.info("Nothing else found in the menu; every page is covered by its own test.")
            return

        for link in links:
            if link.get("status") == 0:
                self._recheck_by_opening(link)

        broken = [l for l in links if l.get("problem")]
        for i, link in enumerate(broken, start=1):
            self._screenshot_broken(link, i)
        self._return_home()
        self._log_table(links)

        if broken and len(links) == 1:
            l = broken[0]
            raise AssertionError(f"Menu page '{l['group']} > {l['name']}' does not open: {l['problem']} ({l['href']})")
        if broken:
            group = links[0]["group"] if len({l["group"] for l in links}) == 1 else "sidebar"
            lines = [f"- {l['group']} > {l['name']}: {l['problem']} ({l['href']})" for l in broken]
            raise AssertionError(f"{len(broken)} of {len(links)} '{group}' menu link(s) do not open correctly:\n"
                                 + "\n".join(lines))

    # ------------------------------------------------------------------ helpers

    def _collect_and_request(self, selector):
        driver = self._selenium.driver
        self._return_home()
        with open(SCRIPT_PATH, "r", encoding="utf-8") as f:
            script = f.read()
        driver.set_script_timeout(300)
        return json.loads(driver.execute_async_script(script, selector))

    def _recheck_by_opening(self, link):
        """The direct request failed (typically a redirect to another host); open the page for real and inspect it."""
        driver = self._selenium.driver
        base = self.home_url.split("/", 3)
        driver.get(f"{base[0]}//{base[2]}{link['href']}")
        title = driver.title or ""
        body = driver.execute_script("return document.body ? document.body.innerText.slice(0, 3000) : '';") or ""
        try:
            status = int(driver.execute_script(NAVIGATION_STATUS_JS) or 0)
        except Exception:
            status = 0
        current = driver.current_url
        link["finalUrl"] = current
        link["status"] = status or "unknown"
        where = "" if current.startswith(f"{base[0]}//{base[2]}") else f" after redirect to {current}"
        if status >= 400:
            link["problem"] = f"HTTP {status}{where}" + (f" ({title})" if title else "")
        elif "/Account/Login" in current and "/Account/Login" not in link["href"]:
            link["problem"] = "Redirected to login page"
        elif ERROR_TEXT.search(title) or ERROR_TEXT.search(body):
            link["problem"] = f"Error page shown{where}: {title or body[:120]}"
        elif not body.strip():
            link["problem"] = f"Blank page{where}"
        else:
            link["problem"] = None
            link["note"] = f"opened in the browser{where}"

    def _screenshot_broken(self, link, index):
        driver = self._selenium.driver
        base = self.home_url.split("/", 3)
        try:
            driver.get(f"{base[0]}//{base[2]}{link['href']}")
            safe = re.sub(r"[^A-Za-z0-9]+", "_", f"{link['group']}_{link['name']}").strip("_").lower()
            self._selenium.capture_page_screenshot(f"broken_link_{safe}_{index}.png")
        except Exception as err:
            logger.warn(f"Could not screenshot {link['href']}: {err}")

    def _sidebar_present(self, timeout):
        try:
            self._selenium.wait_until_page_contains_element("css:a[id^='SuperParent_']", timeout=timeout)
            return True
        except Exception:
            return False

    def _return_home(self):
        """Back to the page with the sidebar. If the session was lost (expired, or the same user logged in
        somewhere else and the CMS ended this session) log in again instead of failing every later test."""
        driver = self._selenium.driver
        if self.home_url and driver.current_url != self.home_url:
            driver.get(self.home_url)
        if self._sidebar_present("30s"):
            return
        where = driver.current_url
        reason = "redirected to the login page" if "/Account/Login" in where else f"sidebar missing on {where}"
        logger.console(f"\n[SESSION] CMS session lost ({reason}); logging in again and continuing.")
        BuiltIn().run_keyword("Login To Portal")
        if self.home_url:
            driver.get(self.home_url)
        if not self._sidebar_present("45s"):
            raise AssertionError(f"Sidebar menu not shown even after logging in again ({reason}). "
                                 f"Is the CMS up and does the test user still have menu access?")

    def _log_table(self, links):
        rows = "".join(
            f"<tr style='background:{'#fde2e2' if l.get('problem') else '#e7f7ec'}'>"
            f"<td>{html.escape(l['group'])}</td><td>{html.escape(l['name'])}</td>"
            f"<td>{html.escape(str(l.get('status')))}</td>"
            f"<td>{html.escape(l.get('problem') or l.get('note') or 'OK')}</td>"
            f"<td>{html.escape(l['href'])}</td></tr>"
            for l in links)
        logger.info("<table border='1' cellpadding='4' style='border-collapse:collapse'>"
                    "<tr><th>Menu group</th><th>Link</th><th>Status</th><th>Result</th><th>URL</th></tr>"
                    f"{rows}</table>", html=True)
        ok = sum(1 for l in links if not l.get("problem"))
        logger.console(f"\n[INFO] {ok} of {len(links)} menu link(s) open correctly.")
