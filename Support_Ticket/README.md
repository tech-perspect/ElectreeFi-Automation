# Mahindra ChargeIN (Electreefi) - Support Ticketing System
### Complete Feature Specification, Architecture, QA Validation Matrix & Automation Playbook

> **Target Directory:** `D:\Support_Ticket`  
> **Target Platforms:** CMS Web Portal, Android Mobile App, iOS Mobile App  
> **Status:** Ready for Teammate Verification & Test Automation Sign-off  
> **Last Updated:** November 2026  

---

## 📌 Document Overview & Master Index

This documentation suite serves as the single source of truth for the **Support Ticketing System** integrated into the **Mahindra ChargeIN** EV Charging Platform. It is designed to allow team members (Product Managers, Developers, and QA Engineers) to verify feature correctness and immediately proceed with 100% test automation across Web, Android, and iOS.

| Document | Purpose & Scope | Key Topics Covered |
| :--- | :--- | :--- |
| [**01 - System Overview & Architecture**](01_System_Overview_and_Architecture.md) | High-level system design | Multi-channel ticket triggers (App, CMS, IoT auto-events), actors & roles, unified ticket data model. |
| [**02 - Ticket Status Lifecycle & SLA Tracking**](02_Ticket_Status_Lifecycle_and_SLA.md) | Lifecycle & state machine | The 8 statuses (Open, Re-Open, In Progress, Ticket Paused, Beyond Target, Resolved, Closed, All), SLA calculation formulas, pause/resume engine, event timeline. |
| [**03 - Categories & Form Field Hierarchy**](03_Ticket_Categories_and_Form_Hierarchy.md) | Form taxonomies & inputs | Category mappings (Complaint, Inquiry, Request), Sub-categories (Payments, Charger, App Usage, Others), mandatory fields, consent checkboxes. |
| [**04 - CMS Web Portal Specification**](04_CMS_Web_Portal_Specification.md) | Back-office management | Left menu DOM elements (`#SuperParent_343`, `#Parent_384`), metric cards, table grids, and in-depth specs for all 5 tabs (`Ticket Details`, `Attachments`, `Tracker`, `Assignment History`, `Call Log`). |
| [**05 - Mobile App Specification (Android & iOS)**](05_Mobile_App_Specification_Android_iOS.md) | Driver mobile experience | Screen-by-screen UX flow, form validations, photo/camera attachments, permissions, My Tickets history, and 48-hour re-open rules. |
| [**06 - QA Validation Matrix & Test Scenarios**](06_Test_Cases_and_QA_Validation_Matrix.md) | Manual & sign-off test suites | Exhaustive test scenarios (P0 to P2) covering Mobile creation, CMS management, IoT auto-triggers, SLAs, and telephony call logs. |
| [**07 - Test Automation Playbook**](07_Test_Automation_Playbook_Web_and_Mobile.md) | Automation engineer guide | Complete locator dictionary (Web CSS/XPath, Android IDs, iOS Accessibility IDs), ready-to-run Playwright and Appium automation scripts, REST API contracts. |

---

## 🚀 Key Feature Highlights

### 1. Multi-Channel Ticket Creation
1. **Android & iOS Mobile Apps:** Drivers in the field raise tickets regarding payment failures, charger lock issues, or app errors.
2. **CMS Web Portal (Customer Care):** Support agents create tickets on behalf of inbound caller queries or customer support emails.
3. **Automated IoT Watchdog:** Automatically spawns proactive tickets when charger sessions terminate prematurely (< 1 minute) or connector locks fail.

### 2. Form Journey (`Complaint -> Payments -> Others`)
* **Category:** `Complaint`
* **Sub-Category:** `Payments`
* **Sub-Issue:** `Others`
* **Station Search:** Mandatory charging station autocomplete (e.g., `M&M testing`).
* **Remarks:** Detailed customer description.
* **Document Upload:** Supporting receipt / screenshot attachment.
* **Mandatory Consents:**
  1. `[x] Authorised to call` (Permission for agent to place outbound phone calls).
  2. `[x] I hereby declare that the above furnished details are true to the best of my knowledge.`

### 3. Real-Time SLA Engine & 5 Detail Tabs in CMS
* **URL:** `/Support/AssistanceNew/EditSupportTicket?Tab=1&TicketNo={id}`
* **Active Tabs:**
  1. **Ticket Details:** Customer demographics, address edit, and direct green **`[Click To Call]`** telephony button.
  2. **Attachments:** File browser, upload trigger, and S3 download table.
  3. **Tracker:** Real-time countdown timer (`02:47:54 Open`), `[Pause Ticket]` button, and chronological `Event Timeline`.
  4. **Assignment History:** Departmental transfers and agent assignments.
  5. **Call Log:** Telephony call metadata (call start, end, duration, status remarks).

---

## 📷 Embedded System Screenshots

All screenshots from the live production staging environment are saved in the `screenshots/` directory:

1. [Support Tickets Dashboard & Filter Cards](screenshots/01_cms_support_tickets_list.jpg)
2. [Ticket Details View & Click To Call](screenshots/02_cms_ticket_details.jpg)
3. [Attachments Management Tab](screenshots/03_cms_ticket_attachments.png)
4. [Tracker Tab, SLA Countdown & Event Timeline](screenshots/04_cms_ticket_tracker_sla.jpg)
5. [Assignment History Tab](screenshots/05_cms_ticket_assignment_history.png)
6. [Call Log Telephony Records](screenshots/06_cms_ticket_call_log.png)

---

## 🛠️ Verification Checklist for the Team

Before automating, please verify the following with your team leads:
- [ ] Are the 8 statuses and state transition rules matching operational workflows?
- [ ] Are SLA durations (Critical: 4h, High: 24h, Medium: 48h, Low: 72h) calibrated to business SLAs?
- [ ] Are both consent checkboxes mandatory across both Android and iOS apps?
- [ ] Is the Click-to-Call telephony integration configured with Exotel / Twilio webhooks in the staging environment?
