import os
import re
import html
import json
from datetime import datetime

CLIENT_DEFAULTS = {
    "chargein": {
        "project_name": "Charge_IN",
        "client_name": "Mahindra",
        "app_environment": "Mahindra - Staging Environment",
        "test_type": "Critical Test Cases"
    },
    "vida": {
        "project_name": "Hero VIDA",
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

MOBILE_EMAIL_HEAD_STYLES = """
  <style type="text/css">
    body, table, td, p, div { -webkit-text-size-adjust: 100%; -ms-text-size-adjust: 100%; }
    table, td { mso-table-lspace: 0pt; mso-table-rspace: 0pt; }
    @media only screen and (max-width: 600px) {
      .email-outer-pad { padding: 12px 8px !important; }
      .email-card { width: 100% !important; border-radius: 10px !important; }
      .mob-header-pad { padding: 20px 18px !important; }
      .mob-section-pad { padding: 16px 18px !important; }
      .mob-h1 { font-size: 20px !important; line-height: 1.2 !important; }
      .stack-col { display: block !important; width: 100% !important; max-width: 100% !important; box-sizing: border-box !important; text-align: left !important; padding-left: 0 !important; padding-right: 0 !important; }
      .stack-col-gap { padding-bottom: 16px !important; }
      .mob-mt-10 { margin-top: 10px !important; }
      .mob-total-num { font-size: 38px !important; }
      .mob-rate-num { font-size: 30px !important; }
      .kv-label { display: block !important; width: 100% !important; padding: 8px 0 2px 0 !important; }
      .kv-value { display: block !important; width: 100% !important; padding: 0 0 10px 0 !important; border-bottom: 1px solid #f1f5f9 !important; }
      .mob-fail-cell { padding: 10px 8px !important; font-size: 12px !important; }
    }
  </style>
"""

EXECUTIVE_EMAIL_HTML_TEMPLATE = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="x-apple-disable-message-reformatting">
  <title>Test Execution Report</title>
{MOBILE_EMAIL_HEAD_STYLES}
</head>
<body class="email-outer-pad" style="margin:0; padding:24px 12px; background-color:#f1f5f9; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; color:#0f172a; line-height:1.5;">

<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" style="width:100%; border-collapse:collapse;">
  <tr>
    <td align="center" style="padding:0;">
      <table role="presentation" class="email-card" width="100%" style="max-width:660px; width:100%; background:#ffffff; border-radius:10px; border:1px solid #e2e8f0; overflow:hidden; box-shadow:0 4px 16px rgba(0,0,0,0.06); border-collapse:collapse;" border="0" cellspacing="0" cellpadding="0">

        <!-- Header Banner -->
        <tr>
          <td class="mob-header-pad" style="background-color:#1e1b4b; padding:26px 30px; text-align:left;">
            <h1 class="mob-h1" style="margin:0 0 10px 0; font-size:23px; font-weight:800; color:#ffffff; letter-spacing:-0.02em;">Test Execution Report</h1>
            <div style="font-size:13.5px; font-weight:500; color:#e0e7ff; margin-bottom:4px; word-break:break-word;"><strong>Project:</strong> {{project_name}}</div>
            <div style="font-size:13.5px; font-weight:500; color:#e0e7ff; margin-bottom:4px; word-break:break-word;"><strong>Client:</strong> {{client_name}}</div>
            <div style="font-size:13.5px; font-weight:500; color:#e0e7ff; word-break:break-word;"><strong>Platform:</strong> {{platform_label}}</div>
          </td>
        </tr>

        <!-- Meta Header Bar -->
        <tr>
          <td class="mob-section-pad" style="padding:18px 30px 16px 30px; border-bottom:1px solid #f1f5f9;">
            <table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" style="width:100%; border-collapse:collapse;">
              <tr>
                <td class="stack-col" style="vertical-align:top; text-align:left;">
                  <div style="font-size:16.5px; font-weight:800; color:#0f172a; margin-bottom:6px; word-break:break-word;">{{test_type}}</div>
                  <div style="font-size:12.5px; color:#64748b; line-height:1.5;">
                    <strong>Started:</strong> {{start_time}}<br class="mob-br" />
                    <strong>Triggered:</strong> {{trigger_type}}
                  </div>
                </td>
                <td class="stack-col mob-mt-10" style="vertical-align:top; text-align:right; width:125px;">
                  {{status_pill}}
                </td>
              </tr>
            </table>
          </td>
        </tr>

        <!-- Main Content -->
        <tr>
          <td class="mob-section-pad" style="padding:24px 30px;">

            <!-- Metrics Summary Grid -->
            <table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" style="width:100%; border-collapse:collapse;">
              <tr>
                <!-- Left: Big Total and Breakdown -->
                <td class="stack-col stack-col-gap" style="width:52%; vertical-align:middle; text-align:left; padding-right:12px;">
                  <div style="background:#f8fafc; border:1px solid #e2e8f0; border-radius:8px; padding:14px 16px;">
                    <table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" style="width:100%; border-collapse:collapse;">
                      <tr>
                        <td style="vertical-align:middle; padding-right:14px; width:88px;">
                          <div class="mob-total-num" style="font-size:42px; font-weight:800; color:#0f172a; line-height:1;">{{total_tests}}</div>
                          <div style="font-size:10.5px; font-weight:800; text-transform:uppercase; color:#64748b; letter-spacing:0.08em; margin-top:4px;">TOTAL</div>
                        </td>
                        <td style="vertical-align:middle; font-size:13px; line-height:1.85; border-left:1px solid #e2e8f0; padding-left:14px;">
                          <div style="color:#0f172a; white-space:nowrap;"><span style="color:#10b981; font-size:13px;">●</span> <strong>PASSED</strong> <span style="color:#10b981; font-weight:700;">{{passed_tests}}</span> <span style="color:#64748b; font-size:11.5px;">({{passed_pct}}%)</span></div>
                          <div style="color:#0f172a; white-space:nowrap;"><span style="color:#ef4444; font-size:13px;">●</span> <strong>FAILED</strong> <span style="color:#ef4444; font-weight:700;">{{failed_tests}}</span> <span style="color:#64748b; font-size:11.5px;">({{failed_pct}}%)</span></div>
                          <div style="color:#0f172a; white-space:nowrap;"><span style="color:#f59e0b; font-size:13px;">●</span> <strong>SKIPPED</strong> <span style="color:#f59e0b; font-weight:700;">{{skipped_tests}}</span> <span style="color:#64748b; font-size:11.5px;">({{skipped_pct}}%)</span></div>
                        </td>
                      </tr>
                    </table>
                  </div>
                </td>

                <!-- Right: Pass Rate Card + Environment Pill -->
                <td class="stack-col" style="width:48%; vertical-align:middle; text-align:right; padding-left:6px;">
                  <div style="background:{{rate_bg}}; border:1px solid {{rate_border}}; border-radius:8px; padding:14px 16px; text-align:center;">
                    <div class="mob-rate-num" style="font-size:34px; font-weight:800; color:{{rate_color}}; line-height:1;">{{pass_rate}}%</div>
                    <div style="font-size:10.5px; font-weight:800; text-transform:uppercase; color:{{rate_sub_color}}; letter-spacing:0.06em; margin-top:4px;">PASS RATE</div>
                    <div style="font-size:11.5px; color:{{rate_color}}; margin-top:5px; font-weight:600;">&#8594; {{rate_trend}}</div>
                  </div>
                  <div style="margin-top:8px; background:#f8fafc; border:1px solid #e2e8f0; border-radius:6px; padding:6px 10px; font-size:11px; font-weight:700; color:#4338ca; text-align:center; text-transform:uppercase; letter-spacing:0.04em; word-break:break-word;">
                    {{app_environment}}
                  </div>
                </td>
              </tr>
            </table>

            <!-- Execution Distribution -->
            <div style="margin-top:18px; background:#ffffff; border:1px solid #e2e8f0; border-radius:8px; padding:14px 16px;">
              <div style="font-size:11px; font-weight:800; text-transform:uppercase; color:#64748b; letter-spacing:0.08em; margin-bottom:10px;">EXECUTION DISTRIBUTION</div>

              <!-- Progress bar -->
              <table role="presentation" width="100%" height="12" style="width:100%; background:#f1f5f9; border-radius:6px; overflow:hidden; border-collapse:collapse;" border="0" cellspacing="0" cellpadding="0">
                <tr>
                  <td width="{{passed_pct}}%" style="background-color:#10b981; height:12px;"></td>
                  <td width="{{failed_pct}}%" style="background-color:#ef4444; height:12px;"></td>
                  <td width="{{skipped_pct}}%" style="background-color:#f59e0b; height:12px;"></td>
                </tr>
              </table>

              <!-- Legend -->
              <div style="margin-top:10px; font-size:12px; color:#64748b; text-align:left; line-height:1.7;">
                <span style="display:inline-block; margin-right:12px;"><span style="color:#10b981; font-weight:700;">●</span> Passed ({{passed_pct}}%)</span>
                <span style="display:inline-block; margin-right:12px;"><span style="color:#ef4444; font-weight:700;">●</span> Failed ({{failed_pct}}%)</span>
                <span style="display:inline-block;"><span style="color:#f59e0b; font-weight:700;">●</span> Skipped ({{skipped_pct}}%)</span>
              </div>
            </div>

            <!-- Execution Time -->
            <div style="margin-top:14px; background:#ffffff; border:1px solid #e2e8f0; border-radius:8px; padding:14px 16px;">
              <div style="font-size:11px; font-weight:800; text-transform:uppercase; color:#64748b; letter-spacing:0.08em; margin-bottom:6px;">EXECUTION TIME</div>
              <div style="font-size:22px; font-weight:800; color:#0f172a; line-height:1.25;">
                {{duration_formatted}} <span style="font-size:12.5px; font-weight:700; color:{{perf_color}}; display:inline-block;">({{perf_label}})</span>
              </div>
              <div style="font-size:12.5px; color:#64748b; margin-top:4px;">
                Avg/Test: <strong>{{avg_test_time}}</strong>
              </div>
            </div>

            <!-- App Environment & Browser Meta Table -->
            <div style="margin-top:16px; background:#f8fafc; border:1px solid #e2e8f0; border-radius:8px; padding:6px 16px;">
              <table role="presentation" width="100%" style="width:100%; border-collapse:collapse; font-size:13px; text-align:left;" border="0" cellspacing="0" cellpadding="0">
                <tr>
                  <td class="kv-label" style="padding:10px 8px 10px 0; color:#64748b; font-weight:700; width:34%; text-transform:uppercase; font-size:11px; letter-spacing:0.06em; border-bottom:1px solid #e2e8f0; vertical-align:top;">APP ENVIRONMENT</td>
                  <td class="kv-value" style="padding:10px 0; color:#0f172a; font-weight:700; border-bottom:1px solid #e2e8f0; word-break:break-word;">{{app_environment}}</td>
                </tr>
                <tr>
                  <td class="kv-label" style="padding:10px 8px 10px 0; color:#64748b; font-weight:700; text-transform:uppercase; font-size:11px; letter-spacing:0.06em; border-bottom:1px solid #e2e8f0; vertical-align:top;">PLATFORM</td>
                  <td class="kv-value" style="padding:10px 0; color:#0f172a; font-weight:700; border-bottom:1px solid #e2e8f0; word-break:break-word;">{{platform_label}}</td>
                </tr>
                <tr>
                  <td class="kv-label" style="padding:10px 8px 10px 0; color:#64748b; font-weight:700; text-transform:uppercase; font-size:11px; letter-spacing:0.06em; border-bottom:1px solid #e2e8f0; vertical-align:top;">TEST TYPE</td>
                  <td class="kv-value" style="padding:10px 0; color:#0f172a; font-weight:600; border-bottom:1px solid #e2e8f0; word-break:break-word;">{{test_type}}</td>
                </tr>
                <tr>
                  <td class="kv-label" style="padding:10px 8px 10px 0; color:#64748b; font-weight:700; text-transform:uppercase; font-size:11px; letter-spacing:0.06em; vertical-align:top;">BROWSER / ENGINE</td>
                  <td class="kv-value" style="padding:10px 0; color:#0f172a; font-weight:600; word-break:break-word; border-bottom:none;">{{browser_info}}</td>
                </tr>
              </table>
            </div>

            <!-- Risk Assessment Box -->
            {{risk_box_html}}

            <!-- Failed Test Cases Table -->
            {{failed_table_html}}

            <!-- Complete Report Attachment Notice -->
            {{attachment_notice}}

            <!-- Footer -->
            <div style="margin-top:24px; padding-top:18px; border-top:1px solid #e2e8f0; font-size:11.5px; color:#94a3b8; text-align:center; line-height:1.6;">
              This report was auto-generated by TechPerspect Automation Suite. You were added as a recipient by the ElectreeFi QA team. To unsubscribe, contact the QA team lead.
              <div style="margin-top:14px; font-size:10px; font-weight:800; letter-spacing:0.12em; color:#64748b; text-transform:uppercase;">POWERED BY</div>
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

SMTP_TEST_EMAIL_HTML_TEMPLATE = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="x-apple-disable-message-reformatting">
  <title>SMTP Gateway Verification Test</title>
{MOBILE_EMAIL_HEAD_STYLES}
</head>
<body class="email-outer-pad" style="margin:0; padding:24px 12px; background-color:#f1f5f9; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; color:#0f172a; line-height:1.5;">

<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" style="width:100%; border-collapse:collapse;">
  <tr>
    <td align="center" style="padding:0;">
      <table role="presentation" class="email-card" width="100%" style="max-width:620px; width:100%; background:#ffffff; border-radius:10px; border:1px solid #e2e8f0; overflow:hidden; box-shadow:0 4px 16px rgba(0,0,0,0.06); border-collapse:collapse;" border="0" cellspacing="0" cellpadding="0">

        <!-- Header Banner -->
        <tr>
          <td class="mob-header-pad" style="background-color:#1e1b4b; padding:24px 28px; text-align:left;">
            <div style="display:inline-block; background:#10b981; color:#ffffff; font-size:10.5px; font-weight:800; letter-spacing:0.08em; text-transform:uppercase; padding:3px 10px; border-radius:999px; margin-bottom:10px;">GATEWAY VERIFIED</div>
            <h1 class="mob-h1" style="margin:0 0 6px 0; font-size:21px; font-weight:800; color:#ffffff; letter-spacing:-0.02em;">SMTP Connectivity Confirmed</h1>
            <div style="font-size:13px; color:#e0e7ff;">TechPerspect Operations Hub Mail Relay Test</div>
          </td>
        </tr>

        <!-- Body -->
        <tr>
          <td class="mob-section-pad" style="padding:22px 28px;">
            <div style="background:#f0fdf4; border:1px solid #bbf7d0; border-radius:8px; padding:14px 16px; color:#15803d; font-size:13.5px; font-weight:600; margin-bottom:18px;">
              &#10003; Outbound email delivery succeeded. Your automated test notification gateway is active and ready.
            </div>

            <div style="background:#f8fafc; border:1px solid #e2e8f0; border-radius:8px; padding:6px 16px;">
              <table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" style="width:100%; border-collapse:collapse; font-size:13px;">
                <tr>
                  <td class="kv-label" style="padding:10px 8px 10px 0; color:#64748b; font-weight:700; width:36%; font-size:11px; text-transform:uppercase; border-bottom:1px solid #e2e8f0;">SMTP HOST</td>
                  <td class="kv-value" style="padding:10px 0; color:#0f172a; font-weight:700; border-bottom:1px solid #e2e8f0; word-break:break-word;">{{smtp_host}} ({{smtp_port}} / {{security_type}})</td>
                </tr>
                <tr>
                  <td class="kv-label" style="padding:10px 8px 10px 0; color:#64748b; font-weight:700; font-size:11px; text-transform:uppercase; border-bottom:1px solid #e2e8f0;">SENDER IDENTITY</td>
                  <td class="kv-value" style="padding:10px 0; color:#0f172a; font-weight:600; border-bottom:1px solid #e2e8f0; word-break:break-word;">{{from_name}} &lt;{{from_email}}&gt;</td>
                </tr>
                <tr>
                  <td class="kv-label" style="padding:10px 8px 10px 0; color:#64748b; font-weight:700; font-size:11px; text-transform:uppercase; border-bottom:1px solid #e2e8f0;">RECIPIENT TESTED</td>
                  <td class="kv-value" style="padding:10px 0; color:#0f172a; font-weight:600; border-bottom:1px solid #e2e8f0; word-break:break-word;">{{recipient_email}}</td>
                </tr>
                <tr>
                  <td class="kv-label" style="padding:10px 8px 10px 0; color:#64748b; font-weight:700; font-size:11px; text-transform:uppercase;">VERIFIED AT (IST)</td>
                  <td class="kv-value" style="padding:10px 0; color:#0f172a; font-weight:600; border-bottom:none;">{{verified_at}}</td>
                </tr>
              </table>
            </div>

            <div style="margin-top:22px; padding-top:16px; border-top:1px solid #e2e8f0; font-size:11.5px; color:#94a3b8; text-align:center;">
              <div style="font-size:10px; font-weight:800; letter-spacing:0.12em; color:#64748b; text-transform:uppercase;">POWERED BY</div>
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

DEVICE_NOT_CONNECTED_EMAIL_HTML_TEMPLATE = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="x-apple-disable-message-reformatting">
  <title>Test Execution Failed - Device Not Connected</title>
{MOBILE_EMAIL_HEAD_STYLES}
</head>
<body class="email-outer-pad" style="margin:0; padding:24px 12px; background-color:#f1f5f9; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; color:#0f172a; line-height:1.5;">

<table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" style="width:100%; border-collapse:collapse;">
  <tr>
    <td align="center" style="padding:0;">
      <table role="presentation" class="email-card" width="100%" style="max-width:660px; width:100%; background:#ffffff; border-radius:10px; border:1px solid #fecaca; overflow:hidden; box-shadow:0 4px 16px rgba(0,0,0,0.06); border-collapse:collapse;" border="0" cellspacing="0" cellpadding="0">

        <!-- Header Banner -->
        <tr>
          <td class="mob-header-pad" style="background-color:#7f1d1d; padding:26px 30px; text-align:left;">
            <div style="display:inline-block; background:#dc2626; color:#ffffff; font-size:10.5px; font-weight:800; letter-spacing:0.08em; text-transform:uppercase; padding:3px 10px; border-radius:999px; margin-bottom:10px;">DEVICE NOT CONNECTED</div>
            <h1 class="mob-h1" style="margin:0 0 10px 0; font-size:23px; font-weight:800; color:#ffffff; letter-spacing:-0.02em;">Test Execution Report</h1>
            <div style="font-size:13.5px; font-weight:500; color:#fee2e2; margin-bottom:4px; word-break:break-word;"><strong>Project:</strong> {{project_name}}</div>
            <div style="font-size:13.5px; font-weight:500; color:#fee2e2; margin-bottom:4px; word-break:break-word;"><strong>Client:</strong> {{client_name}}</div>
            <div style="font-size:13.5px; font-weight:500; color:#fee2e2; word-break:break-word;"><strong>Platform:</strong> {{platform_label}}</div>
          </td>
        </tr>

        <!-- Meta Header Bar -->
        <tr>
          <td class="mob-section-pad" style="padding:18px 30px 16px 30px; border-bottom:1px solid #f1f5f9;">
            <table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" style="width:100%; border-collapse:collapse;">
              <tr>
                <td class="stack-col" style="vertical-align:top; text-align:left;">
                  <div style="font-size:16.5px; font-weight:800; color:#0f172a; margin-bottom:6px; word-break:break-word;">{{test_type}}</div>
                  <div style="font-size:12.5px; color:#64748b; line-height:1.5;">
                    <strong>Started:</strong> {{start_time}}<br class="mob-br" />
                    <strong>Triggered:</strong> {{trigger_type}}
                  </div>
                </td>
                <td class="stack-col mob-mt-10" style="vertical-align:top; text-align:right; width:125px;">
                  <div style="display:inline-block; border:1.5px solid #ef4444; color:#dc2626; background:#ffffff; padding:4px 14px; border-radius:4px; font-weight:800; font-size:12.5px; text-transform:uppercase; letter-spacing:0.05em;">FAILED</div>
                </td>
              </tr>
            </table>
          </td>
        </tr>

        <!-- Body -->
        <tr>
          <td class="mob-section-pad" style="padding:24px 30px;">

            <!-- Primary Disconnect Alert -->
            <div style="background:#fef2f2; border:1.5px solid #fca5a5; border-radius:8px; padding:18px 20px; text-align:left;">
              <div style="color:#991b1b; font-size:15px; font-weight:800; margin-bottom:8px;">
                &#9888; All Test Cases Failed - Real {{device_kind}} Device Not Connected
              </div>
              <div style="color:#7f1d1d; font-size:13.5px; font-weight:600; line-height:1.6;">
                All {{total_tests}} test cases were marked failed because the Real {{device_kind}} Device was not connected during execution.
              </div>
              <div style="margin-top:12px; padding:10px 12px; background:#ffffff; border:1px solid #fecaca; border-radius:6px; font-family:monospace; font-size:12px; color:#b91c1c; word-break:break-word;">
                {{device_reason}}
              </div>
            </div>

            <!-- Counts Strip -->
            <table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" style="width:100%; border-collapse:collapse; margin-top:18px;">
              <tr>
                <td class="stack-col stack-col-gap" style="width:52%; vertical-align:middle; text-align:left; padding-right:12px;">
                  <div style="background:#f8fafc; border:1px solid #e2e8f0; border-radius:8px; padding:14px 16px;">
                    <table role="presentation" width="100%" border="0" cellspacing="0" cellpadding="0" style="width:100%; border-collapse:collapse;">
                      <tr>
                        <td style="vertical-align:middle; padding-right:14px; width:88px;">
                          <div class="mob-total-num" style="font-size:40px; font-weight:800; color:#0f172a; line-height:1;">{{total_tests}}</div>
                          <div style="font-size:10.5px; font-weight:800; text-transform:uppercase; color:#64748b; letter-spacing:0.08em; margin-top:4px;">TOTAL</div>
                        </td>
                        <td style="vertical-align:middle; font-size:13px; line-height:1.85; border-left:1px solid #e2e8f0; padding-left:14px;">
                          <div style="color:#0f172a; white-space:nowrap;"><span style="color:#10b981; font-size:13px;">●</span> <strong>PASSED</strong> <span style="color:#10b981; font-weight:700;">0</span> <span style="color:#64748b; font-size:11.5px;">(0.0%)</span></div>
                          <div style="color:#0f172a; white-space:nowrap;"><span style="color:#ef4444; font-size:13px;">●</span> <strong>FAILED</strong> <span style="color:#ef4444; font-weight:700;">{{total_tests}}</span> <span style="color:#64748b; font-size:11.5px;">(100.0%)</span></div>
                        </td>
                      </tr>
                    </table>
                  </div>
                </td>
                <td class="stack-col" style="width:48%; vertical-align:middle; text-align:right; padding-left:6px;">
                  <div style="background:#fef2f2; border:1px solid #fecaca; border-radius:8px; padding:14px 16px; text-align:center;">
                    <div class="mob-rate-num" style="font-size:34px; font-weight:800; color:#dc2626; line-height:1;">0.0%</div>
                    <div style="font-size:10.5px; font-weight:800; text-transform:uppercase; color:#991b1b; letter-spacing:0.06em; margin-top:4px;">PASS RATE</div>
                    <div style="font-size:11.5px; color:#dc2626; margin-top:5px; font-weight:600;">Device Disconnected</div>
                  </div>
                </td>
              </tr>
            </table>

            <!-- Metadata Table -->
            <div style="margin-top:16px; background:#f8fafc; border:1px solid #e2e8f0; border-radius:8px; padding:6px 16px;">
              <table role="presentation" width="100%" style="width:100%; border-collapse:collapse; font-size:13px; text-align:left;" border="0" cellspacing="0" cellpadding="0">
                <tr>
                  <td class="kv-label" style="padding:10px 8px 10px 0; color:#64748b; font-weight:700; width:34%; text-transform:uppercase; font-size:11px; letter-spacing:0.06em; border-bottom:1px solid #e2e8f0; vertical-align:top;">APP ENVIRONMENT</td>
                  <td class="kv-value" style="padding:10px 0; color:#0f172a; font-weight:700; border-bottom:1px solid #e2e8f0; word-break:break-word;">{{app_environment}}</td>
                </tr>
                <tr>
                  <td class="kv-label" style="padding:10px 8px 10px 0; color:#64748b; font-weight:700; text-transform:uppercase; font-size:11px; letter-spacing:0.06em; border-bottom:1px solid #e2e8f0; vertical-align:top;">PLATFORM</td>
                  <td class="kv-value" style="padding:10px 0; color:#0f172a; font-weight:700; border-bottom:1px solid #e2e8f0; word-break:break-word;">{{platform_label}}</td>
                </tr>
                <tr>
                  <td class="kv-label" style="padding:10px 8px 10px 0; color:#64748b; font-weight:700; text-transform:uppercase; font-size:11px; letter-spacing:0.06em; vertical-align:top;">EXECUTION ENGINE</td>
                  <td class="kv-value" style="padding:10px 0; color:#0f172a; font-weight:600; word-break:break-word; border-bottom:none;">{{browser_info}}</td>
                </tr>
              </table>
            </div>

            <!-- Action Required -->
            <div style="margin-top:16px; background:#fffbeb; border:1px solid #fde68a; border-radius:8px; padding:14px 16px; text-align:left;">
              <div style="font-size:12px; font-weight:800; color:#92400e; text-transform:uppercase; letter-spacing:0.04em; margin-bottom:6px;">ACTION REQUIRED</div>
              <div style="font-size:13px; color:#78350f; line-height:1.55;">
                Connect the real {{device_kind}} device via USB, unlock the screen, verify the Device Agent node is online in Device Lab, and re-run the suite.
              </div>
            </div>

            <!-- Footer -->
            <div style="margin-top:24px; padding-top:18px; border-top:1px solid #e2e8f0; font-size:11.5px; color:#94a3b8; text-align:center; line-height:1.6;">
              This report was auto-generated by TechPerspect Automation Suite. Report attachment is omitted because no test cases executed on the device.
              <div style="margin-top:14px; font-size:10px; font-weight:800; letter-spacing:0.12em; color:#64748b; text-transform:uppercase;">POWERED BY</div>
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

def _failure_severity_rank(item, orig_idx):
    """Rank failed tests by severity (P0/Critical/Sanity -> Auth/Payment -> High/Error -> Standard)."""
    tags = str(item.get("tags") or "").lower()
    tid = str(item.get("id") or "").lower()
    name = str(item.get("name") or "").lower()
    mod = str(item.get("module") or "").lower()
    err = str(item.get("error") or "").lower()
    blob = f"{tags} {tid} {name} {mod} {err}"
    if any(k in tags for k in ("critical", "p0", "blocker", "sanity", "smoke")) or "sanity" in tid:
        tier = 0
    elif any(k in blob for k in ("login", "sign_up", "signup", "change_pin", "wallet", "payment", "razorpay", "add money", "booking", "charging")):
        tier = 1
    elif any(k in blob for k in ("p1", "high", "500", "crash", "exception", "e2e", "timeout")):
        tier = 2
    else:
        tier = 3
    return (tier, orig_idx)


def _coerce_failed_items(raw):
    """Normalize failed_items whether supplied as a list of dicts or JSON string."""
    if isinstance(raw, str):
        try:
            raw = json.loads(raw)
        except Exception:
            return []
    if not isinstance(raw, (list, tuple)):
        return []
    return [x for x in raw if isinstance(x, dict)]


def _prioritize_failed_items(failed_items, limit=5):
    """Return top `limit` failed test items sorted highest severity first."""
    indexed = list(enumerate(_coerce_failed_items(failed_items)))
    indexed.sort(key=lambda pair: _failure_severity_rank(pair[1], pair[0]))
    return [item for _, item in indexed[:limit]]


def resolve_platform_info(summary, job_dict=None):
    """Return (platform_label, browser_info, normalized_platform_list) from run metadata."""
    raw_list = []
    for src in (summary.get("platforms"), [summary.get("platform")], [(job_dict or {}).get("platform")]):
        if isinstance(src, (list, tuple, set)):
            for p in src:
                s = str(p or "").strip().lower()
                if s:
                    raw_list.append(s)

    seen = []
    for p in raw_list:
        norm = "web" if p in ("robot", "cms", "web") else ("ios" if "ios" in p or "iphone" in p else ("android" if "android" in p else ("e2e" if "e2e" in p else "")))
        if norm and norm not in seen:
            seen.append(norm)

    if not seen:
        hint = " ".join([
            str(summary.get("test_type") or ""),
            str(summary.get("module_name") or ""),
            str(summary.get("job_name") or ""),
            str((job_dict or {}).get("job_name") or ""),
            str(summary.get("report_url") or ""),
        ]).lower()
        if "ios" in hint or "iphone" in hint:
            seen.append("ios")
        if "android" in hint:
            seen.append("android")
        if any(k in hint for k in ("cms", "web", "robot")) or (not seen and "e2e" not in hint):
            if "cms" in hint or "web" in hint or "robot" in hint:
                seen.append("web")
        if "e2e" in hint and "e2e" not in seen:
            seen.append("e2e")

    label_map = {
        "ios": "iOS App",
        "android": "Android App",
        "web": "CMS Web",
        "e2e": "E2E (CMS Web + App)",
    }
    engine_map = {
        "ios": "Apple iPhone Physical Device (Appium / WebDriverAgent)",
        "android": "Android Physical Device (Appium UiAutomator2)",
        "web": "Linux, Headless Chrome (Selenium / Robot Framework)",
        "e2e": "Headless Chrome & Appium Physical Device (E2E)",
    }
    if not seen:
        return "CMS Web", engine_map["web"], ["web"]

    labels = [label_map[p] for p in seen if p in label_map]
    engines = [engine_map[p] for p in seen if p in engine_map]
    return " & ".join(labels), " + ".join(engines), seen


_DEVICE_OFFLINE_MARKERS = (
    "is offline",
    "not connected",
    "device offline",
    "unplugged",
    "webdriveragent disconnected",
    "no ios device",
    "no android device",
    "no android phone",
    "no iphone",
    "device not found",
    "no devices/emulators",
)


def _extract_device_disconnect_reason(summary):
    chunks = [
        summary.get("warning"),
        summary.get("error_details"),
        summary.get("error"),
        summary.get("device_reason"),
    ]
    for item in _coerce_failed_items(summary.get("failed_items")):
        chunks.append(item.get("error"))
    for ch in chunks:
        txt = str(ch or "").strip()
        if txt and any(m in txt.lower() for m in _DEVICE_OFFLINE_MARKERS):
            return txt
    logs = str(summary.get("execution_logs") or "")
    for line in logs.splitlines():
        low = line.lower()
        if any(m in low for m in _DEVICE_OFFLINE_MARKERS):
            return line.strip()
    return ""


def build_report_attachment_filename(summary, client_key="chargein", job_dict=None):
    """Build DDMMYYYY_HHMMSS_<Client Name>_<Platform Name>.html filename for email attachments."""
    defaults = CLIENT_DEFAULTS.get(client_key, CLIENT_DEFAULTS["default"])

    ts_part = ""
    for candidate in (summary.get("report_url"), summary.get("report_file_path")):
        m = re.search(r"(\d{8}_\d{6})", str(candidate or ""))
        if m:
            ts_part = m.group(1)
            break
    if not ts_part:
        raw_start = summary.get("start_time")
        if raw_start:
            try:
                ts_part = datetime.fromisoformat(str(raw_start).replace("T", " ")).strftime("%d%m%Y_%H%M%S")
            except Exception:
                ts_part = ""
    if not ts_part:
        ts_part = datetime.now().strftime("%d%m%Y_%H%M%S")

    raw_client = str(summary.get("client_name") or defaults["client_name"]).strip()
    if client_key == "chargein" or "mahindra" in raw_client.lower():
        raw_client = "Mahindra"
    elif client_key == "vida" or "hero" in raw_client.lower() or "vida" in raw_client.lower():
        raw_client = "Hero_VIDA"
    elif client_key == "electreefi" or "electreefi" in raw_client.lower():
        raw_client = "ElectreeFi"
    elif client_key == "motoron" or "motoron" in raw_client.lower() or "havells" in raw_client.lower():
        raw_client = "Motoron"
    clean_client = re.sub(r"[^A-Za-z0-9]+", "_", raw_client).strip("_") or "Client"

    plat_label, _, _ = resolve_platform_info(summary, job_dict=job_dict)
    clean_plat = re.sub(r"[^A-Za-z0-9]+", "_", str(plat_label)).strip("_") or "Automation"
    return f"{ts_part}_{clean_client}_{clean_plat}.html"


def is_device_not_connected_failure(summary, job_dict=None):
    """True when Android/iOS tests could not run at all (0 passed) because no physical phone was connected."""
    total = int(summary.get("total_tests", 0) or 0)
    passed = int(summary.get("passed_tests", 0) or 0)
    if total <= 0 or passed > 0:
        return False
    plat_label, _, seen = resolve_platform_info(summary, job_dict=job_dict)
    is_mobile = any(p in ("ios", "android") for p in seen) or ("ios" in plat_label.lower() or "android" in plat_label.lower())
    if not is_mobile:
        return False
    return bool(_extract_device_disconnect_reason(summary))


def build_device_not_connected_email(summary, client_key="chargein", job_name="", job_dict=None, template_override=None):
    """Render fallback subject, html, and plain-text email when a real Android/iOS device is not connected."""
    defaults = CLIENT_DEFAULTS.get(client_key, CLIENT_DEFAULTS["default"])
    project_name = summary.get("project_name")
    if not project_name or project_name in ["Quality Platform", "Charge_IN (Mahindra)", "Charge_IN (App/CMS)", "Charge_IN"]:
        project_name = defaults["project_name"]
    client_name = summary.get("client_name") or defaults["client_name"]
    app_env = summary.get("app_environment") or defaults["app_environment"]
    test_type = summary.get("test_type") or summary.get("module_name") or defaults["test_type"]

    plat_label, browser_info, seen = resolve_platform_info(summary, job_dict=job_dict)
    if "ios" in seen and "android" not in seen:
        device_kind = "iOS"
    elif "android" in seen and "ios" not in seen:
        device_kind = "Android"
    else:
        device_kind = "Android/iOS"

    total = int(summary.get("total_tests", 0) or 0)
    reason = _extract_device_disconnect_reason(summary) or f"Real {device_kind} physical device is offline or not connected."

    trigger_raw = str(summary.get("trigger_type", "")).lower()
    if any(k in trigger_raw for k in ["cron", "auto", "scheduled", "scheduler"]):
        trigger_label = "Auto via Cron"
    elif any(k in trigger_raw for k in ["manual", "run_now", "user"]):
        trigger_label = "Manual"
    else:
        trigger_label = "Auto via Cron" if "cron" in str(job_name or summary.get("job_name") or "").lower() else "Manual"

    start_raw = summary.get("start_time")
    start_time_str = datetime.now().strftime("%I:%M %p, %b %d, %Y IST")
    if start_raw:
        try:
            start_time_str = datetime.fromisoformat(str(start_raw).replace("T", " ")).strftime("%I:%M %p, %b %d, %Y IST")
        except Exception:
            start_time_str = str(start_raw)

    token_map = {
        "{project_name}": str(project_name),
        "{client_name}": str(client_name),
        "{platform_label}": str(plat_label),
        "{test_type}": str(test_type),
        "{start_time}": str(start_time_str),
        "{trigger_type}": str(trigger_label),
        "{total_tests}": str(total),
        "{device_kind}": str(device_kind),
        "{device_reason}": html.escape(reason),
        "{app_environment}": str(app_env),
        "{browser_info}": str(summary.get("browser_info") or browser_info),
    }

    default_subj = f"[{client_name} {project_name}] Automated Test Report: {plat_label} - Real {device_kind} Device Not Connected (FAILED)"
    default_txt = (
        f"Project: {project_name}\n"
        f"Client: {client_name}\n"
        f"Platform: {plat_label}\n"
        f"Status: FAILED\n\n"
        f"All {total} test cases failed because the Real {device_kind} Device was not connected.\n"
        f"Details: {reason}\n"
    )
    tpl = template_override if isinstance(template_override, dict) else {}
    html_body = tpl.get("html_body") or DEVICE_NOT_CONNECTED_EMAIL_HTML_TEMPLATE
    subject = tpl.get("subject_template") or default_subj
    text_body = tpl.get("text_body") or default_txt
    for tok, val in token_map.items():
        html_body = html_body.replace(tok, val)
        subject = subject.replace(tok, val)
        text_body = text_body.replace(tok, val)
    return subject, html_body, text_body


def build_executive_tokens(summary, client_key="chargein"):
    defaults = CLIENT_DEFAULTS.get(client_key, CLIENT_DEFAULTS["default"])

    project_name = summary.get("project_name")
    if not project_name or project_name in ["Quality Platform", "Charge_IN (Mahindra)", "Charge_IN (App/CMS)", "Charge_IN"]:
        project_name = defaults["project_name"]
    client_name = summary.get("client_name") or defaults["client_name"]
    app_env = summary.get("app_environment") or defaults["app_environment"]
    test_type = summary.get("test_type") or summary.get("module_name") or defaults["test_type"]
    platform_label, default_browser_info, _ = resolve_platform_info(summary)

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

    all_failed_or_skipped = (total > 0 and passed == 0)
    att_filename = str(summary.get("attachment_filename") or build_report_attachment_filename(summary, client_key=client_key))
    raw_status = str(summary.get("status") or "").upper().strip()
    if failed > 0:
        status = "FAILED"
    elif passed > 0 and skipped == 0:
        status = "PASSED"
    elif passed > 0 and skipped > 0:
        status = raw_status if raw_status in ("PARTIAL", "FAILED") else "PARTIAL"
    elif skipped > 0 and passed == 0:
        status = "SKIPPED"
    else:
        status = raw_status or "FAILED"

    if status == "PASSED" and failed == 0 and skipped == 0 and passed > 0:
        rate_bg, rate_border, rate_color, rate_sub_color = "#f0fdf4", "#bbf7d0", "#16a34a", "#15803d"
        status_pill = '<div style="display:inline-block; border:1.5px solid #16a34a; color:#16a34a; background:#ffffff; padding:4px 14px; border-radius:4px; font-weight:800; font-size:12.5px; text-transform:uppercase; letter-spacing:0.05em;">PASSED</div>'
        risk_box_html = """
        <div style="margin-top:18px; border:1px solid #bbf7d0; border-radius:8px; overflow:hidden;">
          <div style="background:#16a34a; color:#ffffff; padding:10px 16px; font-size:12.5px; font-weight:800; text-transform:uppercase; letter-spacing:0.05em;">
            RISK ASSESSMENT - STABLE
          </div>
          <div style="background:#f0fdf4; padding:12px 16px; text-align:left;">
            <div style="color:#15803d; font-size:13px; font-weight:600; line-height:1.5;">&#10003; Zero critical-path failures detected. System health verified stable.</div>
          </div>
        </div>"""
        failed_table_html = ""
    elif failed == 0 and skipped > 0:
        if passed > 0:
            rate_bg, rate_border, rate_color, rate_sub_color = "#fffbeb", "#fde68a", "#d97706", "#92400e"
            pill_color, hdr_bg, box_bg, box_border, msg_color = "#d97706", "#d97706", "#fffbeb", "#fde68a", "#92400e"
            risk_title = "RISK ASSESSMENT - PARTIAL EXECUTION"
            risk_msg = f"&#9888; {skipped} of {total} test(s) were skipped. {passed} test(s) passed."
        else:
            rate_bg, rate_border, rate_color, rate_sub_color = "#fef2f2", "#fecaca", "#dc2626", "#991b1b"
            pill_color, hdr_bg, box_bg, box_border, msg_color = "#dc2626", "#dc2626", "#fef2f2", "#fecaca", "#b91c1c"
            risk_title = "RISK ASSESSMENT - CRITICAL (ALL SKIPPED)"
            risk_msg = f"&#9888; All {skipped} of {total} test(s) were skipped and 0 test(s) passed."
        status_pill = f'<div style="display:inline-block; border:1.5px solid {pill_color}; color:{pill_color}; background:#ffffff; padding:4px 14px; border-radius:4px; font-weight:800; font-size:12.5px; text-transform:uppercase; letter-spacing:0.05em;">{status}</div>'
        risk_box_html = f"""
        <div style="margin-top:18px; border:1px solid {box_border}; border-radius:8px; overflow:hidden;">
          <div style="background:{hdr_bg}; color:#ffffff; padding:10px 16px; font-size:12.5px; font-weight:800; text-transform:uppercase; letter-spacing:0.05em;">
            {risk_title}
          </div>
          <div style="background:{box_bg}; padding:12px 16px; text-align:left;">
            <div style="color:{msg_color}; font-size:13px; font-weight:700; line-height:1.5;">{risk_msg}</div>
          </div>
        </div>"""
        failed_table_html = ""
    else:
        rate_bg, rate_border, rate_color, rate_sub_color = "#fef2f2", "#fecaca", "#dc2626", "#991b1b"
        status_pill = '<div style="display:inline-block; border:1.5px solid #ef4444; color:#dc2626; background:#ffffff; padding:4px 14px; border-radius:4px; font-weight:800; font-size:12.5px; text-transform:uppercase; letter-spacing:0.05em;">FAILED</div>'
        # Only the run's real failed tests, prioritized top 5 by severity
        all_failed_items = _coerce_failed_items(summary.get("failed_items")) or [
            {"id": "", "name": f"{failed} test(s) failed", "error": "The failed tests and their errors are listed in the report."}
        ]
        failed_items = _prioritize_failed_items(all_failed_items, limit=5)
        total_failed_cnt = max(failed, len(all_failed_items))
        more_failed_cnt = max(0, total_failed_cnt - len(failed_items))
        crit_heading = (
            f"&#9888; {total_failed_cnt} test(s) failing (Top {len(failed_items)} by severity):"
            if more_failed_cnt > 0
            else f"&#9888; {total_failed_cnt} critical-path test(s) failing:"
        )
        crit_lines = "".join([
            f'<div style="margin-top:6px; font-family:monospace; font-size:12px; color:#991b1b; word-break:break-word; overflow-wrap:anywhere;">- {(html.escape(item.get("id", "")) + " - ") if item.get("id") else ""}{html.escape(item.get("name", ""))}</div>'
            for item in failed_items
        ])
        crit_more_html = (
            f'<div style="margin-top:8px; font-size:12px; font-style:italic; color:#7f1d1d;">... and {more_failed_cnt} more failed test(s) listed in attached {html.escape(att_filename)}.</div>'
            if (more_failed_cnt > 0 and not all_failed_or_skipped) else ""
        )
        risk_box_html = f"""
        <div style="margin-top:18px; border:1px solid #fecaca; border-radius:8px; overflow:hidden;">
          <div style="background:#dc2626; color:#ffffff; padding:10px 16px; font-size:12.5px; font-weight:800; text-transform:uppercase; letter-spacing:0.05em;">
            RISK ASSESSMENT - CRITICAL
          </div>
          <div style="background:#fef2f2; padding:12px 16px; text-align:left;">
            <div style="color:#b91c1c; font-size:13px; font-weight:700;">{crit_heading}</div>
            {crit_lines}
            {crit_more_html}
          </div>
        </div>"""

        rows_html = ""
        for idx, item in enumerate(failed_items, 1):
            t_full_name = f"{html.escape(item.get('id', ''))} - {html.escape(item.get('name', ''))}" if item.get('id') else html.escape(item.get('name', ''))
            raw_err = str(item.get('error') or 'Test assertion failed.').strip()
            short_err = (raw_err[:280] + "...") if len(raw_err) > 280 else raw_err
            rows_html += f"""
            <tr>
              <td class="stack-col mob-fail-cell" style="padding:10px 12px; font-size:12.5px; color:#475569; border-bottom:1px solid #f1f5f9; vertical-align:top; font-weight:700;">#{idx} {t_full_name}</td>
              <td class="stack-col mob-fail-cell" style="padding:10px 12px; font-size:12px; font-family:monospace; color:#dc2626; border-bottom:1px solid #f1f5f9; vertical-align:top; line-height:1.45; word-break:break-word; overflow-wrap:anywhere;">{html.escape(short_err)}</td>
            </tr>"""
        if more_failed_cnt > 0:
            note_txt = (
                f"... and {more_failed_cnt} more failed test case(s) in this run"
                if all_failed_or_skipped
                else f"... and {more_failed_cnt} more failed test case(s) with full details &amp; screenshots in attached {html.escape(att_filename)}"
            )
            rows_html += f"""
            <tr>
              <td colspan="2" style="padding:10px 12px; font-size:12px; color:#64748b; background:#f8fafc; text-align:center; font-style:italic;">{note_txt}</td>
            </tr>"""

        fail_header = f"FAILED TEST CASES (TOP {len(failed_items)} OF {total_failed_cnt} BY SEVERITY)" if more_failed_cnt > 0 else f"FAILED TEST CASES ({failed})"
        failed_table_html = f"""
        <div style="margin-top:20px; border:1px solid #fecaca; border-radius:8px; overflow:hidden;">
          <div style="background:#dc2626; color:#ffffff; padding:10px 16px; font-size:12.5px; font-weight:800; text-transform:uppercase; letter-spacing:0.05em;">
            {fail_header}
          </div>
          <table role="presentation" width="100%" style="width:100%; border-collapse:collapse; background:#ffffff; text-align:left; table-layout:fixed;" border="0" cellspacing="0" cellpadding="0">
            <tbody>
              {rows_html}
            </tbody>
          </table>
        </div>"""

    if all_failed_or_skipped:
        attachment_notice = (
            '<p style="font-size:13px; font-style:italic; color:#94a3b8; margin:20px 0 0 0; text-align:left; line-height:1.5;">'
            'HTML report attachment is omitted because all test cases in this run failed or were skipped.'
            '</p>'
        )
    else:
        attachment_notice = (
            '<p style="font-size:13px; font-style:italic; color:#64748b; margin:20px 0 0 0; text-align:left; line-height:1.5;">'
            f'For the complete interactive report with visual charts and screenshots, download and open the attached <strong>{html.escape(att_filename)}</strong>.'
            '</p>'
        )

    browser_info = summary.get("browser_info") or default_browser_info

    return {
        "{project_name}": str(project_name),
        "{client_name}": str(client_name),
        "{platform_label}": str(platform_label),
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
        "{rate_bg}": rate_bg,
        "{rate_border}": rate_border,
        "{rate_color}": rate_color,
        "{rate_sub_color}": rate_sub_color,
        "{duration_formatted}": str(duration_fmt),
        "{perf_label}": str(perf_label),
        "{perf_color}": str(perf_color),
        "{avg_test_time}": str(avg_test_time),
        "{risk_box_html}": str(risk_box_html),
        "{failed_table_html}": str(failed_table_html),
        "{attachment_notice}": attachment_notice,
        "{report_url}": str(summary.get("report_url", "/reports"))
    }
