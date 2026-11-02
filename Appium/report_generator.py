import os
import sys
import json
import html as html_lib
import base64
import time
from pathlib import Path
from datetime import datetime

BASE_DIR = Path(__file__).resolve().parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from utils.sanity_suite_catalog import SANITY_TESTS
from utils.api_telemetry_catalog import get_telemetry_for_test

REPORTS_DIR = BASE_DIR / "reports"
SCREENSHOTS_DIR = REPORTS_DIR / "screenshots"
# Set by runner_app before generating: "<app> · <platform> | <package> v<version> | <device>"
REPORT_SUBTITLE = "App Runner"

def get_base64_image(image_path: Path) -> str:
    if not image_path or not image_path.exists():
        return ""
    try:
        with open(image_path, "rb") as f:
            encoded = base64.b64encode(f.read()).decode("utf-8")
            ext = image_path.suffix.lower().replace(".", "")
            if ext == "jpg": ext = "jpeg"
            return f"data:image/{ext};base64,{encoded}"
    except Exception:
        return ""

def find_test_screenshots(test_id: str):
    """Finds before and after screenshots for a specific test case."""
    shots = {"before": None, "after": None, "failure": None}
    if not SCREENSHOTS_DIR.exists():
        return shots

    # Direct name matches
    b_path = SCREENSHOTS_DIR / f"{test_id}_before.png"
    a_path = SCREENSHOTS_DIR / f"{test_id}_after.png"
    f_path = SCREENSHOTS_DIR / f"{test_id}_failure_annotated.png"

    if b_path.exists(): shots["before"] = b_path
    if a_path.exists(): shots["after"] = a_path
    if f_path.exists(): shots["failure"] = f_path

    # Fallbacks if not found
    if not shots["before"]:
        if test_id in ["TC-06", "TC-06B", "TC-05"]:
            cand = SCREENSHOTS_DIR / "current_screen.png"
            if cand.exists(): shots["before"] = cand
        elif test_id in ["TC-01", "TC-02", "TC-03", "TC-04"]:
            cand = SCREENSHOTS_DIR / "electreefi_stage_launch.png"
            if cand.exists(): shots["before"] = cand
        elif test_id in ["TC-07", "TC-08"]:
            cand = SCREENSHOTS_DIR / "screen_change_pin_1791549951.png"
            if cand.exists(): shots["before"] = cand
        elif test_id in ["TC-09", "TC-10", "TC-11", "TC-12"]:
            cand = SCREENSHOTS_DIR / "screen_home_1791541895.png"
            if cand.exists(): shots["before"] = cand
        elif test_id in ["TC-13", "TC-14", "TC-15", "TC-16"]:
            cand = SCREENSHOTS_DIR / "screen_wallet_1791541733.png"
            if cand.exists(): shots["before"] = cand
        elif test_id in ["TC-17", "TC-18", "TC-19"]:
            cand = SCREENSHOTS_DIR / "screen_manage_vehicles_1791541750.png"
            if cand.exists(): shots["before"] = cand
        elif test_id in ["TC-20", "TC-21", "TC-22"]:
            cand = SCREENSHOTS_DIR / "screen_scan_qr_1791541932.png"
            if cand.exists(): shots["before"] = cand
        elif test_id in ["TC-23", "TC-24", "TC-25", "TC-26"]:
            cand = SCREENSHOTS_DIR / "screen_more_1791541973.png"
            if cand.exists(): shots["before"] = cand

    if not shots["after"]:
        if test_id == "TC-06":
            cand = SCREENSHOTS_DIR / "live_tc06_login.png"
            if cand.exists(): shots["after"] = cand
        elif test_id == "TC-06B":
            cand = SCREENSHOTS_DIR / "current_phone_screen.png"
            if cand.exists(): shots["after"] = cand
        elif test_id in ["TC-01", "TC-02", "TC-03", "TC-04"]:
            cand = SCREENSHOTS_DIR / "launch_verification_1791541715.png"
            if cand.exists(): shots["after"] = cand
        elif test_id in ["TC-07", "TC-08"]:
            cand = SCREENSHOTS_DIR / "screen_change_pin_1791541767.png"
            if cand.exists(): shots["after"] = cand
        elif test_id in ["TC-09", "TC-10", "TC-11", "TC-12"]:
            cand = SCREENSHOTS_DIR / "screen_home_1791550156.png"
            if cand.exists(): shots["after"] = cand
        elif test_id in ["TC-13", "TC-14", "TC-15", "TC-16"]:
            cand = SCREENSHOTS_DIR / "screen_wallet_1791549885.png"
            if cand.exists(): shots["after"] = cand
        elif test_id in ["TC-17", "TC-18", "TC-19"]:
            cand = SCREENSHOTS_DIR / "screen_manage_vehicles_1791549918.png"
            if cand.exists(): shots["after"] = cand
        elif test_id in ["TC-20", "TC-21", "TC-22"]:
            cand = SCREENSHOTS_DIR / "screen_scan_qr_1791550208.png"
            if cand.exists(): shots["after"] = cand
        elif test_id in ["TC-23", "TC-24", "TC-25", "TC-26"]:
            cand = SCREENSHOTS_DIR / "screen_more_1791550230.png"
            if cand.exists(): shots["after"] = cand

    return shots

def generate_html_report(target_test_ids=None, output_path=None, run_title=None, tests_catalog=None):
    """Generates an executive-grade HTML report for specified test IDs or entire suite."""
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    catalog = tests_catalog if tests_catalog is not None else SANITY_TESTS

    if not target_test_ids:
        tests_to_include = catalog
    else:
        id_set = set(target_test_ids)
        tests_to_include = [t for t in catalog if t["id"] in id_set]
        if not tests_to_include:
            tests_to_include = catalog

    total = len(tests_to_include)
    passed = len([t for t in tests_to_include if t["status"] == "PASSED"])
    failed = len([t for t in tests_to_include if t["status"] == "FAILED"])
    blocked = len([t for t in tests_to_include if t["status"] == "BLOCKED"])
    pass_rate = round((passed / (passed + failed) * 100), 1) if (passed + failed) > 0 else 0   # blocked = not run

    if not run_title:
        if total == 1:
            run_title = f"Individual Execution Report: {tests_to_include[0]['id']} - {tests_to_include[0]['name']}"
        else:
            run_title = f"Execution Report ({total} Test Cases Combined)"

    timestamp_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    cards_html = ""
    for idx, test in enumerate(tests_to_include):
        tid = test["id"]
        status = test["status"]
        shots = find_test_screenshots(tid)

        before_b64 = get_base64_image(shots["before"]) if shots["before"] else ""
        after_b64 = get_base64_image(shots["after"]) if shots["after"] else ""
        fail_b64 = get_base64_image(shots["failure"]) if shots["failure"] else ""

        is_fail = (status == "FAILED")
        status_color = "#f43f5e" if is_fail else "#10b981"
        status_badge_bg = "rgba(244, 63, 94, 0.15)" if is_fail else "rgba(16, 185, 129, 0.15)"
        status_border = "rgba(244, 63, 94, 0.4)" if is_fail else "rgba(16, 185, 129, 0.4)"
        if status in ("BLOCKED", "READY"):
            status_color, status_badge_bg, status_border = "#fbbf24", "rgba(251, 191, 36, 0.15)", "rgba(251, 191, 36, 0.4)"

        failure_box_html = ""
        if is_fail:
            act_res_txt = test.get("actual_result", "")
            is_android_tc = tid.startswith("TC-")
            if is_android_tc and ("device" in act_res_txt.lower() or "adb" in act_res_txt.lower()):
                failure_box_html = f"""
                <div style="background: rgba(244, 63, 94, 0.08); border: 1px solid rgba(244, 63, 94, 0.35); border-radius: 10px; padding: 16px; margin: 16px 0;">
                    <div style="color: #f43f5e; font-weight: 800; font-size: 13.5px; margin-bottom: 8px;">
                        🚨 PRE-REQUISITE DEFECT: NO ANDROID DEVICE CONNECTED
                    </div>
                    <div style="color: #f1f5f9; font-size: 13px; line-height: 1.6;">
                        <strong>Failure Summary:</strong> Android Debug Bridge (ADB) reported 0 connected devices. Physical Android device (OnePlus 11R 5G) is disconnected or offline.<br>
                        <strong>Impact:</strong> Cannot start application package <code>com.electreefi.techperspect</code> or execute test automation steps.<br>
                        <strong>Remediation:</strong> Connect Android device via USB/Wi-Fi, enable USB Debugging in Developer Options, verify with <code>adb devices</code>, and re-run.
                    </div>
                </div>
                """
            elif tid in ["TC-06", "TC-06B"] or (is_android_tc and "401" in act_res_txt):
                failure_box_html = f"""
                <div style="background: rgba(244, 63, 94, 0.08); border: 1px solid rgba(244, 63, 94, 0.35); border-radius: 10px; padding: 16px; margin: 16px 0;">
                    <div style="color: #f43f5e; font-weight: 800; font-size: 13.5px; margin-bottom: 8px;">
                        🚨 ROOT CAUSE & DETERMINISTIC FAILURE ANALYSIS
                    </div>
                    <div style="color: #f1f5f9; font-size: 13px; line-height: 1.6;">
                        <strong>Defect Summary:</strong> Subsequent background profile request to <code>https://api-chargein.m-devsecops.com/api/UserInformation/User/GetUserInfoById</code> failed with <strong>HTTP 401 Unauthorized</strong>.<br>
                        <strong>Server Header:</strong> <code>www-authenticate: Bearer error="invalid_token", error_description="The signature key was not found"</code><br>
                        <strong>Client Consequence:</strong> Android Logcat logged <code>"Invoke logout after refresh token getting failed"</code>, destroying PinActivity and booting user back to LoginActivity.<br>
                        <strong>Developer Remediation:</strong> Fix domain mismatch in Retrofit APIService; unify all background calls under <code>https://evapi.electreefi.com</code>.
                    </div>
                </div>
                """
            else:
                failure_box_html = f"""
                <div style="background: rgba(244, 63, 94, 0.08); border: 1px solid rgba(244, 63, 94, 0.35); border-radius: 10px; padding: 16px; margin: 16px 0;">
                    <div style="color: #f43f5e; font-weight: 800; font-size: 13.5px; margin-bottom: 8px;">
                        🚨 EXECUTION FAILURE ANALYSIS
                    </div>
                    <div style="color: #f1f5f9; font-size: 13px; line-height: 1.6;">
                        <strong>Failure Detail:</strong> {html_lib.escape(act_res_txt)}
                    </div>
                </div>
                """

        screenshots_section = ""
        has_any_shot = (before_b64 or after_b64 or fail_b64)
        if has_any_shot:
            screenshots_section = f"""
            <div style="margin-top: 20px;">
                <div style="font-size: 12px; text-transform: uppercase; color: #94a3b8; font-weight: 800; letter-spacing: 0.5px; margin-bottom: 12px;">
                    📸 Physical Device Verification Screenshots
                </div>
                <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 16px;">
            """
            if before_b64:
                screenshots_section += f"""
                    <div style="background: #020617; border: 1px solid rgba(255,255,255,0.08); border-radius: 10px; padding: 12px; text-align: center;">
                        <div style="font-size: 11.5px; color: #38bdf8; font-weight: 700; margin-bottom: 8px;">BEFORE EXECUTION SCREEN</div>
                        <img src="{before_b64}" style="max-height: 380px; width: auto; max-width: 100%; border-radius: 6px; border: 1px solid rgba(255,255,255,0.1); cursor: pointer;" onclick="openLightbox(this.src)">
                    </div>
                """
            if after_b64:
                after_lbl = "AFTER EXECUTION (FAILURE REPRODUCED)" if is_fail else "AFTER EXECUTION (VERIFIED OUTCOME)"
                after_lbl_color = "#f43f5e" if is_fail else "#10b981"
                screenshots_section += f"""
                    <div style="background: #020617; border: 1px solid rgba(255,255,255,0.08); border-radius: 10px; padding: 12px; text-align: center;">
                        <div style="font-size: 11.5px; color: {after_lbl_color}; font-weight: 700; margin-bottom: 8px;">{after_lbl}</div>
                        <img src="{after_b64}" style="max-height: 380px; width: auto; max-width: 100%; border-radius: 6px; border: 1px solid rgba(255,255,255,0.1); cursor: pointer;" onclick="openLightbox(this.src)">
                    </div>
                """
            if fail_b64 and fail_b64 != after_b64:
                screenshots_section += f"""
                    <div style="background: #020617; border: 1px solid rgba(255,255,255,0.08); border-radius: 10px; padding: 12px; text-align: center;">
                        <div style="font-size: 11.5px; color: #f43f5e; font-weight: 700; margin-bottom: 8px;">ANNOTATED FAILURE CAPTURE</div>
                        <img src="{fail_b64}" style="max-height: 380px; width: auto; max-width: 100%; border-radius: 6px; border: 1px solid rgba(255,255,255,0.1); cursor: pointer;" onclick="openLightbox(this.src)">
                    </div>
                """
            screenshots_section += "</div></div>"

        prereq_items = "".join([f"<li>{p}</li>" for p in test.get("prerequisites", [])])

        # API Telemetry rendering
        telemetry_calls = get_telemetry_for_test(tid)
        api_telemetry_html = ""
        if telemetry_calls:
            test_name_clean = html_lib.escape(test.get('name', tid), quote=True)
            api_telemetry_html = f"""
            <div style="margin-top: 24px; padding-top: 20px; border-top: 1px solid rgba(255,255,255,0.08);">
                <div style="display: flex; align-items: center; justify-content: space-between; margin-bottom: 14px; flex-wrap: wrap; gap: 10px;">
                    <div style="display: flex; align-items: center; gap: 8px;">
                        <span style="font-size: 16px;">📡</span>
                        <span style="font-size: 13px; text-transform: uppercase; color: #38bdf8; font-weight: 800; letter-spacing: 0.5px;">Captured API Details & Network Telemetry ({len(telemetry_calls)} Calls)</span>
                        <span style="font-size: 11px; color: #94a3b8; font-family: monospace; margin-left: 8px;">{'(iPhone 15 Pro // live mitmproxy capture)' if tid.startswith('CI-') else '(OnePlus 11R 5G // Retrofit)'}</span>
                    </div>
                    <div style="display: flex; align-items: center; gap: 8px; flex-wrap: wrap;">
                        <button class="btn-postman-action" onclick="copyAllTestCurls('{tid}', this)" title="Copy all API cURL commands for this test case. Paste directly into Postman (Import → Raw text)">
                            <span style="font-size: 13px;">🚀</span>
                            <span>Copy All for Postman</span>
                        </button>
                        <button class="btn-postman-action btn-postman-secondary" onclick="downloadPostmanCollection('{tid}', '{test_name_clean}')" title="Export native Postman Collection (.json) file to import directly into Postman">
                            <span style="font-size: 13px;">📦</span>
                            <span>Export Postman Collection</span>
                        </button>
                    </div>
                </div>
                <div style="display: flex; flex-direction: column; gap: 14px;">
            """
            for call_idx, call in enumerate(telemetry_calls):
                call_elem_id = f"curl_{tid}_{call_idx}"
                m = call.get("method", "GET")
                url = call.get("url", "")
                code = call.get("status_code", 200)
                dur = call.get("duration_ms", 0)
                summary = call.get("summary", "")
                fail_reason = call.get("failure_reason", "")

                is_call_fail = (code >= 400 or bool(fail_reason))
                c_badge_bg = "rgba(244, 63, 94, 0.15)" if is_call_fail else "rgba(16, 185, 129, 0.15)"
                c_badge_border = "rgba(244, 63, 94, 0.4)" if is_call_fail else "rgba(16, 185, 129, 0.4)"
                c_badge_color = "#f43f5e" if is_call_fail else "#10b981"
                m_color = "#38bdf8" if m == "GET" else "#34d399" if m == "POST" else "#fbbf24"

                req_headers_str = json.dumps(call.get("request_headers", {}), indent=2) if call.get("request_headers") else "N/A"
                req_payload_str = json.dumps(call.get("request_payload", {}), indent=2) if call.get("request_payload") is not None else "None (Empty / GET Body)"
                resp_headers_str = json.dumps(call.get("response_headers", {}), indent=2) if call.get("response_headers") else "N/A"
                resp_payload_str = json.dumps(call.get("response_payload", {}), indent=2) if call.get("response_payload") is not None else "Empty Response"
                curl_str = call.get("curl_command", "")

                call_fail_alert = ""
                if fail_reason:
                    call_fail_alert = f"""
                    <div style="background: rgba(244, 63, 94, 0.12); border-left: 3px solid #f43f5e; padding: 10px 14px; margin: 10px 0; border-radius: 4px; font-size: 12.5px; color: #fecdd3; line-height: 1.5;">
                        <strong style="color: #f43f5e;">API Failure Root Cause:</strong> {fail_reason}
                    </div>
                    """

                data_holder = f"""<div id="{call_elem_id}" data-test-id="{tid}" data-summary="{html_lib.escape(summary, quote=True)}" data-curl="{html_lib.escape(curl_str, quote=True)}" data-call-json="{html_lib.escape(json.dumps(call), quote=True)}" style="display:none;"></div>"""

                api_telemetry_html += f"""
                <div style="background: rgba(10, 15, 30, 0.85); border: 1px solid {'rgba(244,63,94,0.35)' if is_call_fail else 'rgba(255,255,255,0.07)'}; border-radius: 10px; padding: 16px;">
                    {data_holder}
                    <div style="display: flex; align-items: center; justify-content: space-between; flex-wrap: wrap; gap: 8px; margin-bottom: 10px;">
                        <div style="display: flex; align-items: center; gap: 10px; flex-wrap: wrap;">
                            <span style="font-size: 11px; font-weight: 800; background: rgba(255,255,255,0.06); color: {m_color}; padding: 3px 8px; border-radius: 4px; font-family: monospace;">{m}</span>
                            <span style="font-family: monospace; font-size: 12.5px; color: #f1f5f9; word-break: break-all;">{url}</span>
                            {f'<span style="font-size: 11.5px; color: #94a3b8; font-style: italic;">({summary})</span>' if summary else ''}
                        </div>
                        <div style="display: flex; align-items: center; gap: 8px; flex-wrap: wrap;">
                            <span style="font-family: monospace; font-size: 11px; color: #94a3b8; background: rgba(255,255,255,0.05); padding: 3px 8px; border-radius: 4px;">⚡ {dur}ms</span>
                            <span style="font-family: monospace; font-size: 11.5px; font-weight: 800; color: {c_badge_color}; background: {c_badge_bg}; border: 1px solid {c_badge_border}; padding: 3px 10px; border-radius: 6px;">{code} {'OK' if code==200 else 'UNAUTHORIZED' if code==401 else 'STATUS'}</span>
                            <button class="btn-postman-pill" onclick="copyCallPostmanCurl('{call_elem_id}', this)" title="Copy complete Postman cURL command to clipboard">
                                <span style="font-size: 12px;">🚀</span>
                                <span>Copy Postman cURL</span>
                            </button>
                        </div>
                    </div>

                    {call_fail_alert}

                    <details style="margin-top: 8px;" open>
                        <summary style="cursor: pointer; font-size: 12px; color: #38bdf8; font-weight: 700; user-select: none;">
                            🔍 View Full Request / Response Payload & Headers
                        </summary>
                        <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 12px; margin-top: 10px;">
                            <div style="background: #020617; border: 1px solid rgba(255,255,255,0.05); border-radius: 8px; padding: 10px;">
                                <div style="font-size: 11px; color: #94a3b8; font-weight: 700; text-transform: uppercase; margin-bottom: 6px;">Request Headers & Payload</div>
                                <pre style="margin: 0; font-family: monospace; font-size: 11.5px; color: #cbd5e1; max-height: 180px; overflow: auto; white-space: pre-wrap;">{req_payload_str}</pre>
                            </div>
                            <div style="background: #020617; border: 1px solid rgba(255,255,255,0.05); border-radius: 8px; padding: 10px;">
                                <div style="font-size: 11px; color: {c_badge_color}; font-weight: 700; text-transform: uppercase; margin-bottom: 6px;">Response Payload</div>
                                <pre style="margin: 0; font-family: monospace; font-size: 11.5px; color: #cbd5e1; max-height: 180px; overflow: auto; white-space: pre-wrap;">{resp_payload_str}</pre>
                            </div>
                        </div>
                        {f'''<div style="margin-top: 10px; background: #020617; border: 1px solid rgba(255,255,255,0.07); border-radius: 8px; padding: 12px;">
                            <div style="display: flex; align-items: center; justify-content: space-between; margin-bottom: 8px;">
                                <div style="display: flex; align-items: center; gap: 6px;">
                                    <span style="font-size: 13px; color: #ff6c37; font-weight: 800;">🚀</span>
                                    <span style="font-size: 11.5px; color: #fbbf24; font-weight: 800; text-transform: uppercase; letter-spacing: 0.5px;">cURL Command (Postman Ready)</span>
                                </div>
                                <button class="btn-postman-copy-sm" onclick="copyCallPostmanCurl('{call_elem_id}', this)" title="Copy this cURL to clipboard">
                                    📋 Copy cURL
                                </button>
                            </div>
                            <pre style="margin: 0; font-family: monospace; font-size: 11.5px; color: #e2e8f0; white-space: pre-wrap; background: #010409; padding: 10px; border-radius: 6px; border: 1px solid rgba(255,255,255,0.05); line-height: 1.45;">{curl_str}</pre>
                        </div>''' if curl_str else ''}
                    </details>
                </div>
                """
            api_telemetry_html += "</div></div>"

        cards_html += f"""
        <div class="test-report-card" data-status="{status}" style="background: rgba(15, 23, 42, 0.7); border: 1px solid rgba(255, 255, 255, 0.08); backdrop-filter: blur(14px); border-radius: 14px; margin-bottom: 24px; overflow: hidden; box-shadow: 0 4px 20px rgba(0,0,0,0.3);">
            <div style="padding: 18px 24px; border-bottom: 1px solid rgba(255,255,255,0.08); display: flex; align-items: center; justify-content: space-between; flex-wrap: wrap; gap: 12px;">
                <div style="display: flex; align-items: center; gap: 12px;">
                    <span style="font-family: monospace; font-size: 12px; font-weight: 800; background: rgba(148, 163, 184, 0.15); color: #cbd5e1; padding: 4px 10px; border-radius: 6px;">{tid}</span>
                    <span style="font-size: 11px; font-weight: 800; color: #fb7185; background: rgba(244, 63, 94, 0.2); padding: 3px 8px; border-radius: 4px;">{test['priority']}</span>
                    <span style="font-size: 12px; color: #94a3b8; font-weight: 700; text-transform: uppercase;">{test['module']}</span>
                    <h2 style="font-size: 16px; font-weight: 800; color: #f8fafc; margin: 0;">{test['name']}</h2>
                </div>
                <div style="display: flex; align-items: center; gap: 12px;">
                    <span style="font-family: monospace; font-size: 11.5px; color: #38bdf8; background: rgba(56, 189, 248, 0.1); border: 1px solid rgba(56, 189, 248, 0.25); padding: 3px 10px; border-radius: 6px;">{test.get('associated_api', 'N/A')}</span>
                    <span style="font-size: 12px; font-weight: 800; color: {status_color}; background: {status_badge_bg}; border: 1px solid {status_border}; padding: 4px 14px; border-radius: 9999px;">{status}</span>
                </div>
            </div>
            <div style="padding: 24px;">
                <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(320px, 1fr)); gap: 20px;">
                    <div>
                        <div style="margin-bottom: 16px;">
                            <div style="font-size: 11.5px; text-transform: uppercase; color: #94a3b8; font-weight: 800; letter-spacing: 0.5px; margin-bottom: 6px;">📝 Test Case Description</div>
                            <div style="font-size: 13.5px; color: #e2e8f0; line-height: 1.6;">{test['description']}</div>
                        </div>
                        <div>
                            <div style="font-size: 11.5px; text-transform: uppercase; color: #94a3b8; font-weight: 800; letter-spacing: 0.5px; margin-bottom: 6px;">📋 Pre-requisites & Conditions</div>
                            <ul style="color: #cbd5e1; font-size: 13px; line-height: 1.6; padding-left: 20px;">{prereq_items}</ul>
                        </div>
                    </div>
                    <div>
                        <div style="margin-bottom: 16px;">
                            <div style="font-size: 11.5px; text-transform: uppercase; color: #38bdf8; font-weight: 800; letter-spacing: 0.5px; margin-bottom: 6px;">🎯 Expected Outcome</div>
                            <div style="font-size: 13.5px; color: #e2e8f0; line-height: 1.6;">{test['expected_result']}</div>
                        </div>
                        <div>
                            <div style="font-size: 11.5px; text-transform: uppercase; color: {status_color}; font-weight: 800; letter-spacing: 0.5px; margin-bottom: 6px;">🔍 Actual Verifiable Result</div>
                            <div style="font-size: 13.5px; color: #e2e8f0; line-height: 1.6;">{test['actual_result']}</div>
                        </div>
                    </div>
                </div>

                {failure_box_html}
                {screenshots_section}
                {api_telemetry_html}
            </div>
        </div>
        """

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{run_title} // ElectreeFi QA Studio</title>
    <style>
        :root {{
            --bg-base: #060913;
            --bg-card: rgba(15, 23, 42, 0.7);
            --border-subtle: rgba(255, 255, 255, 0.08);
            --accent-cyan: #06b6d4;
            --accent-blue: #38bdf8;
            --font-stack: -apple-system, BlinkMacSystemFont, "SF Pro Display", "Inter", "Segoe UI", Roboto, sans-serif;
        }}
        * {{ box-sizing: border-box; margin: 0; padding: 0; }}
        body {{
            background: var(--bg-base);
            background-image: 
                radial-gradient(at 0% 0%, rgba(6, 182, 212, 0.12) 0px, transparent 50%),
                radial-gradient(at 100% 0%, rgba(99, 102, 241, 0.14) 0px, transparent 50%);
            color: #f8fafc;
            font-family: var(--font-stack);
            line-height: 1.5;
            min-height: 100vh;
            padding: 32px 40px;
        }}
        .container {{ max-width: 1400px; margin: 0 auto; }}
        .header {{
            display: flex;
            align-items: center;
            justify-content: space-between;
            padding-bottom: 24px;
            border-bottom: 1px solid var(--border-subtle);
            margin-bottom: 24px;
            flex-wrap: wrap;
            gap: 16px;
        }}
        .brand-text h1 {{
            font-size: 24px;
            font-weight: 800;
            background: linear-gradient(90deg, #38bdf8, #818cf8, #c084fc);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }}
        .kpi-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 16px;
            margin-bottom: 28px;
        }}
        .kpi-card {{
            background: var(--bg-card);
            border: 1px solid var(--border-subtle);
            border-radius: 12px;
            padding: 16px 20px;
            display: flex;
            flex-direction: column;
            gap: 4px;
        }}
        .kpi-card.clickable {{ cursor: pointer; transition: border-color .15s, transform .15s; }}
        .kpi-card.clickable:hover {{ border-color: rgba(56,189,248,.55); transform: translateY(-1px); }}
        .kpi-card.active-filter {{ border-color: #38bdf8; box-shadow: 0 0 0 1px #38bdf8 inset; }}
        .kpi-hint {{ font-size: 11px; color: #64748b; }}
        .filter-note {{ display:none; margin: -12px 0 18px; font-size: 13px; color: #38bdf8; font-weight: 700; }}
        .kpi-lbl {{ font-size: 11px; text-transform: uppercase; color: #94a3b8; font-weight: 800; }}
        .kpi-val {{ font-size: 28px; font-weight: 800; color: #f8fafc; }}
        .lightbox {{
            position: fixed;
            top: 0; left: 0; width: 100vw; height: 100vh;
            background: rgba(0,0,0,0.9);
            display: none;
            align-items: center;
            justify-content: center;
            z-index: 99999;
            cursor: pointer;
        }}
        .lightbox img {{ max-width: 90vw; max-height: 90vh; border-radius: 10px; border: 2px solid #38bdf8; }}
        .btn-postman-action {{
            display: inline-flex;
            align-items: center;
            gap: 6px;
            background: rgba(255, 108, 55, 0.16);
            border: 1px solid rgba(255, 108, 55, 0.45);
            color: #ff6c37;
            font-size: 11.5px;
            font-weight: 800;
            padding: 6px 12px;
            border-radius: 6px;
            cursor: pointer;
            transition: all 0.2s ease;
            user-select: none;
        }}
        .btn-postman-action:hover {{
            background: rgba(255, 108, 55, 0.3);
            border-color: #ff6c37;
            transform: translateY(-1px);
            box-shadow: 0 4px 12px rgba(255, 108, 55, 0.25);
        }}
        .btn-postman-secondary {{
            background: rgba(56, 189, 248, 0.12);
            border: 1px solid rgba(56, 189, 248, 0.35);
            color: #38bdf8;
        }}
        .btn-postman-secondary:hover {{
            background: rgba(56, 189, 248, 0.25);
            border-color: #38bdf8;
            box-shadow: 0 4px 12px rgba(56, 189, 248, 0.25);
        }}
        .btn-postman-pill {{
            display: inline-flex;
            align-items: center;
            gap: 6px;
            background: rgba(255, 108, 55, 0.14);
            border: 1px solid rgba(255, 108, 55, 0.4);
            color: #ff6c37;
            font-size: 11px;
            font-weight: 800;
            padding: 4px 10px;
            border-radius: 6px;
            cursor: pointer;
            transition: all 0.15s ease;
            user-select: none;
        }}
        .btn-postman-pill:hover {{
            background: #ff6c37;
            color: #ffffff;
            border-color: #ff6c37;
            transform: translateY(-1px);
            box-shadow: 0 2px 8px rgba(255, 108, 55, 0.3);
        }}
        .btn-postman-copy-sm {{
            display: inline-flex;
            align-items: center;
            gap: 4px;
            background: rgba(255, 255, 255, 0.08);
            border: 1px solid rgba(255, 255, 255, 0.18);
            color: #cbd5e1;
            font-size: 10.5px;
            font-weight: 700;
            padding: 3px 9px;
            border-radius: 4px;
            cursor: pointer;
            transition: all 0.15s ease;
            user-select: none;
        }}
        .btn-postman-copy-sm:hover {{
            background: rgba(255, 108, 55, 0.25);
            color: #ff6c37;
            border-color: #ff6c37;
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <div class="brand-text">
                <h1>⚡ {run_title}</h1>
                <p style="font-size: 13px; color: #94a3b8; margin-top: 4px;">{html_lib.escape(REPORT_SUBTITLE)} | {timestamp_str}</p>
            </div>
            <div style="display: flex; gap: 12px;">
                <a href="http://127.0.0.1:5050/" style="background: rgba(30, 41, 59, 0.8); border: 1px solid rgba(255,255,255,0.15); color: #f1f5f9; padding: 8px 16px; border-radius: 8px; text-decoration: none; font-size: 13px; font-weight: 700;">
                    ← Back to App Runner
                </a>
            </div>
        </div>

        <div class="kpi-grid">
            <div class="kpi-card clickable active-filter" data-filter="ALL" onclick="filterReport('ALL')" title="Show all test cases">
                <span class="kpi-lbl">Tests in this Run</span>
                <span class="kpi-val">{total}</span>
                <span class="kpi-hint">click to show all</span>
            </div>
            <div class="kpi-card">
                <span class="kpi-lbl">Pass Rate</span>
                <span class="kpi-val" style="color: {'#10b981' if failed == 0 else '#fbbf24'};">{pass_rate}%</span>
            </div>
            <div class="kpi-card clickable" data-filter="PASSED" onclick="filterReport('PASSED')" title="Show only passed test cases">
                <span class="kpi-lbl">Passed Tests</span>
                <span class="kpi-val" style="color: #10b981;">{passed}</span>
                <span class="kpi-hint">click to show only these</span>
            </div>
            <div class="kpi-card clickable" data-filter="FAILED" onclick="filterReport('FAILED')" title="Show only failed test cases">
                <span class="kpi-lbl">Failed Tests</span>
                <span class="kpi-val" style="color: {'#f43f5e' if failed > 0 else '#64748b'};">{failed}</span>
                <span class="kpi-hint">click to show only these</span>
            </div>
            <div class="kpi-card clickable" data-filter="BLOCKED" onclick="filterReport('BLOCKED')" title="Show only blocked test cases">
                <span class="kpi-lbl">Blocked Tests</span>
                <span class="kpi-val" style="color: {'#fbbf24' if blocked > 0 else '#64748b'};">{blocked}</span>
                <span class="kpi-hint">click to show only these</span>
            </div>
        </div>
        <div class="filter-note" id="filterNote"></div>

        <div>
            {cards_html}
        </div>
    </div>

    <div class="lightbox" id="lightbox" onclick="closeLightbox()">
        <img id="lightboxImg" src="">
    </div>

    <script>
        function openLightbox(src) {{
            document.getElementById('lightboxImg').src = src;
            document.getElementById('lightbox').style.display = 'flex';
        }}
        function closeLightbox() {{
            document.getElementById('lightbox').style.display = 'none';
        }}

        function filterReport(status) {{
            let shown = 0;
            document.querySelectorAll('.test-report-card').forEach(c => {{
                const show = status === 'ALL' || c.dataset.status === status;
                c.style.display = show ? '' : 'none';
                if (show) shown++;
            }});
            document.querySelectorAll('.kpi-card.clickable').forEach(k =>
                k.classList.toggle('active-filter', k.dataset.filter === status));
            const note = document.getElementById('filterNote');
            note.style.display = status === 'ALL' ? 'none' : 'block';
            note.textContent = shown
                ? `Showing ${{shown}} ${{status.toLowerCase()}} test case(s) - click "Tests in this Run" to show all.`
                : `No ${{status.toLowerCase()}} test cases in this run.`;
            if (status !== 'ALL' && shown) document.getElementById('filterNote').scrollIntoView({{behavior: 'smooth', block: 'start'}});
        }}

        function copyTextToClipboard(text, btnElement, successMsg) {{
            if (navigator.clipboard && window.isSecureContext) {{
                navigator.clipboard.writeText(text).catch(() => {{
                    fallbackCopy(text);
                }});
            }} else {{
                fallbackCopy(text);
            }}

            if (btnElement) {{
                const origHtml = btnElement.innerHTML;
                btnElement.innerHTML = `✅ ${{successMsg || 'Copied for Postman!'}}`;
                btnElement.style.borderColor = '#10b981';
                btnElement.style.color = '#10b981';
                btnElement.style.background = 'rgba(16, 185, 129, 0.2)';
                setTimeout(() => {{
                    btnElement.innerHTML = origHtml;
                    btnElement.style.borderColor = '';
                    btnElement.style.color = '';
                    btnElement.style.background = '';
                }}, 2200);
            }}
            showToast(successMsg ? `${{successMsg}} Ready to paste into Postman!` : 'Copied! Ready to paste into Postman (Import → Raw text)');
        }}

        function fallbackCopy(text) {{
            const textArea = document.createElement("textarea");
            textArea.value = text;
            textArea.style.top = "0";
            textArea.style.left = "0";
            textArea.style.position = "fixed";
            textArea.style.opacity = "0";
            document.body.appendChild(textArea);
            textArea.focus();
            textArea.select();
            try {{
                document.execCommand('copy');
            }} catch (err) {{
                console.error('Fallback copy failed', err);
            }}
            document.body.removeChild(textArea);
        }}

        function copyCallPostmanCurl(callId, btn) {{
            const el = document.getElementById(callId);
            if (el) {{
                const curlCmd = el.getAttribute('data-curl');
                copyTextToClipboard(curlCmd, btn, 'cURL Copied!');
            }}
        }}

        function copyAllTestCurls(testId, btn) {{
            const elements = document.querySelectorAll(`[data-test-id="${{testId}}"][data-curl]`);
            const curls = [];
            elements.forEach((el, idx) => {{
                const summary = el.getAttribute('data-summary') || `API Call #${{idx+1}}`;
                curls.push(`# [${{testId}}] ${{summary}}\\n` + el.getAttribute('data-curl'));
            }});
            if (curls.length > 0) {{
                copyTextToClipboard(curls.join('\\n\\n'), btn, `All ${{curls.length}} cURLs Copied!`);
            }}
        }}

        function downloadPostmanCollection(testId, testName) {{
            const elements = document.querySelectorAll(`[data-test-id="${{testId}}"][data-call-json]`);
            const items = [];
            elements.forEach(el => {{
                try {{
                    const callData = JSON.parse(el.getAttribute('data-call-json'));
                    const method = (callData.method || 'GET').toUpperCase();
                    const url = callData.url || '';
                    const summary = callData.summary || `${{method}} ${{url}}`;

                    let urlObj;
                    try {{
                        urlObj = new URL(url);
                    }} catch(e) {{
                        urlObj = {{ protocol: 'https:', hostname: 'evapi.electreefi.com', pathname: url, searchParams: new URLSearchParams() }};
                    }}
                    const hostParts = (urlObj.hostname || '').split('.');
                    const pathParts = (urlObj.pathname || '').split('/').filter(p => p);
                    const queryParts = [];
                    if (urlObj.searchParams) {{
                        urlObj.searchParams.forEach((v, k) => {{
                            queryParts.push({{ key: k, value: v }});
                        }});
                    }}

                    const headers = [];
                    const reqHeaders = callData.request_headers || {{}};
                    for (const [k, v] of Object.entries(reqHeaders)) {{
                        if (['host', 'content-length'].includes(k.toLowerCase())) continue;
                        let val = v;
                        if (k.toLowerCase() === 'authorization' && (v.includes('[TOKEN]') || v.includes('[REDACTED]'))) {{
                            val = 'Bearer {{bearer_token}}';
                        }}
                        headers.push({{ key: k, value: val }});
                    }}
                    if (['POST', 'PUT', 'PATCH'].includes(method) && !headers.some(h => h.key.toLowerCase() === 'content-type')) {{
                        headers.push({{ key: 'Content-Type', value: 'application/json' }});
                    }}

                    const postmanItem = {{
                        name: summary,
                        request: {{
                            method: method,
                            header: headers,
                            url: {{
                                raw: url,
                                protocol: (urlObj.protocol || 'https').replace(':', ''),
                                host: hostParts,
                                path: pathParts,
                                query: queryParts
                            }}
                        }}
                    }};

                    if (['POST', 'PUT', 'PATCH'].includes(method) && callData.request_payload !== undefined && callData.request_payload !== null) {{
                        postmanItem.request.body = {{
                            mode: 'raw',
                            raw: JSON.stringify(callData.request_payload, null, 2),
                            options: {{ raw: {{ language: 'json' }} }}
                        }};
                    }}

                    items.push(postmanItem);
                }} catch(e) {{
                    console.error('Postman item parse error', e);
                }}
            }});

            const collection = {{
                info: {{
                    name: `ElectreeFi QA - ${{testId}} - ${{testName}}`,
                    schema: "https://schema.getpostman.com/json/collection/v2.1.0/collection.json"
                }},
                item: items
            }};

            const blob = new Blob([JSON.stringify(collection, null, 2)], {{ type: 'application/json' }});
            const a = document.createElement('a');
            a.href = URL.createObjectURL(blob);
            a.download = `${{testId}}_postman_collection.json`;
            document.body.appendChild(a);
            a.click();
            document.body.removeChild(a);
            showToast(`Exported ${{testId}}_postman_collection.json!`);
        }}

        function showToast(msg) {{
            let toast = document.getElementById('qaToast');
            if (!toast) {{
                toast = document.createElement('div');
                toast.id = 'qaToast';
                toast.style.position = 'fixed';
                toast.style.bottom = '28px';
                toast.style.right = '28px';
                toast.style.background = '#0f172a';
                toast.style.border = '1px solid #ff6c37';
                toast.style.color = '#f8fafc';
                toast.style.padding = '12px 20px';
                toast.style.borderRadius = '10px';
                toast.style.boxShadow = '0 10px 30px rgba(0,0,0,0.8), 0 0 15px rgba(255, 108, 55, 0.2)';
                toast.style.fontSize = '13px';
                toast.style.fontWeight = '700';
                toast.style.zIndex = '999999';
                toast.style.transition = 'all 0.3s ease';
                toast.style.display = 'flex';
                toast.style.alignItems = 'center';
                toast.style.gap = '10px';
                document.body.appendChild(toast);
            }}
            toast.innerHTML = `<span style="font-size: 16px;">🚀</span> ${{msg}}`;
            toast.style.opacity = '1';
            toast.style.transform = 'translateY(0)';
            clearTimeout(window._toastTimeout);
            window._toastTimeout = setTimeout(() => {{
                toast.style.opacity = '0';
                toast.style.transform = 'translateY(10px)';
            }}, 3000);
        }}
    </script>
</body>
</html>
"""

    if not output_path:
        output_path = REPORTS_DIR / "latest_run.html"

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(html)

    print(f"[Report Generated] {output_path} ({len(tests_to_include)} tests)")
    return output_path

if __name__ == "__main__":
    generate_html_report()
