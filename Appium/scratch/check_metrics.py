from pathlib import Path
import re

c = Path("D:/ElectreeFi/appium/reports/report.html").read_text(encoding="utf-8")
print("Report File Size:", len(c), "bytes")

m_rate = re.search(r'<div class="donut-pct">(.*?)</div>', c)
if m_rate:
    print("Pass Rate:", m_rate.group(1))

m_total = re.search(r'<div class="kpi-number cyan">(.*?)</div>', c)
if m_total:
    print("Total Scenarios:", m_total.group(1))

m_passed = re.search(r'<div class="kpi-number pass">(.*?)</div>', c)
if m_passed:
    print("Passed Scenarios:", m_passed.group(1))

m_failed = re.search(r'<div class="kpi-number fail">(.*?)</div>', c)
if m_failed:
    print("Failed Scenarios:", m_failed.group(1))

m_api = re.search(r'<div class="kpi-number indigo">(.*?)</div>', c)
if m_api:
    print("API Calls Intercepted:", m_api.group(1))
