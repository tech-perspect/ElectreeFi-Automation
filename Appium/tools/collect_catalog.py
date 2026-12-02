"""
Collects the runnable pytest catalog (node id, file, function, docstring, markers) and
prints it as JSON on the last stdout line. Used by the Cockpit "Sync Appium tests from code".

    python Appium/tools/collect_catalog.py tests/android/staging tests/ios
"""
import json
import os
import sys
from pathlib import Path

import pytest

APPIUM_DIR = Path(__file__).resolve().parent.parent
SKIP_MARKS = {"parametrize", "usefixtures", "filterwarnings", "skip", "skipif", "xfail", "timeout", "flaky"}


class _Collector:
    def __init__(self):
        self.items = []

    def pytest_collection_modifyitems(self, items):
        for it in items:
            fn = getattr(it, "function", None)
            doc = (getattr(fn, "__doc__", None) or "").strip()
            rel = Path(str(it.fspath)).resolve().relative_to(APPIUM_DIR).as_posix()
            self.items.append({
                "nodeid": it.nodeid,
                "file": rel,
                "function": getattr(fn, "__name__", it.name),
                "name": it.name,
                "doc": doc[:1500],
                "markers": sorted({m.name for m in it.iter_markers()} - SKIP_MARKS),
            })


if __name__ == "__main__":
    os.chdir(APPIUM_DIR)
    paths = sys.argv[1:] or ["tests/android/staging", "tests/ios"]
    c = _Collector()
    rc = pytest.main(["--collect-only", "-q", "-p", "no:cacheprovider", *paths], plugins=[c])
    print(json.dumps({"rc": int(rc), "items": c.items}))
