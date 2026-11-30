# ElectreeFi Bug Report Template

This file defines how a raw automation failure (`raw.json`) is turned into a bug report.
Edit it to change how every future bug is written.

## Inputs
- `raw.json`: test info, executed steps (with resolved arguments), failure message, failing keyword, page URL/title, environment
- the failure screenshot (`evidence.failure_screenshot`): **look at it** before writing the Actual Result
- `console.log` (if present): browser console errors at failure time
- `config.json` (next to this file): defaults, instance mapping, priority mapping

## Writing rules
1. **Never invent anything.** Every step, value and result must come from raw.json, the screenshot or the console log. If something is unknown, write "Not captured".
2. Write for a developer who has **never seen the automation code**. Use business language ("Click **Sign In**"), not keyword names ("Click Sign In Button") or locators (`id:btnLogin`).
3. Drop automation noise from the steps: `Set Selenium Speed`, `Log`, `Log To Console`, `Capture Page Screenshot`, `Sleep`, `Set Variable`, `Get Current Date`, and teardown steps.
4. Turn a test `[Setup]` or login step into a **Precondition** unless the test is about login itself.
5. Include the actual test data that was used (station name, codes, dates...). Passwords are already masked as `********`; keep them masked.
6. **Expected Result** comes from the test `[Documentation]` and the failing assertion. **Actual Result** comes from the failure message plus what the screenshot shows.
7. Classify the failure honestly, so automation problems are not filed as product bugs:
   - `product_defect`: the app behaved wrong (wrong message, data not saved, error page, wrong calculation)
   - `automation_issue`: locator not found or changed, timing/flaky wait, test data already exists, script bug
   - `environment_issue`: site down, 5xx/timeouts across many tests, login/credentials expired, network
   For anything other than `product_defect`, explain why in `classification_reason` and warn the user. Still write the report.
8. If `duplicate_of` is set in raw.json, say so in the summary to the user.

## Field rules
These match the SharePoint "Portal-Issues-V2" New item form (`*` = required in SharePoint).

| bug.json field | SharePoint field | Rule |
|---|---|---|
| title | Title * | `[<Module>] <what is wrong, as observed by a user>`, max 110 characters. Describe the defect, not the test (e.g. `[Charging Station] Duplicate station name is accepted without validation error`, not `TC05 failed`). |
| client_platform | Client - Platform Name * | `environment_by_host[environment.app_host].client_platform` (same host fallback as `instance`); if not mapped, `defaults.client_platform` |
| issue_area | (not a field) | One key of `assignee_by_area`, chosen from the evidence (see "Choosing the issue area"). Put the reason in `issue_area_reason`. |
| assigned_to | Assigned To * | `assignee_by_area[issue_area]`. If no area fits, use `defaults.assigned_to` and say so in `issue_area_reason`. |
| priority | Priority | From the test's `severity_*` tag via `priority_by_tag`; otherwise `default_priority`. Write the logical value (a key of `priority_choices`, e.g. `High`); Log-Bug.ps1 maps it to the SharePoint choice. Never pick `Immediate` yourself. |
| version_to_fix | Version on which this has to be done * | `defaults.version_to_fix`; `null` means use the SharePoint default |
| instance | Instance on which issues found * | `environment_by_host[environment.app_host].instance` (fall back to the host of `environment.base_url`). If the host is not mapped, write `UNKNOWN` and tell the user. |
| tested_on | Tested On * | `environment_by_host[...].tested_on`, same fallback |
| description | Description | The full report body, see "Description field" below |
| category | Category | `defaults.category` |
| issue_status | Issue Status | `defaults.issue_status` |
| issue_with | Issue with which platform | `defaults.issue_with` |
| comments | Comments | `Logged from automation: <suite file> :: <test name> | Local ID <BUG-XXX> | Failing step: <failing keyword> | <failure.message>` |
| module | (not a field) | `test.module` in readable form (e.g. `Charging Station`), used in the title |

SharePoint fields we don't send (they keep their defaults): Due Date, Related Issues, Version on which Issue fixed, Production Branch, Reviewed, Verification Status, Verified After Deployment, Issue fix type.

## Choosing the issue area
Pick the area most likely to own the fix, based on the evidence:
- **Front-end**: element missing or wrong on the page, broken JS (console `TypeError`, `is not a function`), client-side validation message wrong or missing, navigation or menu broken
- **UI/UX**: layout, alignment, wrong labels or icons, confusing flow, styling (CSS not loading)
- **API**: a request fails (4xx/5xx in console or on the page), data not returned, wrong response, the save action fails with a server error
- **Backend**: wrong business logic (calculation, status, server-side validation, duplicate allowed), data saved incorrectly
- **DB**: data missing or corrupted, wrong records shown, report or grid totals wrong because of data
- **Android App / iOS App**: only for mobile failures (not produced by the web suite)

If you're unsure between two areas, choose the one closest to where the failure is visible and say you weren't sure in `issue_area_reason`. For an `automation_issue`, still choose the area, but warn the user the bug may not need logging.

## Description field
SharePoint has no separate fields for steps or results, so `description` holds the whole report as plain text in this order:

```
Description: <1–3 sentences>

Precondition:
- ...

Steps to Reproduce:
1. ...

Test Data:
- field: value

Actual Result:
...

Expected Result:
...

Environment: <URL> | <browser> | Detected <date>
Attachments: <file names>
```

## Output 1: `bug.md` (human-readable, for review)

```markdown
# BUG-XXX: <title>

| Field | Value |
|---|---|
| Module | ... |
| Priority | ... |
| Issue Area / Assigned To | Front-end / chandan.kumar@... (reason) |
| Instance / Tested On | STAGING / EVSP-STAGING |
| Version to fix | ... (or "SharePoint default") |
| Platform | WEB |
| Classification | product_defect / automation_issue / environment_issue |
| Automation Ref | <suite file name> :: <test name> |
| Detected | <created_at> (browser: <browser>, headless: <headless>) |

## Description
<1–3 sentences: what is broken and its impact on the user.>

## Precondition
- ...

## Steps to Reproduce
1. Open <URL>
2. ...

## Test Data
- <field>: <value>

## Actual Result
<What happened: failure message in plain words + what the screenshot shows.>

## Expected Result
<What should have happened.>

## Evidence
- Screenshot: <file>
- Browser console: <file or "No console errors captured">
- Robot log: run_log.html
- Technical failure: `<failure.message>`
```

## Output 2: `bug.json` (exact values for SharePoint)

```json
{
  "bug_id": "BUG-XXX",
  "title": "",
  "client_platform": "ElectreeFi",
  "issue_area": "Front-end",
  "issue_area_reason": "",
  "assigned_to": "chandan.kumar@techperspect.com",
  "priority": "High",
  "version_to_fix": "1.2.1.6",
  "instance": "STAGING",
  "tested_on": "EVSP-STAGING",
  "category": "Issue",
  "issue_status": "(1) Active",
  "issue_with": "WEB",
  "comments": "",
  "module": "",
  "classification": "product_defect",
  "classification_reason": "",
  "description": "<full report text, see Description field>",
  "summary": "",
  "precondition": [""],
  "steps": [""],
  "test_data": {"": ""},
  "actual_result": "",
  "expected_result": "",
  "environment": {"url": "", "browser": "", "detected_at": ""},
  "automation_ref": {"suite_file": "", "test_name": "", "failing_keyword": "", "failure_message": ""},
  "attachments": ["<failure screenshot>", "console.log", "run_log.html"],
  "duplicate_of": null
}
```
Log-Bug.ps1 builds the formatted (HTML) SharePoint Description from the structured fields (`summary`, `precondition`, `steps`, `test_data`, `actual_result`, `expected_result`, `environment`), so keep them complete. `description` is the plain-text copy.
`attachments` lists only files that exist in the bug folder. Put the failure screenshot first and include at most 3 other screenshots.
