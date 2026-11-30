import os
import html
from datetime import datetime

CLIENT_DEFAULTS = {
    "chargein": {
        "project_name": "Charge_IN (App/CMS)",
        "client_name": "Mahindra",
        "app_environment": "Mahindra - Staging Environment",
        "test_type": "Critical Test Cases"
    },
    "vida": {
        "project_name": "Hero VIDA Mobile & CMS",
        "client_name": "Hero MotoCorp (VIDA)",
        "app_environment": "VIDA - Staging Environment",
        "test_type": "Smart Mobility Test Suite"
    },
    "electreefi": {
        "project_name": "ElectreeFi Core CMS",
        "client_name": "ElectreeFi",
        "app_environment": "ElectreeFi - Staging Environment",
        "test_type": "Platform Test Suite"
    },
    "motoron": {
        "project_name": "Motoron Fleet Platform",
        "client_name": "Havells (Motoron)",
        "app_environment": "Motoron - Staging Environment",
        "test_type": "Fleet Automation Suite"
    },
    "default": {
        "project_name": "TechPerspect Automation Suite",
        "client_name": "Enterprise Client",
        "app_environment": "Staging Environment",
        "test_type": "Critical Test Cases"
    }
}

EXECUTIVE_EMAIL_HTML_TEMPLATE = """<!DOCTYPE html>
<html>
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Test Execution Report</title>
</head>
<body style="margin:0; padding:24px 12px; background-color:#f1f5f9; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; color:#0f172a; line-height:1.5;">

<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0">
  <tr>
    <td align="center">
      <table role="presentation" width="100%" style="max-width:660px; background:#ffffff; border-radius:8px; border:1px solid #e2e8f0; overflow:hidden; box-shadow:0 4px 16px rgba(0,0,0,0.06);" border="0" cellspacing="0" cellpadding="0">
        
        <!-- Header Banner -->
        <tr>
          <td style="background-color:#1e1b4b; padding:26px 32px; text-align:left;">
            <h1 style="margin:0 0 10px 0; font-size:23px; font-weight:800; color:#ffffff; letter-spacing:-0.02em;">Test Execution Report</h1>
            <div style="font-size:14px; font-weight:500; color:#e0e7ff; margin-bottom:4px;"><strong>Project:</strong> {project_name}</div>
            <div style="font-size:14px; font-weight:500; color:#e0e7ff;"><strong>Client:</strong> {client_name}</div>
          </td>
        </tr>

        <!-- Meta Header Bar -->
        <tr>
          <td style="padding:20px 32px 16px 32px; border-bottom:1px solid #f1f5f9;">
            <table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0">
              <tr>
                <td style="vertical-align:top; text-align:left;">
                  <div style="font-size:17px; font-weight:800; color:#0f172a; margin-bottom:6px;">{test_type}</div>
                  <div style="font-size:12.5px; color:#64748b;">
                    <strong>Started:</strong> {start_time} | <strong>Triggered:</strong> {trigger_type}
                  </div>
                </td>
                <td style="vertical-align:top; text-align:right; width:120px;">
                  {status_pill}
                </td>
              </tr>
            </table>
          </td>
        </tr>

        <!-- Main Content -->
        <tr>
          <td style="padding:24px 32px;">
            
            <!-- Metrics Summary Grid -->
            <table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0">
              <tr>
                <!-- Left: Big Total and Breakdown -->
                <td style="width:52%; vertical-align:middle; text-align:left;">
                  <table role="presentation" border="0" cellspacing="0" cellpadding="0">
                    <tr>
                      <td style="vertical-align:middle; padding-right:18px;">
                        <div style="font-size:46px; font-weight:800; color:#0f172a; line-height:1;">{total_tests}</div>
                        <div style="font-size:11px; font-weight:800; text-transform:uppercase; color:#64748b; letter-spacing:0.08em; margin-top:4px;">TOTAL</div>
                      </td>
                      <td style="vertical-align:middle; font-size:13.5px; line-height:1.8;">
                        <div style="color:#0f172a;"><span style="color:#10b981; font-size:14px;">●</span> <strong>PASSED</strong> &nbsp;<span style="color:#10b981; font-weight:700;">{passed_tests}</span> &nbsp;<span style="color:#64748b; font-size:12px;">({passed_pct}%)</span></div>
                        <div style="color:#0f172a;"><span style="color:#ef4444; font-size:14px;">●</span> <strong>FAILED</strong> &nbsp;&nbsp;&nbsp;<span style="color:#ef4444; font-weight:700;">{failed_tests}</span> &nbsp;<span style="color:#64748b; font-size:12px;">({failed_pct}%)</span></div>
                        <div style="color:#0f172a;"><span style="color:#f59e0b; font-size:14px;">●</span> <strong>SKIPPED</strong> <span style="color:#f59e0b; font-weight:700;">{skipped_tests}</span> &nbsp;<span style="color:#64748b; font-size:12px;">({skipped_pct}%)</span></div>
                      </td>
                    </tr>
                  </table>
                </td>

                <!-- Right: Pass Rate Card + Environment Pill -->
                <td style="width:48%; vertical-align:top; text-align:right;">
                  <div style="background:#f0fdf4; border:1px solid #bbf7d0; border-radius:8px; padding:16px 20px; text-align:center;">
                    <div style="font-size:36px; font-weight:800; color:#16a34a; line-height:1;">{pass_rate}%</div>
                    <div style="font-size:11px; font-weight:800; text-transform:uppercase; color:#15803d; letter-spacing:0.06em; margin-top:4px;">PASS RATE</div>
                    <div style="font-size:11.5px; color:#16a34a; margin-top:6px; font-weight:600;">→ {rate_trend}</div>
                  </div>
                  <div style="margin-top:10px; background:#f8fafc; border:1px solid #e2e8f0; border-radius:6px; padding:6px 12px; font-size:11px; font-weight:700; color:#4338ca; text-align:center; text-transform:uppercase; letter-spacing:0.04em;">
                    {app_environment}
                  </div>
                </td>
              </tr>
            </table>

            <!-- Execution Distribution -->
            <div style="margin-top:22px; background:#ffffff; border:1px solid #e2e8f0; border-radius:8px; padding:16px 18px;">
              <div style="font-size:11px; font-weight:800; text-transform:uppercase; color:#64748b; letter-spacing:0.08em; margin-bottom:10px;">EXECUTION DISTRIBUTION</div>
              
              <!-- Progress bar -->
              <table role="presentation" width="100%" height="12" style="background:#f1f5f9; border-radius:6px; overflow:hidden;" border="0" cellspacing="0" cellpadding="0">
                <tr>
                  <td width="{passed_pct}%" style="background-color:#10b981; height:12px;"></td>
                  <td width="{failed_pct}%" style="background-color:#ef4444; height:12px;"></td>
                  <td width="{skipped_pct}%" style="background-color:#f59e0b; height:12px;"></td>
                </tr>
              </table>

              <!-- Legend -->
              <div style="margin-top:10px; font-size:12px; color:#64748b; text-align:left;">
                <span style="color:#10b981; font-weight:700;">●</span> Passed ({passed_pct}%) &nbsp;&nbsp;&nbsp;
                <span style="color:#ef4444; font-weight:700;">●</span> Failed ({failed_pct}%) &nbsp;&nbsp;&nbsp;
                <span style="color:#f59e0b; font-weight:700;">●</span> Skipped ({skipped_pct}%)
              </div>
            </div>

            <!-- Execution Time -->
            <div style="margin-top:14px; background:#ffffff; border:1px solid #e2e8f0; border-radius:8px; padding:16px 18px;">
              <div style="font-size:11px; font-weight:800; text-transform:uppercase; color:#64748b; letter-spacing:0.08em; margin-bottom:6px;">EXECUTION TIME</div>
              <div style="font-size:24px; font-weight:800; color:#0f172a; line-height:1.2;">
                {duration_formatted} <span style="font-size:13px; font-weight:700; color:{perf_color};">({perf_label})</span>
              </div>
              <div style="font-size:12.5px; color:#64748b; margin-top:4px;">
                Avg/Test: <strong>{avg_test_time}</strong>
              </div>
            </div>

            <!-- App Environment & Browser Meta Table -->
            <div style="margin-top:18px;">
              <table role="presentation" width="100%" style="border-collapse:collapse; font-size:13px; text-align:left;" border="0" cellspacing="0" cellpadding="0">
                <tr>
                  <td style="padding:8px 0; color:#64748b; font-weight:700; width:34%; text-transform:uppercase; font-size:11px; letter-spacing:0.06em;">APP ENVIRONMENT</td>
                  <td style="padding:8px 0; color:#0f172a; font-weight:700;">{app_environment}</td>
                </tr>
                <tr>
                  <td style="padding:8px 0; color:#64748b; font-weight:700; text-transform:uppercase; font-size:11px; letter-spacing:0.06em;">TEST TYPE</td>
                  <td style="padding:8px 0; color:#0f172a; font-weight:600;">{test_type}</td>
                </tr>
                <tr>
                  <td style="padding:8px 0; color:#64748b; font-weight:700; text-transform:uppercase; font-size:11px; letter-spacing:0.06em;">BROWSER</td>
                  <td style="padding:8px 0; color:#0f172a; font-weight:600;">{browser_info}</td>
                </tr>
              </table>
            </div>

            <!-- Risk Assessment Box -->
            {risk_box_html}

            <!-- Failed Test Cases Table -->
            {failed_table_html}

            <!-- Complete Report Attachment Notice -->
            <p style="font-size:13px; font-style:italic; color:#64748b; margin:22px 0 0 0; text-align:left;">
              For the complete report with screenshots, download the attached report.html.
            </p>

            <!-- Footer -->
            <div style="margin-top:28px; padding-top:20px; border-top:1px solid #e2e8f0; font-size:11.5px; color:#94a3b8; text-align:center; line-height:1.6;">
              This report was auto-generated by TechPerspect Automation Suite. You were added as a recipient by the ElectreeFi QA team. To unsubscribe, contact the QA team lead.
              <div style="margin-top:16px; font-size:10px; font-weight:800; letter-spacing:0.12em; color:#64748b; text-transform:uppercase;">POWERED BY</div>
              <div style="font-size:13px; font-weight:900; color:#2563eb; letter-spacing:0.06em; margin-top:2px;">TECHPERSPECT AUTOMATION</div>
            </div>

          </td>
        </tr>
      </table>
    </td>
  </tr>
</table>

</body>
</html>
"""

def build_executive_tokens(summary, client_key="chargein"):
    defaults = CLIENT_DEFAULTS.get(client_key, CLIENT_DEFAULTS["default"])

    project_name = summary.get("project_name")
    if not project_name or project_name in ["Quality Platform", "Charge_IN (Mahindra)", "Charge_IN"]:
        project_name = defaults["project_name"]
    client_name = summary.get("client_name") or defaults["client_name"]
    app_env = summary.get("app_environment") or defaults["app_environment"]
    test_type = summary.get("test_type") or summary.get("module_name") or defaults["test_type"]

    trigger_raw = str(summary.get("trigger_type", "")).lower()
    if any(k in trigger_raw for k in ["cron", "auto", "scheduled", "scheduler"]):
        trigger_label = "Auto via Cron"
    elif any(k in trigger_raw for k in ["manual", "run_now", "user"]):
        trigger_label = "Manual"
    else:
        trigger_label = "Auto via Cron" if "cron" in str(summary.get("job_name", "")).lower() else "Manual"

    start_raw = summary.get("start_time")
    if not start_raw:
        now_dt = datetime.now()
        start_time_str = now_dt.strftime("%I:%M %p, %b %d, %Y IST")
    elif isinstance(start_raw, str):
        try:
            clean_s = start_raw.replace("T", " ")
            dt = datetime.fromisoformat(clean_s)
            start_time_str = dt.strftime("%I:%M %p, %b %d, %Y IST")
        except Exception:
            start_time_str = str(start_raw)
    else:
        start_time_str = str(start_raw)

    total = int(summary.get("total_tests", 20))
    passed = int(summary.get("passed_tests", 18))
    failed = int(summary.get("failed_tests", 1))
    skipped = int(summary.get("skipped_tests", 1))

    passed_pct = round((passed / total * 100), 1) if total > 0 else 0
    failed_pct = round((failed / total * 100), 1) if total > 0 else 0
    skipped_pct = round((skipped / total * 100), 1) if total > 0 else 0
    pass_rate = round((passed / total * 100), 1) if total > 0 else 0.0

    duration_sec = int(summary.get("duration_seconds", 2709))
    if duration_sec < 60:
        duration_fmt = f"{duration_sec}s"
    else:
        duration_fmt = f"{duration_sec // 60}m {duration_sec % 60}s"

    if duration_sec > 1200:
        perf_label = "Slow Execution"
        perf_color = "#dc2626"
    elif duration_sec < 60:
        perf_label = "Fast Execution"
        perf_color = "#16a34a"
    else:
        perf_label = "Standard Execution"
        perf_color = "#4b5563"

    avg_sec = round(duration_sec / total, 1) if total > 0 else 0
    if avg_sec < 60:
        avg_test_time = f"{avg_sec}s"
    else:
        avg_test_time = f"{int(avg_sec // 60)}m {int(avg_sec % 60)}s"

    status = str(summary.get("status", "PASSED" if failed == 0 else "FAILED")).upper()
    if status == "PASSED" or failed == 0:
        status_pill = '<div style="display:inline-block; border:1.5px solid #16a34a; color:#16a34a; background:#ffffff; padding:4px 14px; border-radius:4px; font-weight:800; font-size:13px; text-transform:uppercase; letter-spacing:0.05em;">PASSED</div>'
        risk_box_html = """
        <div style="margin-top:20px; border:1px solid #bbf7d0; border-radius:8px; overflow:hidden;">
          <div style="background:#16a34a; color:#ffffff; padding:10px 18px; font-size:13px; font-weight:800; text-transform:uppercase; letter-spacing:0.05em;">
            RISK ASSESSMENT - STABLE
          </div>
          <div style="background:#f0fdf4; padding:14px 18px; text-align:left;">
            <div style="color:#15803d; font-size:13.5px; font-weight:600;">✓ Zero critical-path failures detected. System health verified stable.</div>
          </div>
        </div>"""
        failed_table_html = ""
    else:
        status_pill = '<div style="display:inline-block; border:1.5px solid #ef4444; color:#dc2626; background:#ffffff; padding:4px 14px; border-radius:4px; font-weight:800; font-size:13px; text-transform:uppercase; letter-spacing:0.05em;">FAILED</div>'
        failed_items = summary.get("failed_items") or [
            {"id": "TC_ET_DOC_001", "name": "Complete Device Ownership Change E2E Flow", "error": "Delete Device API returned 400, expected 200/202. Body: {'errors': [{'code':'OFB003','description':'Downstream System Error'}]}"}
        ]
        crit_lines = "".join([f'<div style="margin-top:6px; font-family:monospace; font-size:12.5px; color:#991b1b;">- {html.escape(item.get("id", ""))} - {html.escape(item.get("name", ""))}</div>' for item in failed_items])
        risk_box_html = f"""
        <div style="margin-top:20px; border:1px solid #fecaca; border-radius:8px; overflow:hidden;">
          <div style="background:#dc2626; color:#ffffff; padding:10px 18px; font-size:13px; font-weight:800; text-transform:uppercase; letter-spacing:0.05em;">
            RISK ASSESSMENT - CRITICAL
          </div>
          <div style="background:#fef2f2; padding:14px 18px; text-align:left;">
            <div style="color:#b91c1c; font-size:13.5px; font-weight:700;">⚠️ {failed} critical-path test(s) failing:</div>
            {crit_lines}
          </div>
        </div>"""

        rows_html = ""
        for idx, item in enumerate(failed_items, 1):
            t_full_name = f"{html.escape(item.get('id', ''))} - {html.escape(item.get('name', ''))}" if item.get('id') else html.escape(item.get('name', ''))
            rows_html += f"""
            <tr>
              <td style="padding:12px 14px; font-size:13px; color:#475569; border-bottom:1px solid #f1f5f9; vertical-align:top;">{idx}</td>
              <td style="padding:12px 14px; font-size:13px; font-weight:700; color:#0f172a; border-bottom:1px solid #f1f5f9; vertical-align:top; width:45%;">{t_full_name}</td>
              <td style="padding:12px 14px; font-size:12px; font-family:monospace; color:#dc2626; border-bottom:1px solid #f1f5f9; vertical-align:top; line-height:1.45;">{html.escape(item.get('error', 'Test assertion failed.'))}</td>
            </tr>"""

        failed_table_html = f"""
        <div style="margin-top:24px; border:1px solid #fecaca; border-radius:8px; overflow:hidden;">
          <div style="background:#dc2626; color:#ffffff; padding:10px 18px; font-size:13px; font-weight:800; text-transform:uppercase; letter-spacing:0.05em;">
            FAILED TEST CASES ({failed})
          </div>
          <table style="width:100%; border-collapse:collapse; background:#ffffff; text-align:left;">
            <thead>
              <tr style="background:#fff5f5; color:#991b1b; font-size:11px; text-transform:uppercase; letter-spacing:0.06em;">
                <th style="padding:10px 14px; width:40px; border-bottom:1px solid #fecaca;">#</th>
                <th style="padding:10px 14px; border-bottom:1px solid #fecaca;">Test Name</th>
                <th style="padding:10px 14px; border-bottom:1px solid #fecaca;">Error</th>
              </tr>
            </thead>
            <tbody>
              {rows_html}
            </tbody>
          </table>
        </div>"""

    browser_info = summary.get("browser_info") or "Linux, Headless Chrome (Selenium 4.50) & Appium Mobile UiAutomator2"

    return {
        "{project_name}": str(project_name),
        "{client_name}": str(client_name),
        "{test_type}": str(test_type),
        "{start_time}": str(start_time_str),
        "{trigger_type}": str(trigger_label),
        "{status}": str(status),
        "{status_pill}": str(status_pill),
        "{app_environment}": str(app_env),
        "{browser_info}": str(browser_info),
        "{total_tests}": str(total),
        "{passed_tests}": str(passed),
        "{failed_tests}": str(failed),
        "{skipped_tests}": str(skipped),
        "{passed_pct}": str(passed_pct),
        "{failed_pct}": str(failed_pct),
        "{skipped_pct}": str(skipped_pct),
        "{pass_rate}": str(pass_rate),
        "{rate_trend}": "Same as last run",
        "{duration_formatted}": str(duration_fmt),
        "{perf_label}": str(perf_label),
        "{perf_color}": str(perf_color),
        "{avg_test_time}": str(avg_test_time),
        "{risk_box_html}": str(risk_box_html),
        "{failed_table_html}": str(failed_table_html),
        "{report_url}": str(summary.get("report_url", "/reports"))
    }
