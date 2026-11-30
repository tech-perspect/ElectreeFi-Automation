"""
ElectreeFi Bug Listener (Robot Framework listener API v3)

Turns every failed test into a local bug folder with all the evidence needed
to draft a bug report:

    D:\\ElectreeFi\\Bugs\\BUG-001_Login_TC05\\
        raw.json             test info, executed steps, failure details, environment
        selenium-screenshot-N.png / other screenshots taken during the test
        failure_state.png    fallback screenshot (only if SeleniumLibrary took none)
        console.log          browser console entries captured at failure time
        run_log.html         Robot log of only this test, rebuilt with secrets masked

Usage:
    robot --listener D:\\ElectreeFi\\automation\\bug_logger\\BugListener.py ...

Set ELECTREEFI_BUGS_DIR to write bugs somewhere else (used for testing).
Tag a test with "nobug" to never create bugs for it.
"""

import base64
import hashlib
import html
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime

from robot.api import logger
from robot.libraries.BuiltIn import BuiltIn

BUGS_DIR = os.environ.get("ELECTREEFI_BUGS_DIR", r"D:\ElectreeFi\Bugs")
INDEX_FILE = "bugs_index.json"
SKIP_TAG = "nobug"
# Failures caused by the test environment, not the product (e.g. a client login guarded by reCAPTCHA)
NOT_A_BUG_PATTERN = re.compile(r"blocked by Google reCAPTCHA|Suite is in tests/\S+ but CLIENT is", re.I)
MASK = "********"
SECRET_VAR_PATTERN = re.compile(r"PASSWORD|PASSWD|SECRET|TOKEN|API_?KEY", re.I)
IMG_SRC_PATTERN = re.compile(r'src="([^"]+)"', re.I)
EMBEDDED_IMG_PATTERN = re.compile(r"^data:image/(png|jpe?g);base64,(.+)$", re.I | re.S)
SELENIUM_FAILURE_SHOT = re.compile(r"selenium-screenshot-\d+\.png$", re.I)
TEST_ID_PATTERN = re.compile(r"^\s*(TC[-_ ]?\d+)", re.I)

MODULE_NAMES = [
    ("login", "Login"),
    ("charging_station", "ChargingStation"),
    ("energy", "Energy"),
    ("alert", "Alert"),
    ("pos", "POS"),
    ("smoke", "Smoke"),
    ("menu_link", "MenuLinks"),
]


def _module_from_source(source):
    base = os.path.splitext(os.path.basename(str(source or "")))[0].lower()
    for key, name in MODULE_NAMES:
        if key in base:
            return name
    cleaned = re.sub(r"(electreefi_|_tests?$|^tests?_)", "", base)
    return "".join(p.title() for p in cleaned.split("_") if p) or "General"


def _now():
    return datetime.now().isoformat(timespec="seconds")


class BugListener:
    ROBOT_LISTENER_API_VERSION = 3

    def __init__(self):
        self.run_started = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.created_folders = []      # (folder, test full name)
        self.run_secrets = set()
        self.output_dir = None
        self._reset_test_state()

    # ------------------------------------------------------------------ state

    def _reset_test_state(self):
        self.in_test = False
        self.depth = 0
        self.steps = []
        self.screenshots = []          # ordered absolute paths logged during the test
        self.embedded_shots = []       # (ext, bytes) for EMBED screenshots
        self.console_entries = []
        self.failure_ctx = None
        self.fallback_png = None
        self.secrets = set()

    def _builtin(self):
        return BuiltIn()

    def _var(self, name, default=None):
        try:
            return self._builtin().get_variable_value(name, default)
        except Exception:
            return default

    def _mask(self, text):
        if text is None:
            return text
        text = str(text)
        for secret in self.secrets:
            text = text.replace(secret, MASK)
        return text

    def _collect_secrets(self):
        try:
            variables = self._builtin().get_variables()
        except Exception:
            return
        for name, value in variables.items():
            if SECRET_VAR_PATTERN.search(str(name)) and isinstance(value, str) and len(value) >= 3:
                self.secrets.add(value)
        self.run_secrets |= self.secrets

    def _resolve(self, arg):
        try:
            value = self._builtin().replace_variables(arg)
            return value if isinstance(value, str) else str(value)
        except Exception:
            return str(arg)

    # ------------------------------------------------------------- test hooks

    def start_test(self, data, result):
        self._reset_test_state()
        self.in_test = True
        self.output_dir = self._var("${OUTPUT DIR}", self.output_dir)
        self._collect_secrets()

    def start_keyword(self, data, result):
        self.depth += 1

    def end_keyword(self, data, result):
        if self.in_test and self.depth == 1 and len(self.steps) < 300:
            phase = {"SETUP": "setup", "TEARDOWN": "teardown"}.get(str(result.type), "test")
            self.steps.append({
                "phase": phase,
                "assign": [self._mask(a) for a in (data.assign or ())],
                "keyword": result.name,
                "args": [self._mask(self._resolve(a)) for a in (data.args or ())],
                "doc": (result.doc or "").split("\n")[0][:300],
                "status": result.status,
                "message": self._mask(result.message) if result.status == "FAIL" else "",
            })
        self.depth -= 1

    def end_library_keyword(self, data, implementation, result):
        # Defining this hook stops RF from calling end_keyword for library
        # keywords, so step tracking is forwarded explicitly.
        if self.in_test and result.status == "FAIL":
            self._capture_failure_context(result)
        self.end_keyword(data, result)

    def log_message(self, message):
        if not self.in_test or not getattr(message, "html", False):
            return
        for src in IMG_SRC_PATTERN.findall(message.message or ""):
            embedded = EMBEDDED_IMG_PATTERN.match(src)
            if embedded:
                ext = "jpg" if "jp" in embedded.group(1).lower() else "png"
                try:
                    self.embedded_shots.append((ext, base64.b64decode(embedded.group(2))))
                except Exception:
                    pass
                continue
            path = src if os.path.isabs(src) else os.path.join(self.output_dir or "", src)
            path = os.path.normpath(path)
            if path not in self.screenshots:
                self.screenshots.append(path)

    def _capture_failure_context(self, result):
        """Records page state at the moment a library keyword fails.

        The last failure wins: earlier failures may have been handled by
        'Run Keyword And Return Status' etc. and are not the real cause.
        """
        ctx = {
            "keyword": result.name,
            "library": getattr(result, "owner", None) and str(getattr(result.owner, "name", result.owner)),
            "args": [self._mask(a) for a in (result.args or ())],
            "message": self._mask(result.message),
            "page_url": None,
            "page_title": None,
            "captured_at": _now(),
        }
        try:
            selenium = self._builtin().get_library_instance("SeleniumLibrary")
            driver = selenium.driver
            ctx["page_url"] = driver.current_url
            ctx["page_title"] = driver.title
            try:
                self.fallback_png = driver.get_screenshot_as_png()
            except Exception:
                pass
            try:
                for entry in driver.get_log("browser"):
                    self.console_entries.append(entry)
            except Exception:
                pass
        except Exception:
            pass  # no browser open (e.g. failure before Open Browser)
        self.failure_ctx = ctx

    def end_test(self, data, result):
        try:
            if result.status == "FAIL" and SKIP_TAG not in [t.lower() for t in result.tags]:
                if NOT_A_BUG_PATTERN.search(result.message or ""):
                    logger.console(f"\n[BUG-LOGGER] No bug for '{result.name}': test environment blocker, not a product defect.")
                else:
                    self._create_bug(data, result)
        except Exception as err:
            logger.console(f"\n[BUG-LOGGER] Could not create bug for '{result.name}': {err}")
        finally:
            self._reset_test_state()

    def output_file(self, path):
        """Called after output.xml is written: build a masked per-test log for each bug.

        Robot's log.html shows keyword arguments (including passwords) in clear
        text, so it is never copied. Instead output.xml is masked and the failed
        test is re-rendered on its own with rebot.
        """
        if not self.created_folders:
            return
        try:
            with open(path, "r", encoding="utf-8") as f:
                xml = f.read()
        except Exception as err:
            logger.console(f"[BUG-LOGGER] Could not read {path}: {err}")
            return
        for secret in self.run_secrets:
            xml = xml.replace(secret, MASK).replace(html.escape(secret), MASK)
        fd, masked_xml = tempfile.mkstemp(suffix=".xml")
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(xml)
        try:
            for folder, full_name in self.created_folders:
                self._write_test_log(masked_xml, folder, full_name)
        finally:
            os.remove(masked_xml)

    def _write_test_log(self, masked_xml, folder, full_name):
        try:
            pattern = re.sub(r"([\[\]*?])", r"[\1]", full_name)
            env = dict(os.environ)
            env.pop("PYTHONIOENCODING", None)
            subprocess.run(
                [sys.executable, "-m", "robot.rebot", "--test", pattern,
                 "--log", os.path.join(folder, "run_log.html"),
                 "--report", "NONE", "--output", "NONE", masked_xml],
                capture_output=True, env=env, timeout=120,
            )
            if os.path.exists(os.path.join(folder, "run_log.html")):
                raw_path = os.path.join(folder, "raw.json")
                with open(raw_path, "r", encoding="utf-8") as f:
                    raw = json.load(f)
                raw["evidence"]["run_log"] = "run_log.html"
                with open(raw_path, "w", encoding="utf-8") as f:
                    json.dump(raw, f, indent=2, ensure_ascii=False)
        except Exception as err:
            logger.console(f"[BUG-LOGGER] Could not attach run log to {folder}: {err}")

    def close(self):
        if self.created_folders:
            logger.console(
                f"\n[BUG-LOGGER] {len(self.created_folders)} bug(s) created in {BUGS_DIR}. "
                f"Ask Claude to 'draft bugs' to write the reports."
            )

    # ------------------------------------------------------------- bug output

    def _next_bug_number(self, index):
        numbers = [0]
        if os.path.isdir(BUGS_DIR):
            for name in os.listdir(BUGS_DIR):
                m = re.match(r"BUG-(\d+)", name)
                if m:
                    numbers.append(int(m.group(1)))
        numbers += [int(b["bug_id"].split("-")[1]) for b in index if b.get("bug_id")]
        return max(numbers) + 1

    def _load_index(self):
        path = os.path.join(BUGS_DIR, INDEX_FILE)
        if os.path.exists(path):
            with open(path, "r", encoding="utf-8") as f:
                return json.load(f)
        return []

    def _save_index(self, index):
        path = os.path.join(BUGS_DIR, INDEX_FILE)
        tmp = path + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(index, f, indent=2, ensure_ascii=False)
        os.replace(tmp, path)

    def _fingerprint(self, suite_file, test_name, failing_keyword, message):
        normalized = re.sub(r"\d+", "#", message or "")[:300]
        key = "|".join([os.path.basename(suite_file or ""), test_name, failing_keyword or "", normalized])
        return hashlib.sha1(key.encode("utf-8")).hexdigest()[:12]

    def _create_bug(self, data, result):
        os.makedirs(BUGS_DIR, exist_ok=True)
        index = self._load_index()

        suite = data.parent
        suite_file = str(suite.source or data.source or "")
        module = _module_from_source(suite_file)
        id_match = TEST_ID_PATTERN.match(result.name)
        test_id = re.sub(r"[-_ ]", "", id_match.group(1)).upper() if id_match else "TC"

        number = self._next_bug_number(index)
        bug_id = f"BUG-{number:03d}"
        folder = os.path.join(BUGS_DIR, f"{bug_id}_{module}_{test_id}")
        os.makedirs(folder, exist_ok=False)

        # Evidence: screenshots logged during this test
        copied, failure_shot = [], None
        for path in self.screenshots:
            if os.path.exists(path):
                name = os.path.basename(path)
                shutil.copy2(path, os.path.join(folder, name))
                copied.append(name)
                if SELENIUM_FAILURE_SHOT.search(name):
                    failure_shot = name
        for i, (ext, blob) in enumerate(self.embedded_shots, start=1):
            name = f"embedded-screenshot-{i}.{ext}"
            with open(os.path.join(folder, name), "wb") as f:
                f.write(blob)
            copied.append(name)
        # Prefer a screenshot the test itself took (e.g. of the broken page) over the
        # page state captured at the failing keyword, which may already show another page.
        if not failure_shot and copied:
            failure_shot = copied[-1]
        if self.fallback_png:
            with open(os.path.join(folder, "failure_state.png"), "wb") as f:
                f.write(self.fallback_png)
            copied.append("failure_state.png")
            failure_shot = failure_shot or "failure_state.png"

        console_file = None
        if self.console_entries:
            console_file = "console.log"
            with open(os.path.join(folder, console_file), "w", encoding="utf-8") as f:
                for e in self.console_entries:
                    ts = datetime.fromtimestamp(e.get("timestamp", 0) / 1000).isoformat(timespec="seconds")
                    f.write(f"{ts} [{e.get('level')}] {self._mask(e.get('message'))}\n")

        ctx = self.failure_ctx or {}
        message = self._mask(result.message)
        fingerprint = self._fingerprint(suite_file, result.name, ctx.get("keyword"), message)
        duplicate_of = next((b["bug_id"] for b in index if b.get("fingerprint") == fingerprint), None)
        page_url = ctx.get("page_url")

        raw = {
            "bug_id": bug_id,
            "status": "raw",
            "created_at": _now(),
            "folder": folder,
            "fingerprint": fingerprint,
            "duplicate_of": duplicate_of,
            "test": {
                "module": module,
                "test_id": test_id,
                "test_name": result.name,
                "full_name": result.full_name,
                "documentation": self._mask(data.doc),
                "tags": list(result.tags),
                "suite_name": suite.name,
                "suite_file": suite_file,
                "suite_documentation": self._mask(suite.doc),
                "test_setup": data.setup.name if data.setup else None,
                "test_teardown": data.teardown.name if data.teardown else None,
                "started": str(result.start_time),
                "elapsed_seconds": round(result.elapsed_time.total_seconds(), 2),
            },
            "failure": {
                "message": message,
                "failing_keyword": ctx.get("keyword"),
                "failing_keyword_library": ctx.get("library"),
                "failing_keyword_args": ctx.get("args"),
                "low_level_message": ctx.get("message"),
                "page_url": page_url,
                "page_title": ctx.get("page_title"),
                "captured_at": ctx.get("captured_at"),
            },
            "environment": {
                "app_host": re.sub(r"^https?://([^/]+).*$", r"\1", page_url) if page_url else None,
                "base_url": self._var("${BASE_URL}"),
                "client": self._var("${CLIENT}"),
                "client_name": self._var("${CLIENT_NAME}"),
                "run_env_label": self._var("${RUN_ENV}"),
                "browser": self._var("${BROWSER}"),
                "headless": self._var("${HEADLESS}"),
                "run_started": self.run_started,
            },
            "steps": self.steps,
            "evidence": {
                "failure_screenshot": failure_shot,
                "screenshots": copied,
                "console_log": console_file,
                "run_log": None,
            },
            "sharepoint": {"item_id": None, "url": None, "logged_at": None},
        }
        with open(os.path.join(folder, "raw.json"), "w", encoding="utf-8") as f:
            json.dump(raw, f, indent=2, ensure_ascii=False)

        index.append({
            "bug_id": bug_id,
            "status": "raw",
            "module": module,
            "test_id": test_id,
            "test_name": result.name,
            "created_at": raw["created_at"],
            "run_started": self.run_started,
            "client": self._var("${CLIENT}"),
            "folder": folder,
            "fingerprint": fingerprint,
            "duplicate_of": duplicate_of,
            "title": None,
            "sharepoint_item_id": None,
        })
        self._save_index(index)
        self.created_folders.append((folder, result.full_name))

        dup = f" (same failure as {duplicate_of})" if duplicate_of else ""
        logger.console(f"\n[BUG-LOGGER] {bug_id} created for {module} {test_id}{dup} -> {folder}")
