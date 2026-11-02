import sys
from pathlib import Path
import re

c = Path("D:/ElectreeFi/appium/reports/report.html").read_text(encoding="utf-8")

def print_snippet(title_token):
    idx = c.find(title_token)
    if idx != -1:
        start = c.rfind('<div class="test-card"', 0, idx)
        next_card = c.find('<div class="test-card"', start + 25)
        snippet = c[start : next_card if next_card != -1 else start + 2500]
        clean_snippet = re.sub(r'data:image/[^"]+', 'data:image/...[BASE64]...', snippet)
        print("="*60)
        print(f"SNIPPET FOR {title_token}")
        print("="*60)
        sys.stdout.buffer.write(clean_snippet[:2500].encode('utf-8', errors='replace'))
        print("\n")

print_snippet("test_sanity_bottom_navigation_present")
