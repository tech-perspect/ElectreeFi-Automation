"""
Robot Framework Listener v2: Captures page screenshot at the end of EVERY test case
whether it PASSES or FAILS (so full evidence is recorded in outputdir & report.html).
"""

import re
import time
from robot.libraries.BuiltIn import BuiltIn

try:  # address bar with the page URL on every screenshot
    import os as _os, sys as _sys
    _here = _os.path.dirname(_os.path.abspath(__file__))
    if _here not in _sys.path:
        _sys.path.insert(0, _here)
    import url_bar_screenshot  # noqa: F401
except Exception:
    pass


class ScreenshotOnPassListener:
    ROBOT_LISTENER_API_VERSION = 2

    def __init__(self):
        self._counter = 0

    def end_test(self, name, attrs):
        self._counter += 1
        status = str(attrs.get("status", "UNKNOWN")).lower()
        safe_name = re.sub(r"[^A-Za-z0-9_-]+", "_", name).strip("_")[:48] or f"test_{self._counter}"
        filename = f"evidence_{self._counter:03d}_{status}_{safe_name}.png"
        try:
            bi = BuiltIn()
            sel = bi.get_library_instance("SeleniumLibrary")
            # Only capture if at least one browser driver is currently open
            if getattr(sel, "driver", None) is not None:
                bi.run_keyword("Capture Page Screenshot", filename)
        except Exception:
            # Pure API/DB tests or tests that already closed browser safely skip
            pass
