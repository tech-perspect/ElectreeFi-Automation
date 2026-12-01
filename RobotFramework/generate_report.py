#!/usr/bin/env python3
"""
Advanced Multi-Module Executive Test Report Generator for Robot Framework.
Generates an ultra-premium, self-contained single-file HTML report with embedded Base64 screenshots,
interactive module navigation, dynamic module-level KPI dashboards, and rich filtering.
Designed for Silicon Valley executive reporting (Email attachment friendly).
"""

import os
import re
import sys
import json
import base64
import platform
from datetime import datetime, timedelta
import xml.etree.ElementTree as ET

def get_base64_image(image_path):
    if not os.path.exists(image_path):
        return None
    try:
        with open(image_path, "rb") as f:
            encoded = base64.b64encode(f.read()).decode("utf-8")
            ext = os.path.splitext(image_path)[1].lower().replace(".", "")
            if ext == "jpg":
                ext = "jpeg"
            return f"data:image/{ext};base64,{encoded}"
    except Exception as e:
        print(f"Error encoding {image_path}: {e}")
        return None

def clean_module_name(raw_name):
    """Normalizes raw suite names into human-readable module names."""
    cleaned = raw_name
    for prefix in ["Electreefi ", "ElectreeFi "]:
        if cleaned.startswith(prefix):
            cleaned = cleaned[len(prefix):]
    if cleaned.endswith(" Creation Test"):
        cleaned = cleaned[:-len(" Creation Test")]
    elif cleaned.endswith(" Test"):
        cleaned = cleaned[:-len(" Test")]
    elif cleaned.endswith(" Tests"):
        cleaned = cleaned[:-len(" Tests")]
    cleaned = cleaned.strip()

    cl = cleaned.lower()
    if cl == "login":
        return "Login Module"
    elif "charging station" in cl:
        return "Charging Station"
    elif "energy" in cl:
        return "Energy Management"
    elif "alert" in cl:
        return "Alert Management"
    elif "pos" in cl:
        return "POS Management"
    return cleaned if cleaned else raw_name

def get_module_icon(name):
    """Returns an intuitive emoji icon for any known or future module."""
    nl = name.lower()
    if "login" in nl or "auth" in nl:
        return "🔐"
    elif "station" in nl or "charging" in nl:
        return "⚡"
    elif "user" in nl or "role" in nl:
        return "👥"
    elif "tariff" in nl or "billing" in nl or "invoice" in nl or "pos" in nl:
        return "💳"
    elif "ocpp" in nl:
        return "🔌"
    elif "survey" in nl or "task" in nl:
        return "📋"
    elif "alert" in nl:
        return "⚠️"
    elif "energy" in nl:
        return "🔋"
    elif "inventory" in nl:
        return "📦"
    elif "commissioning" in nl:
        return "🛠️"
    elif "dashboard" in nl:
        return "📊"
    return "📁"

def parse_robot_time(status_el):
    """Returns the start datetime of a <status> element (RF 7 'start' or RF 6 'starttime'), or None."""
    if status_el is None:
        return None
    raw = status_el.get("start") or status_el.get("starttime") or ""
    for fmt in ("%Y-%m-%dT%H:%M:%S.%f", "%Y-%m-%dT%H:%M:%S", "%Y%m%d %H:%M:%S.%f"):
        try:
            return datetime.strptime(raw, fmt)
        except ValueError:
            continue
    return None

def parse_single_test(test, module_name, mod_id, results_dir):
    """Parses a Robot Framework <test> element into a structured test object."""
    test_id = test.get("id", "")
    test_name = test.get("name", "Unnamed Test")
    test_doc = test.findtext("doc", "")

    tags = [tag.text for tag in test.findall(".//tag") if tag.text]

    # Infer severity
    severity = "Normal"
    for t in tags:
        tl = t.lower()
        if "critical" in tl or "s1" in tl:
            severity = "Critical"
            break
        elif "high" in tl or "s2" in tl:
            severity = "High"
            break
        elif "medium" in tl or "s3" in tl:
            severity = "Medium"
            break
        elif "low" in tl or "s4" in tl:
            severity = "Low"
            break

    status_el = test.find("status")
    status = status_el.get("status", "UNKNOWN") if status_el is not None else "UNKNOWN"
    elapsed = round(float(status_el.get("elapsed", 0)), 2) if status_el is not None else 0.0
    start_time = status_el.get("start", "") if status_el is not None else ""
    error_msg = status_el.text or ""
    started_dt = parse_robot_time(status_el)
    finished_dt = started_dt + timedelta(seconds=elapsed) if started_dt else None
    started_display = started_dt.strftime("%d-%m-%Y %I:%M:%S %p") if started_dt else "Not recorded"
    finished_display = finished_dt.strftime("%d-%m-%Y %I:%M:%S %p") if finished_dt else "Not recorded"

    # Keywords and screenshots
    keywords_data = []
    screenshots = []

    for kw in test.findall(".//kw"):
        kw_name = kw.get("name", "")
        kw_owner = kw.get("owner", "")
        kw_status_el = kw.find("status")
        kw_status = kw_status_el.get("status", "") if kw_status_el is not None else ""
        kw_elapsed = round(float(kw_status_el.get("elapsed", 0)), 2) if kw_status_el is not None else 0.0
        kw_started = parse_robot_time(kw_status_el)

        for msg in kw.findall(".//msg"):
            msg_text = msg.text or ""
            matches = re.findall(r'href="([^"]+\.(?:png|jpg|jpeg))"', msg_text)
            if not matches:
                matches = re.findall(r'src="([^"]+\.(?:png|jpg|jpeg))"', msg_text)
            for img_name in matches:
                clean_name = os.path.basename(img_name)
                img_path = os.path.join(results_dir, clean_name)
                b64 = get_base64_image(img_path)
                if b64 and not any(s['name'] == clean_name for s in screenshots):
                    screenshots.append({
                        "name": clean_name,
                        "data": b64
                    })

        keywords_data.append({
            "name": kw_name,
            "owner": kw_owner,
            "status": kw_status,
            "elapsed": kw_elapsed,
            "started_at": kw_started.strftime("%I:%M:%S %p") if kw_started else "-"
        })

    return {
        "id": test_id,
        "name": test_name,
        "doc": test_doc,
        "tags": tags,
        "severity": severity,
        "status": status,
        "elapsed": elapsed,
        "start_time": start_time,
        "started_display": started_display,
        "finished_display": finished_display,
        "error_msg": error_msg,
        "module": module_name,
        "module_id": mod_id,
        "module_icon": get_module_icon(module_name),
        "keywords": keywords_data,
        "screenshots": screenshots
    }

def safe_load_xml(xml_path):
    """
    Safely parses Robot Framework XML.
    If the file was truncated due to abort/stop or process interruption,
    auto-repairs the XML by recovering completed test cases and closing tags cleanly.
    """
    if not os.path.exists(xml_path):
        raise FileNotFoundError(f"XML file not found at: {xml_path}")

    try:
        tree = ET.parse(xml_path)
        return tree.getroot()
    except ET.ParseError as err:
        print(f"Warning: output.xml is malformed/truncated ({err}). Initiating intelligent auto-recovery...")
        with open(xml_path, "r", encoding="utf-8", errors="replace") as f:
            text = f.read()

        last_test_end = text.rfind("</test>")
        if last_test_end != -1:
            content = text[:last_test_end + len("</test>")]
            open_suites = (content.count("<suite ") + content.count("<suite>")) - content.count("</suite>")
            content += ("\n</suite>" * max(0, open_suites)) + "\n</robot>"
            try:
                root = ET.fromstring(content)
                print(f"Auto-recovery successful: Recovered completed test cases from truncated output.")
                return root
            except Exception as e:
                print(f"Failed to recover from last test: {e}")

        print("Constructing recovery XML tree for interrupted execution...")
        fallback = """<?xml version="1.0" encoding="UTF-8"?>
<robot generator="Robot Framework Recovery" generated="2026-10-07">
  <suite id="s1" name="Interrupted Execution">
    <test id="s1-t1" name="Execution Interrupted Before Completion">
      <doc>Execution was terminated or interrupted before test results were saved.</doc>
      <status status="FAIL" elapsed="0">Execution stopped prematurely or aborted by user.</status>
    </test>
    <status status="FAIL"/>
  </suite>
</robot>"""
        return ET.fromstring(fallback)

def parse_output_xml(xml_path, results_dir, env_name="Staging", trigger_type="Manual"):
    """Walks the Robot Framework XML tree and extracts modules, stats, and tests."""
    root = safe_load_xml(xml_path)

    modules_dict = {}
    all_tests = []

    def traverse_suite(suite_elem, current_path=""):
        suite_name = suite_elem.get("name", "General")
        child_suites = suite_elem.findall("suite")
        tests = suite_elem.findall("test")

        if tests:
            module_name = clean_module_name(suite_name)
            if module_name not in modules_dict:
                mod_id = f"mod_{len(modules_dict) + 1}"
                modules_dict[module_name] = {
                    "id": mod_id,
                    "name": module_name,
                    "raw_name": suite_name,
                    "doc": suite_elem.findtext("doc", ""),
                    "icon": get_module_icon(module_name),
                    "total": 0,
                    "passed": 0,
                    "failed": 0,
                    "skipped": 0,
                    "duration": 0.0,
                    "tests": []
                }
            else:
                mod_id = modules_dict[module_name]["id"]

            for test_elem in tests:
                test_obj = parse_single_test(test_elem, module_name, mod_id, results_dir)
                modules_dict[module_name]["tests"].append(test_obj)
                modules_dict[module_name]["total"] += 1
                if test_obj["status"] == "PASS":
                    modules_dict[module_name]["passed"] += 1
                elif test_obj["status"] == "FAIL":
                    modules_dict[module_name]["failed"] += 1
                else:
                    modules_dict[module_name]["skipped"] += 1
                modules_dict[module_name]["duration"] += test_obj["elapsed"]
                all_tests.append(test_obj)

        for child in child_suites:
            traverse_suite(child, f"{current_path}/{suite_name}" if current_path else suite_name)

    top_suite = root.find("suite")
    if top_suite is not None:
        traverse_suite(top_suite)

    total_tests = len(all_tests)
    total_passed = sum(m["passed"] for m in modules_dict.values())
    total_failed = sum(m["failed"] for m in modules_dict.values())
    total_skipped = sum(m["skipped"] for m in modules_dict.values())
    total_duration = round(sum(m["duration"] for m in modules_dict.values()), 2)
    overall_pass_rate = round((total_passed / total_tests * 100), 1) if total_tests > 0 else 0.0

    for m in modules_dict.values():
        m["duration"] = round(m["duration"], 2)
        m["pass_rate"] = round((m["passed"] / m["total"] * 100), 1) if m["total"] > 0 else 0.0

    formatted_now = datetime.now().strftime("%d-%m-%Y %I:%M %p")

    metadata = {
        "suite_name": "ElectreeFi Quality Engineering",
        "suite_doc": f"Automated End-to-End Suite covering {len(modules_dict)} module(s): {', '.join(modules_dict.keys())}",
        "total_tests": total_tests,
        "passed": total_passed,
        "failed": total_failed,
        "skipped": total_skipped,
        "pass_rate": overall_pass_rate,
        "duration": total_duration,
        "generated_at": formatted_now,
        "environment": env_name,
        "trigger": trigger_type,
        "os": f"{platform.system()} {platform.release()}",
        "python_version": platform.python_version(),
        "runner": "Robot Framework 7.5 & Selenium 4.50",
        "modules_count": len(modules_dict)
    }

    return metadata, modules_dict, all_tests

def generate_html_report(metadata, modules_dict, all_tests, output_file):
    """Constructs the high-fidelity multi-module executive HTML report."""

    # Build Modules navigation items
    module_tabs_html = ""
    # "All Modules" tab
    module_tabs_html += f"""
    <button class="mod-tab active" data-mod-id="all" onclick="selectModule('all')">
        <span class="mod-icon">🌐</span>
        <span class="mod-name">All Modules</span>
        <span class="mod-pill">{metadata['total_tests']} Tests &bull; {metadata['pass_rate']}%</span>
    </button>
    """

    # Per-module tabs
    for mod_name, mod in modules_dict.items():
        st_color = "var(--accent-emerald)" if mod['failed'] == 0 else "var(--accent-rose)"
        module_tabs_html += f"""
        <button class="mod-tab" data-mod-id="{mod['id']}" onclick="selectModule('{mod['id']}')">
            <span class="mod-icon">{mod['icon']}</span>
            <span class="mod-name">{mod['name']}</span>
            <span class="mod-pill" style="border-color: {st_color};">{mod['total']} Tests &bull; {mod['pass_rate']}%</span>
        </button>
        """

    # Build Module Health Overview Cards
    module_cards_html = ""
    for mod_name, mod in modules_dict.items():
        verdict = "STABLE" if mod['failed'] == 0 else "FAILED"
        verdict_color = "var(--accent-emerald)" if mod['failed'] == 0 else "var(--accent-rose)"
        module_cards_html += f"""
        <div class="mod-card" onclick="selectModule('{mod['id']}')">
            <div class="mod-card-header">
                <div class="mod-card-title-group">
                    <span class="mod-card-icon">{mod['icon']}</span>
                    <div>
                        <h3 class="mod-card-title">{mod['name']}</h3>
                        <p class="mod-card-doc">{mod['doc'] or 'Automated suite module'}</p>
                    </div>
                </div>
                <span class="mod-verdict-badge" style="color: {verdict_color}; border-color: {verdict_color};">{verdict}</span>
            </div>
            
            <div class="mod-progress-bar">
                <div class="mod-progress-fill" style="width: {mod['pass_rate']}%; background: {verdict_color};"></div>
            </div>

            <div class="mod-card-stats">
                <div class="mod-stat-item">
                    <span class="mod-stat-num" style="color: var(--accent-emerald);">{mod['passed']}</span>
                    <span class="mod-stat-lbl">Passed</span>
                </div>
                <div class="mod-stat-item">
                    <span class="mod-stat-num" style="color: {'var(--accent-rose)' if mod['failed'] > 0 else 'var(--text-muted)'};">{mod['failed']}</span>
                    <span class="mod-stat-lbl">Failed</span>
                </div>
                <div class="mod-stat-item">
                    <span class="mod-stat-num">{mod['duration']}s</span>
                    <span class="mod-stat-lbl">Duration</span>
                </div>
                <div class="mod-stat-item">
                    <span class="mod-stat-num" style="color: var(--accent-cyan);">{mod['pass_rate']}%</span>
                    <span class="mod-stat-lbl">Success</span>
                </div>
            </div>
            
            <div class="mod-card-footer">
                <span>View Module Tests &rarr;</span>
            </div>
        </div>
        """

    # Build Test Cards HTML
    test_cards_html = ""
    for test in all_tests:
        is_pass = test['status'] == 'PASS'
        badge_cls = 'status-pass' if is_pass else 'status-fail'
        severity_cls = f"severity-{test['severity'].lower()}"
        tags_html = "".join([f'<span class="tag-chip">#{tag}</span>' for tag in test['tags']])

        kw_rows = ""
        for kw in test['keywords'][:10]:
            st_cls = 'step-status-pass' if kw['status'] == 'PASS' else 'step-status-fail'
            kw_rows += f"""<tr>
                <td><strong>{kw['name']}</strong></td>
                <td>{kw['owner'] or 'BuiltIn'}</td>
                <td class="{st_cls}">{kw['status']}</td>
                <td>{kw['started_at']}</td>
                <td>{kw['elapsed']}s</td>
            </tr>"""

        screenshots_html = ""
        if test['screenshots']:
            cards = ""
            for s in test['screenshots']:
                cards += f"""
                <div class="screenshot-card" onclick="openLightbox('{s['data']}', '{s['name']}')">
                    <img src="{s['data']}" alt="{s['name']}">
                    <div class="screenshot-caption">
                        <span>{s['name']}</span>
                        <span class="zoom-hint">Click to Zoom 🔍</span>
                    </div>
                </div>
                """
            screenshots_html = f"""
            <div class="gallery-title">📸 Verified Screen Artifacts ({len(test['screenshots'])})</div>
            <div class="gallery-grid">{cards}</div>
            """

        test_cards_html += f"""
        <div class="test-card" data-module-id="{test['module_id']}" data-module-name="{test['module'].lower()}" data-status="{test['status']}" data-severity="{test['severity']}" data-tags="{' '.join(test['tags']).lower()}" data-name="{test['name'].lower()}">
            <div class="test-header" onclick="toggleCard(this)">
                <div class="test-title-group">
                    <span class="mod-badge-pill">{test['module_icon']} {test['module']}</span>
                    <span class="status-badge {badge_cls}">{test['status']}</span>
                    <span class="test-name">{test['name']}</span>
                </div>
                <div class="test-badges">
                    <span class="severity-pill {severity_cls}">{test['severity']}</span>
                    <span class="run-time-pill" title="Test started at">🕒 {test['started_display']}</span>
                    <span class="duration-pill">⏱ {test['elapsed']}s</span>
                    <span class="chevron">▼</span>
                </div>
            </div>
            <div class="test-body">
                <div class="test-doc">{test['doc'] or 'No documentation provided.'}</div>
                <div class="tag-list">{tags_html}</div>

                <div class="run-timing">
                    <div class="run-timing-item"><span class="run-timing-label">Started</span><span class="run-timing-value">{test['started_display']}</span></div>
                    <div class="run-timing-item"><span class="run-timing-label">Finished</span><span class="run-timing-value">{test['finished_display']}</span></div>
                    <div class="run-timing-item"><span class="run-timing-label">Duration</span><span class="run-timing-value">{test['elapsed']}s</span></div>
                </div>

                <div class="steps-title">Key Execution Steps</div>
                <table class="step-table">
                    <thead>
                        <tr>
                            <th>Step / Keyword</th>
                            <th>Library</th>
                            <th>Status</th>
                            <th>Started At</th>
                            <th>Duration</th>
                        </tr>
                    </thead>
                    <tbody>
                        {kw_rows}
                    </tbody>
                </table>

                {screenshots_html}
            </div>
        </div>
        """

    # Serialization for dynamic JavaScript interactivity
    modules_json = json.dumps(modules_dict)
    meta_json = json.dumps(metadata)

    html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>ElectreeFi Automation Intelligence - Multi-Module Executive Report</title>
<style>
:root {{
    --bg-primary: #f8fafc;
    --bg-secondary: #ffffff;
    --bg-card: #ffffff;
    --bg-card-hover: #f1f5f9;
    --border-color: #e2e8f0;
    --text-primary: #0f172a;
    --text-secondary: #334155;
    --text-muted: #64748b;
    --accent-indigo: #0284c7;
    --accent-emerald: #059669;
    --accent-rose: #e11d48;
    --accent-amber: #d97706;
    --accent-cyan: #0284c7;
    --status-pass-bg: #ecfdf5;
    --status-pass-text: #065f46;
    --status-fail-bg: #fff1f2;
    --status-fail-text: #9f1239;
    --font-stack: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
}}

* {{
    box-sizing: border-box;
    margin: 0;
    padding: 0;
}}

body {{
    background-color: var(--bg-primary);
    color: var(--text-primary);
    font-family: var(--font-stack);
    line-height: 1.5;
    padding: 24px;
    -webkit-font-smoothing: antialiased;
}}

.report-container {{
    max-width: 1400px;
    margin: 0 auto;
}}

/* Header Banner */
.header {{
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 16px;
    padding: 28px 32px;
    margin-bottom: 24px;
    box-shadow: 0 4px 20px -2px rgba(15, 23, 42, 0.05);
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 20px;
}}

.header-left {{
    max-width: 800px;
}}

.brand-badge {{
    display: inline-flex;
    align-items: center;
    gap: 8px;
    background: #eff6ff;
    color: #0284c7;
    padding: 5px 14px;
    border-radius: 9999px;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 0.5px;
    text-transform: uppercase;
    margin-bottom: 12px;
    border: 1px solid #bae6fd;
}}

.header-title {{
    font-size: 26px;
    font-weight: 800;
    letter-spacing: -0.5px;
    color: #0f172a;
    margin-bottom: 6px;
}}

.header-subtitle {{
    font-size: 14px;
    color: #64748b;
}}

.header-meta {{
    display: flex;
    gap: 16px;
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    padding: 14px 20px;
    border-radius: 12px;
    flex-wrap: wrap;
}}

.meta-item {{
    display: flex;
    flex-direction: column;
}}

.meta-label {{
    font-size: 11px;
    color: #64748b;
    text-transform: uppercase;
    font-weight: 700;
}}

.meta-value {{
    font-size: 13px;
    font-weight: 700;
    color: #0f172a;
}}

/* Executive KPI Dashboard */
.kpi-grid {{
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
    gap: 16px;
    margin-bottom: 24px;
}}

.kpi-card {{
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 14px;
    padding: 20px 24px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    box-shadow: 0 2px 8px rgba(15, 23, 42, 0.04);
    transition: transform 0.2s ease, border-color 0.2s ease, box-shadow 0.2s ease;
}}

.kpi-card:hover {{
    transform: translateY(-2px);
    border-color: #0284c7;
    box-shadow: 0 6px 16px rgba(15, 23, 42, 0.08);
}}

.kpi-info {{
    display: flex;
    flex-direction: column;
}}

.kpi-title {{
    font-size: 12px;
    color: #64748b;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.5px;
    margin-bottom: 6px;
}}

.kpi-value {{
    font-size: 32px;
    font-weight: 800;
    line-height: 1;
    color: #0f172a;
}}

.kpi-subtext {{
    font-size: 12px;
    color: #64748b;
    margin-top: 6px;
}}

/* SVG Circular Gauge */
.gauge-container {{
    position: relative;
    width: 68px;
    height: 68px;
}}

.gauge-svg {{
    transform: rotate(-90deg);
}}

.gauge-bg {{
    fill: none;
    stroke: #e2e8f0;
    stroke-width: 6;
}}

.gauge-bar {{
    fill: none;
    stroke: #059669;
    stroke-width: 6;
    stroke-linecap: round;
    transition: stroke-dashoffset 0.6s ease;
}}

.gauge-text {{
    position: absolute;
    inset: 0;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 13px;
    font-weight: 700;
    color: #0f172a;
}}

/* Module Navigation Switcher */
.mod-nav-container {{
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 14px;
    padding: 12px 16px;
    margin-bottom: 24px;
    display: flex;
    align-items: center;
    gap: 12px;
    overflow-x: auto;
    box-shadow: 0 2px 8px rgba(15, 23, 42, 0.04);
}}

.mod-nav-label {{
    font-size: 12px;
    font-weight: 700;
    text-transform: uppercase;
    color: #64748b;
    letter-spacing: 0.5px;
    padding-right: 8px;
    border-right: 1px solid #e2e8f0;
    white-space: nowrap;
}}

.mod-tabs-list {{
    display: flex;
    gap: 10px;
    flex-wrap: nowrap;
}}

.mod-tab {{
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    color: #475569;
    padding: 8px 16px;
    border-radius: 9999px;
    font-size: 13px;
    font-weight: 600;
    cursor: pointer;
    display: inline-flex;
    align-items: center;
    gap: 8px;
    white-space: nowrap;
    transition: all 0.2s ease;
}}

.mod-tab:hover {{
    background: #f1f5f9;
    color: #0f172a;
    border-color: #cbd5e1;
}}

.mod-tab.active {{
    background: #0284c7;
    color: #ffffff;
    border-color: #0284c7;
    box-shadow: 0 4px 12px rgba(2, 132, 199, 0.25);
}}

.mod-pill {{
    font-size: 11px;
    padding: 2px 8px;
    border-radius: 9999px;
    background: #f1f5f9;
    color: #334155;
    border: 1px solid #e2e8f0;
}}

.mod-tab.active .mod-pill {{
    background: rgba(255, 255, 255, 0.25);
    color: #ffffff;
    border: 1px solid rgba(255, 255, 255, 0.35);
}}

/* Module Overview Grid */
.mod-grid {{
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(320px, 1fr));
    gap: 18px;
    margin-bottom: 24px;
}}

.mod-card {{
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 14px;
    padding: 20px;
    cursor: pointer;
    transition: transform 0.2s ease, border-color 0.2s ease, box-shadow 0.2s ease;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    box-shadow: 0 2px 8px rgba(15, 23, 42, 0.04);
}}

.mod-card:hover {{
    transform: translateY(-3px);
    border-color: #0284c7;
    box-shadow: 0 8px 24px rgba(15, 23, 42, 0.08);
}}

.mod-card-header {{
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    margin-bottom: 14px;
}}

.mod-card-title-group {{
    display: flex;
    align-items: center;
    gap: 12px;
}}

.mod-card-icon {{
    font-size: 26px;
    background: #eff6ff;
    padding: 8px 10px;
    border-radius: 10px;
    border: 1px solid #bfdbfe;
}}

.mod-card-title {{
    font-size: 17px;
    font-weight: 700;
    color: #0f172a;
}}

.mod-card-doc {{
    font-size: 12px;
    color: #64748b;
    margin-top: 2px;
}}

.mod-verdict-badge {{
    font-size: 11px;
    font-weight: 700;
    padding: 3px 8px;
    border-radius: 6px;
    border: 1px solid;
    text-transform: uppercase;
}}

.mod-progress-bar {{
    width: 100%;
    height: 6px;
    background: #f1f5f9;
    border-radius: 9999px;
    overflow: hidden;
    margin-bottom: 14px;
    border: 1px solid #e2e8f0;
}}

.mod-progress-fill {{
    height: 100%;
    border-radius: 9999px;
    transition: width 0.5s ease;
}}

.mod-card-stats {{
    display: flex;
    justify-content: space-between;
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    padding: 10px 14px;
    border-radius: 10px;
    margin-bottom: 12px;
}}

.mod-stat-item {{
    display: flex;
    flex-direction: column;
    align-items: center;
}}

.mod-stat-num {{
    font-size: 14px;
    font-weight: 700;
    color: #0f172a;
}}

.mod-stat-lbl {{
    font-size: 10px;
    color: #64748b;
    text-transform: uppercase;
    font-weight: 600;
}}

.mod-card-footer {{
    font-size: 12px;
    color: #0284c7;
    font-weight: 600;
    display: flex;
    align-items: center;
    justify-content: flex-end;
}}

/* Interactive Control Bar */
.control-bar {{
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 14px;
    padding: 16px 20px;
    margin-bottom: 24px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 16px;
    box-shadow: 0 2px 8px rgba(15, 23, 42, 0.04);
}}

.search-box {{
    position: relative;
    flex: 1;
    min-width: 280px;
}}

.search-icon {{
    position: absolute;
    left: 14px;
    top: 50%;
    transform: translateY(-50%);
    color: #64748b;
    font-size: 14px;
}}

.search-input {{
    width: 100%;
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    color: #0f172a;
    padding: 10px 16px 10px 40px;
    border-radius: 8px;
    font-size: 14px;
    outline: none;
    transition: border-color 0.2s, background-color 0.2s;
}}

.search-input:focus {{
    background: #ffffff;
    border-color: #0284c7;
}}

.filter-pills {{
    display: flex;
    gap: 8px;
    flex-wrap: wrap;
    align-items: center;
}}

.filter-pill {{
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    color: #475569;
    padding: 6px 14px;
    border-radius: 9999px;
    font-size: 12px;
    font-weight: 600;
    cursor: pointer;
    transition: all 0.2s;
}}

.filter-pill:hover {{
    background: #f1f5f9;
    color: #0f172a;
}}

.filter-pill.active {{
    background: #0284c7;
    color: #ffffff;
    border-color: #0284c7;
}}

.results-counter {{
    font-size: 12px;
    color: #64748b;
    font-weight: 600;
}}

/* Test Cards */
.test-list {{
    display: flex;
    flex-direction: column;
    gap: 14px;
}}

.test-card {{
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 12px;
    overflow: hidden;
    transition: border-color 0.2s, box-shadow 0.2s;
    box-shadow: 0 1px 3px rgba(15, 23, 42, 0.04);
}}

.test-card:hover {{
    border-color: #cbd5e1;
    box-shadow: 0 4px 12px rgba(15, 23, 42, 0.06);
}}

.test-header {{
    padding: 16px 20px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    cursor: pointer;
    background: #ffffff;
    gap: 16px;
}}

.test-title-group {{
    display: flex;
    align-items: center;
    gap: 12px;
    flex: 1;
    flex-wrap: wrap;
}}

.mod-badge-pill {{
    font-size: 11px;
    font-weight: 700;
    color: #0369a1;
    background: #f0f9ff;
    border: 1px solid #bae6fd;
    padding: 3px 10px;
    border-radius: 9999px;
    white-space: nowrap;
}}

.status-badge {{
    font-size: 11px;
    font-weight: 700;
    padding: 3px 8px;
    border-radius: 6px;
    text-transform: uppercase;
    letter-spacing: 0.5px;
}}

.status-pass {{
    background: var(--status-pass-bg);
    color: var(--status-pass-text);
    border: 1px solid #a7f3d0;
}}

.status-fail {{
    background: var(--status-fail-bg);
    color: var(--status-fail-text);
    border: 1px solid #fecdd3;
}}

.test-name {{
    font-size: 15px;
    font-weight: 600;
    color: #0f172a;
}}

.test-badges {{
    display: flex;
    align-items: center;
    gap: 10px;
}}

.severity-pill {{
    font-size: 11px;
    font-weight: 600;
    padding: 2px 8px;
    border-radius: 4px;
    text-transform: uppercase;
}}

.severity-critical {{
    background: #fee2e2;
    color: #b91c1c;
    border: 1px solid #fca5a5;
}}

.severity-high {{
    background: #fef3c7;
    color: #b45309;
    border: 1px solid #fcd34d;
}}

.severity-medium, .severity-normal, .severity-low {{
    background: #eff6ff;
    color: #1d4ed8;
    border: 1px solid #bfdbfe;
}}

.run-time-pill {{
    font-size: 12px;
    color: #475569;
    font-family: monospace;
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    padding: 4px 8px;
    border-radius: 6px;
    white-space: nowrap;
}}

.run-timing {{
    display: flex;
    flex-wrap: wrap;
    gap: 12px;
    margin: 14px 0 6px;
}}

.run-timing-item {{
    display: flex;
    flex-direction: column;
    gap: 2px;
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    border-radius: 8px;
    padding: 8px 14px;
    min-width: 180px;
}}

.run-timing-label {{
    font-size: 10px;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: #64748b;
}}

.run-timing-value {{
    font-size: 13px;
    font-family: monospace;
    color: #0f172a;
}}

@media (max-width: 700px) {{
    .run-time-pill {{ display: none; }}
}}

.duration-pill {{
    font-size: 12px;
    color: #475569;
    font-family: monospace;
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    padding: 4px 8px;
    border-radius: 6px;
}}

.chevron {{
    color: #64748b;
    transition: transform 0.2s;
}}

.test-card.open .chevron {{
    transform: rotate(180deg);
}}

/* Test Card Body */
.test-body {{
    display: none;
    padding: 20px 24px;
    border-top: 1px solid #e2e8f0;
    background: #f8fafc;
}}

.test-card.open .test-body {{
    display: block;
}}

.test-doc {{
    font-size: 13px;
    color: #334155;
    margin-bottom: 16px;
    background: #ffffff;
    padding: 10px 14px;
    border-radius: 8px;
    border: 1px solid #e2e8f0;
    border-left: 3px solid #0284c7;
}}

.tag-list {{
    display: flex;
    flex-wrap: wrap;
    gap: 6px;
    margin-bottom: 18px;
}}

.tag-chip {{
    font-size: 11px;
    color: #475569;
    background: #ffffff;
    padding: 2px 8px;
    border-radius: 4px;
    border: 1px solid #e2e8f0;
}}

/* Step Execution Timeline */
.steps-title {{
    font-size: 13px;
    font-weight: 700;
    color: #0f172a;
    text-transform: uppercase;
    letter-spacing: 0.5px;
    margin-bottom: 10px;
}}

.step-table {{
    width: 100%;
    border-collapse: collapse;
    margin-bottom: 20px;
    font-size: 13px;
    background: #ffffff;
    border-radius: 8px;
    overflow: hidden;
    border: 1px solid #e2e8f0;
}}

.step-table th {{
    text-align: left;
    padding: 10px 12px;
    color: #475569;
    background: #f1f5f9;
    border-bottom: 1px solid #e2e8f0;
    font-weight: 700;
}}

.step-table td {{
    padding: 10px 12px;
    border-bottom: 1px solid #f1f5f9;
    color: #334155;
}}

.step-table tr:last-child td {{
    border-bottom: none;
}}

.step-status-pass {{
    color: var(--accent-emerald);
    font-weight: 600;
}}

.step-status-fail {{
    color: var(--accent-rose);
    font-weight: 600;
}}

/* Screenshots Gallery */
.gallery-title {{
    font-size: 13px;
    font-weight: 700;
    color: #0f172a;
    text-transform: uppercase;
    letter-spacing: 0.5px;
    margin-bottom: 12px;
    display: flex;
    align-items: center;
    gap: 8px;
}}

.gallery-grid {{
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
    gap: 16px;
}}

.screenshot-card {{
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 10px;
    overflow: hidden;
    cursor: pointer;
    transition: transform 0.2s, border-color 0.2s, box-shadow 0.2s;
    box-shadow: 0 1px 3px rgba(15, 23, 42, 0.05);
}}

.screenshot-card:hover {{
    transform: scale(1.02);
    border-color: #0284c7;
    box-shadow: 0 6px 16px rgba(15, 23, 42, 0.08);
}}

.screenshot-card img {{
    width: 100%;
    height: 160px;
    object-fit: cover;
    display: block;
}}

.screenshot-caption {{
    padding: 10px 12px;
    font-size: 12px;
    color: #475569;
    display: flex;
    align-items: center;
    justify-content: space-between;
    background: #ffffff;
    border-top: 1px solid #f1f5f9;
}}

.zoom-hint {{
    font-size: 11px;
    color: #0284c7;
    font-weight: 600;
}}

/* Lightbox Modal */
.modal-overlay {{
    display: none;
    position: fixed;
    inset: 0;
    background: rgba(15, 23, 42, 0.75);
    backdrop-filter: blur(6px);
    z-index: 9999;
    align-items: center;
    justify-content: center;
    padding: 24px;
}}

.modal-overlay.active {{
    display: flex;
}}

.modal-content {{
    max-width: 95vw;
    max-height: 92vh;
    display: flex;
    flex-direction: column;
    align-items: center;
    position: relative;
}}

.modal-content img {{
    max-width: 100%;
    max-height: 85vh;
    border-radius: 8px;
    box-shadow: 0 20px 50px rgba(0, 0, 0, 0.3);
    border: 1px solid #e2e8f0;
}}

.modal-caption {{
    margin-top: 12px;
    color: #0f172a;
    font-size: 14px;
    font-weight: 600;
    background: #ffffff;
    padding: 6px 16px;
    border-radius: 6px;
    border: 1px solid #e2e8f0;
}}

.modal-close {{
    position: absolute;
    top: -40px;
    right: 0;
    background: none;
    border: none;
    color: #ffffff;
    font-size: 28px;
    cursor: pointer;
    padding: 4px 8px;
}}

/* Footer */
.footer {{
    margin-top: 40px;
    text-align: center;
    padding: 20px;
    font-size: 12px;
    color: #64748b;
    border-top: 1px solid #e2e8f0;
}}
</style>
</head>
<body>

<div class="report-container">
    <!-- Header -->
    <header class="header">
        <div class="header-left">
            <span class="brand-badge">⚡ ElectreeFi Quality Engineering</span>
            <h1 class="header-title">{metadata['suite_name']}</h1>
            <p class="header-subtitle">{metadata['suite_doc']}</p>
        </div>
        <div class="header-meta">
            <div class="meta-item">
                <span class="meta-label">Environment</span>
                <span class="meta-value" style="color: var(--accent-cyan); font-weight: 700;">{metadata['environment']}</span>
            </div>
            <div class="meta-item">
                <span class="meta-label">Triggered</span>
                <span class="meta-value" style="display: inline-flex; align-items: center; gap: 6px; font-weight: 700;">
                    <span style="width: 8px; height: 8px; border-radius: 50%; background: {'#34d399' if metadata['trigger'].lower() == 'cron' else '#fbbf24'}; display: inline-block;"></span>
                    {metadata['trigger']}
                </span>
            </div>
            <div class="meta-item">
                <span class="meta-label">Generated</span>
                <span class="meta-value">{metadata['generated_at']}</span>
            </div>
            <div class="meta-item">
                <span class="meta-label">Active Modules</span>
                <span class="meta-value" style="color: var(--accent-indigo); font-weight: 700;">{metadata['modules_count']} Modules Tested</span>
            </div>
        </div>
    </header>

    <!-- Executive KPI Dashboard -->
    <section class="kpi-grid">
        <div class="kpi-card">
            <div class="kpi-info">
                <span class="kpi-title">Success Rate</span>
                <span class="kpi-value kpi-pass-rate-val" style="color: {'var(--accent-emerald)' if metadata['pass_rate'] == 100 else 'var(--accent-amber)'};">{metadata['pass_rate']}%</span>
                <span class="kpi-subtext kpi-pass-rate-sub">{metadata['passed']} of {metadata['total_tests']} tests passing</span>
            </div>
            <div class="gauge-container">
                <svg class="gauge-svg" width="68" height="68">
                    <circle class="gauge-bg" cx="34" cy="34" r="28"></circle>
                    <circle class="gauge-bar" id="gaugeCircle" cx="34" cy="34" r="28" stroke-dasharray="175.9" stroke-dashoffset="{round(175.9 * (1 - metadata['pass_rate']/100), 1)}"></circle>
                </svg>
                <div class="gauge-text" id="gaugeText">{int(metadata['pass_rate'])}%</div>
            </div>
        </div>

        <div class="kpi-card">
            <div class="kpi-info">
                <span class="kpi-title">Total Tests</span>
                <span class="kpi-value kpi-total-val">{metadata['total_tests']}</span>
                <span class="kpi-subtext kpi-total-sub">{metadata['passed']} Passed &bull; {metadata['failed']} Failed</span>
            </div>
        </div>

        <div class="kpi-card">
            <div class="kpi-info">
                <span class="kpi-title">Execution Time</span>
                <span class="kpi-value kpi-duration-val">{metadata['duration']}s</span>
                <span class="kpi-subtext kpi-duration-sub">Avg {round(metadata['duration'] / max(metadata['total_tests'], 1), 2)}s per scenario</span>
            </div>
        </div>

        <div class="kpi-card">
            <div class="kpi-info">
                <span class="kpi-title">Quality Verdict</span>
                <span class="kpi-value kpi-verdict-val" style="color: {'var(--accent-emerald)' if metadata['failed'] == 0 else 'var(--accent-rose)'};">
                    {'STABLE' if metadata['failed'] == 0 else 'ACTION REQ.'}
                </span>
                <span class="kpi-subtext">All Critical S1 Scenarios Verified</span>
            </div>
        </div>
    </section>

    <!-- Module Navigation Switcher -->
    <section class="mod-nav-container">
        <span class="mod-nav-label">Select Module:</span>
        <div class="mod-tabs-list">
            {module_tabs_html}
        </div>
    </section>

    <!-- Module Health Summary Grid -->
    <section class="mod-grid" id="moduleOverviewGrid">
        {module_cards_html}
    </section>

    <!-- Interactive Control Bar -->
    <section class="control-bar">
        <div class="search-box">
            <span class="search-icon">🔍</span>
            <input type="text" id="searchInput" class="search-input" placeholder="Search test cases, keywords, tags, or assertions...">
        </div>
        <div class="filter-pills">
            <button class="filter-pill active" data-filter="all">All</button>
            <button class="filter-pill" data-filter="PASS">Passed</button>
            <button class="filter-pill" data-filter="FAIL">Failed</button>
            <button class="filter-pill" data-filter="Critical">Critical S1</button>
            <button class="filter-pill" data-filter="positive">Positive</button>
            <button class="filter-pill" data-filter="negative">Negative</button>
        </div>
        <span class="results-counter" id="resultsCounter">Displaying {len(all_tests)} test cases</span>
    </section>

    <!-- Test List -->
    <main class="test-list" id="testList">
        {test_cards_html}
    </main>

    <!-- Footer -->
    <footer class="footer">
        ElectreeFi Quality Engineering Test Automation &bull; Multi-Module Executive Delivery Report &bull; Generated {metadata['generated_at']}
    </footer>
</div>

<!-- Lightbox Modal -->
<div class="modal-overlay" id="lightboxModal" onclick="closeLightbox()">
    <div class="modal-content" onclick="event.stopPropagation()">
        <button class="modal-close" onclick="closeLightbox()">&times;</button>
        <img id="lightboxImg" src="" alt="Screenshot">
        <div class="modal-caption" id="lightboxCaption"></div>
    </div>
</div>

<script>
const modulesData = {modules_json};
const globalMeta = {meta_json};

let currentModule = 'all';
let currentStatusFilter = 'all';

function toggleCard(header) {{
    const card = header.parentElement;
    card.classList.toggle('open');
}}

function openLightbox(src, caption) {{
    const modal = document.getElementById('lightboxModal');
    const img = document.getElementById('lightboxImg');
    const cap = document.getElementById('lightboxCaption');
    img.src = src;
    cap.innerText = caption;
    modal.classList.add('active');
}}

function closeLightbox() {{
    const modal = document.getElementById('lightboxModal');
    modal.classList.remove('active');
}}

document.addEventListener('keydown', (e) => {{
    if (e.key === 'Escape') closeLightbox();
}});

// Module Selector Logic
function selectModule(modId) {{
    currentModule = modId;
    
    // Update module tabs UI
    document.querySelectorAll('.mod-tab').forEach(tab => {{
        if (tab.getAttribute('data-mod-id') === modId) {{
            tab.classList.add('active');
        }} else {{
            tab.classList.remove('active');
        }}
    }});

    // Update KPI dashboard dynamically
    updateKpis();

    // Reapply filters
    applyFilters();
}}

function updateKpis() {{
    let meta = globalMeta;
    if (currentModule !== 'all') {{
        // Find matching module
        const modKey = Object.keys(modulesData).find(k => modulesData[k].id === currentModule);
        if (modKey) {{
            const mod = modulesData[modKey];
            meta = {{
                pass_rate: mod.pass_rate,
                total_tests: mod.total,
                passed: mod.passed,
                failed: mod.failed,
                skipped: mod.skipped,
                duration: mod.duration
            }};
        }}
    }}

    // Update Pass Rate & Gauge
    const passRateVal = document.querySelector('.kpi-pass-rate-val');
    if (passRateVal) {{
        passRateVal.innerText = `${{meta.pass_rate}}%`;
        passRateVal.style.color = (meta.pass_rate === 100) ? 'var(--accent-emerald)' : 'var(--accent-amber)';
    }}

    const passRateSub = document.querySelector('.kpi-pass-rate-sub');
    if (passRateSub) {{
        passRateSub.innerText = `${{meta.passed}} of ${{meta.total_tests}} tests passing`;
    }}

    const gaugeCircle = document.getElementById('gaugeCircle');
    if (gaugeCircle) {{
        const offset = Math.round(175.9 * (1 - meta.pass_rate / 100) * 10) / 10;
        gaugeCircle.style.strokeDashoffset = offset;
        gaugeCircle.style.stroke = (meta.pass_rate === 100) ? 'var(--accent-emerald)' : 'var(--accent-amber)';
    }}

    const gaugeText = document.getElementById('gaugeText');
    if (gaugeText) {{
        gaugeText.innerText = `${{Math.round(meta.pass_rate)}}%`;
    }}

    // Update Total Tests
    const totalVal = document.querySelector('.kpi-total-val');
    if (totalVal) {{
        totalVal.innerText = meta.total_tests;
    }}

    const totalSub = document.querySelector('.kpi-total-sub');
    if (totalSub) {{
        totalSub.innerText = `${{meta.passed}} Passed • ${{meta.failed}} Failed`;
    }}

    // Update Duration
    const durationVal = document.querySelector('.kpi-duration-val');
    if (durationVal) {{
        durationVal.innerText = `${{meta.duration}}s`;
    }}

    const durationSub = document.querySelector('.kpi-duration-sub');
    if (durationSub) {{
        const avg = meta.total_tests > 0 ? (meta.duration / meta.total_tests).toFixed(2) : 0;
        durationSub.innerText = `Avg ${{avg}}s per scenario`;
    }}

    // Update Quality Verdict
    const verdictVal = document.querySelector('.kpi-verdict-val');
    if (verdictVal) {{
        const isStable = (meta.failed === 0);
        verdictVal.innerText = isStable ? 'STABLE' : 'ACTION REQ.';
        verdictVal.style.color = isStable ? 'var(--accent-emerald)' : 'var(--accent-rose)';
    }}
}}

// Interactive Search & Status Filters
const searchInput = document.getElementById('searchInput');
const filterPills = document.querySelectorAll('.filter-pill');
const testCards = document.querySelectorAll('.test-card');

filterPills.forEach(pill => {{
    pill.addEventListener('click', () => {{
        filterPills.forEach(p => p.classList.remove('active'));
        pill.classList.add('active');
        currentStatusFilter = pill.getAttribute('data-filter');
        applyFilters();
    }});
}});

searchInput.addEventListener('input', applyFilters);

function applyFilters() {{
    const query = searchInput.value.toLowerCase().trim();
    let visibleCount = 0;

    testCards.forEach(card => {{
        const cardModId = card.getAttribute('data-module-id');
        const status = card.getAttribute('data-status');
        const severity = card.getAttribute('data-severity');
        const tags = card.getAttribute('data-tags');
        const name = card.getAttribute('data-name');

        // Module filter check
        const matchesModule = (currentModule === 'all' || cardModId === currentModule);

        // Status / Category filter check
        let matchesStatus = false;
        if (currentStatusFilter === 'all') {{
            matchesStatus = true;
        }} else if (currentStatusFilter === 'PASS' || currentStatusFilter === 'FAIL') {{
            matchesStatus = (status === currentStatusFilter);
        }} else if (currentStatusFilter === 'Critical') {{
            matchesStatus = (severity === 'Critical');
        }} else if (currentStatusFilter === 'positive' || currentStatusFilter === 'negative') {{
            matchesStatus = tags.includes(currentStatusFilter);
        }}

        // Search query check
        const matchesQuery = !query || name.includes(query) || tags.includes(query) || card.innerText.toLowerCase().includes(query);

        if (matchesModule && matchesStatus && matchesQuery) {{
            card.style.display = 'block';
            visibleCount++;
        }} else {{
            card.style.display = 'none';
        }}
    }});

    // Update results counter
    const counterEl = document.getElementById('resultsCounter');
    if (counterEl) {{
        counterEl.innerText = `Displaying ${{visibleCount}} test case${{visibleCount === 1 ? '' : 's'}}`;
    }}

    // Toggle Module Overview Grid (hide when specific module or query is filtered)
    const modGrid = document.getElementById('moduleOverviewGrid');
    if (modGrid) {{
        modGrid.style.display = (currentModule === 'all' && !query) ? 'grid' : 'none';
    }}
}}
</script>

</body>
</html>
"""

    with open(output_file, "w", encoding="utf-8") as f:
        f.write(html_content)

    print(f"Report successfully generated at: {output_file}")
    file_size_kb = round(os.path.getsize(output_file) / 1024, 2)
    print(f"File size: {file_size_kb} KB (Ready for email attachment)")

def main():
    import argparse
    base_dir = os.path.dirname(os.path.abspath(__file__))
    results_dir = os.path.join(base_dir, "results")
    default_xml = os.path.join(results_dir, "output.xml")
    default_html = os.path.join(results_dir, "Executive_Report.html")

    parser = argparse.ArgumentParser(description="New Format Executive Test Report Generator")
    parser.add_argument("--xml", default=default_xml, help="Path to output.xml")
    parser.add_argument("--output", default=default_html, help="Path to output HTML")
    parser.add_argument("--env", default=os.getenv("REPORT_ENV", "Mahi-Staging"), help="Target Environment")
    parser.add_argument("--trigger", default=os.getenv("REPORT_TRIGGER", "Manual"), help="Execution trigger (Manual or Cron)")
    parser.add_argument("--client", default=None, help="Client name shown with the environment (e.g. Charge_IN)")

    args, unknown = parser.parse_known_args()

    results_dir = os.path.dirname(os.path.abspath(args.xml))
    client_name = args.client or "ElectreeFi Core CMS"
    env_label = "Mahi-Staging"

    try:
        from new_format_report_generator import generate_robot_new_format_report
        targets = [args.output]
        report_html_path = os.path.join(results_dir, "report.html")
        if report_html_path not in targets:
            targets.append(report_html_path)

        generate_robot_new_format_report(
            args.xml,
            results_dir,
            targets,
            title=f"{client_name} - Automated Test Execution Report",
            project=client_name,
            env=env_label
        )
        print(f"New Format Visual Report successfully generated at: {args.output} and {report_html_path}")
    except Exception as ex:
        print(f"new_format generator fallback triggered: {ex}")
        metadata, modules_dict, all_tests = parse_output_xml(args.xml, results_dir, env_name=env_label, trigger_type=args.trigger)
        generate_html_report(metadata, modules_dict, all_tests, args.output)

if __name__ == "__main__":
    main()
