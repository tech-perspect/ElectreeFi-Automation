import html
import json
import re
from pathlib import Path

report_file = Path("D:/ElectreeFi/appium/reports/pytest_report.html")
telemetry_dir = Path("D:/ElectreeFi/appium/reports/telemetry")

if report_file.exists():
    content = report_file.read_text(encoding="utf-8")
    m = re.search(r'data-jsonblob="([^"]+)"', content)
    if m:
        raw_json = html.unescape(m.group(1))
        data = json.loads(raw_json)
        tests = data.get("tests", {})
        print(f"Total tests found in jsonblob: {len(tests)}")
        
        for tid, tlist in tests.items():
            if not tlist:
                continue
            tinfo = tlist[0]
            res = tinfo.get("result", "")
            test_stem = tid.split("::")[-1].split("[")[0].strip()
            
            if res.lower() == "failed":
                log_text = tinfo.get("log", "")
                # Extract assertion error or failure lines
                clean_lines = [l.strip() for l in log_text.splitlines() if l.strip()]
                assertion_lines = [l for l in clean_lines if "assert " in l or l.startswith("AssertionError:") or l.startswith("E ")]
                summary_err = "\n".join(assertion_lines) if assertion_lines else "\n".join(clean_lines[-6:])
                
                print(f"FAILED: {test_stem}")
                print(f"  Summary Error: {summary_err[:120]}...")
                
                # Update latest telemetry json for this test
                matching_folders = sorted(telemetry_dir.glob(f"{test_stem}_*"), key=lambda p: p.stat().st_mtime, reverse=True)
                if matching_folders:
                    target_folder = matching_folders[0]
                    sfile = target_folder / "api_summary.json"
                    if sfile.exists():
                        try:
                            sdata = json.loads(sfile.read_text(encoding="utf-8"))
                            sdata["test_status"] = "FAILED"
                            sdata["error_message"] = summary_err
                            sdata["full_failure_log"] = log_text
                            sfile.write_text(json.dumps(sdata, indent=2), encoding="utf-8")
                            print(f"  -> Successfully updated {sfile.name} in {target_folder.name}")
                        except Exception as e:
                            print(f"  -> Error: {e}")
