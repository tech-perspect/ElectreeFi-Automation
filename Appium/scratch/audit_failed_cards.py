from pathlib import Path
import re, json

c = Path("D:/ElectreeFi/appium/reports/report.html").read_text(encoding="utf-8")

failed_tests = [
    "test_sanity_bottom_navigation_present",
    "test_sanity_user_profile_info",
    "test_sanity_app_version",
    "test_navigate_to_more_screen"
]

print("="*60)
print("AUDITING FAILED TEST CASES IN GENERATED REPORT:")
print("="*60)

for ft in failed_tests:
    idx = c.find(f"Test Case Identifier: {ft}")
    if idx != -1:
        block = c[idx:idx+2500]
        # extract test title
        m_title = re.search(r'<h3 class="spec-title">(.*?)</h3>', block)
        m_actual = re.search(r'🔍 Actual Result.*?<div class="val-text">(.*?)</div>', block, re.DOTALL)
        m_why = re.search(r'Why This Test Case Failed:.*?<div class="msg">(.*?)</div>', block, re.DOTALL)
        
        title = m_title.group(1) if m_title else "N/A"
        actual = m_actual.group(1).strip() if m_actual else "N/A"
        why = m_why.group(1).strip() if m_why else "N/A"
        
        print(f"\n[Test ID]: {ft}")
        print(f"  Title: {title}")
        print(f"  Actual Result: {actual[:120]}")
        print(f"  Why it Failed: {why[:120]}...")
