from pathlib import Path
c = Path("D:/ElectreeFi/appium/reports/report.html").read_text(encoding="utf-8")
print("Report size (bytes):", len(c))

removed_titles = [
    "Principal Quality Architect",
    "Enterprise Mobile Automation Lead",
    "30+ Yrs QA Engineering Leadership",
    "Governance: Meta / Google / Apple Tier"
]
for t in removed_titles:
    print(f"Contains '{t}':", t in c)

expected_sections = [
    "Test Case Identifier",
    "Why This Test Case Failed",
    "Pre-requisites",
    "Expected Result",
    "Actual Result",
    "Failure Root Cause Analysis"
]
for s in expected_sections:
    print(f"Contains '{s}':", s in c)
