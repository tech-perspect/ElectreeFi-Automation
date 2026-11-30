# 04 - CMS Web Portal Specification (Mahindra ChargeIN)

## 1. Portal Navigation & Menu DOM Structure

To view, triage, and manage support tickets, customer care representatives and CPO operations managers access the ChargeIN CMS portal.

### Navigation Steps
1. **Login:** User authenticates into `https://web-chargein.m-devsecops.com/`.
2. **Expand Menu:** Click on the **Support** menu item on the left sidebar.
3. **Select Submenu:** Click on **Support Requests**.
4. **Target URL:**
   ```
   https://web-chargein.m-devsecops.com/Support/AssistanceNew?moc=2%7CsettingsMenuItems%7CNA%7CSupport%20Requests%7C384
   ```

### Exact HTML DOM Snippets & Automation Selectors

```html
<!-- Parent Menu: Support -->
<a class="Support nav-link d-flex justify-content-between align-items-center parent_class parent_343 active" 
   id="SuperParent_343" 
   data-bs-toggle="collapse" 
   data-bs-target="#analyticsSubmenu_343" 
   role="button" 
   aria-expanded="false" 
   aria-controls="analyticsSubmenu_343" 
   onmouseover="showPopup(343)" 
   onmouseout="hidePopup(343)" 
   onclick="javascript: LoadInnerMenu(this,343,'SuperParent')">
    <div class="d-flex align-items-center">
        <i class="fa fa-dashboard text-aqua" aria-hidden="true"></i>
        <span class="mastermenu">Support</span>
    </div>
    <span class="fa fa-angle-down pull-right rotate-icon" aria-hidden="true"></span>
    <div class="popup" id="popup_343" style="display: none;">Support</div>
</a>

<!-- Submenu Item: Support Requests -->
<a href="/Support/AssistanceNew?moc=2%7CsettingsMenuItems%7CNA%7CSupport%20Requests%7C384" 
   id="Parent_384" 
   class="Support Requests nav-link parent_class parent_384" 
   onmouseover="showPopup(384)" 
   onmouseout="hidePopup(384)" 
   onclick="SetMenuItemId(384,'Parent')" 
   aria-expanded="false">
    <i class="fa fa-dot-circle-o" aria-hidden="true"></i>
    <span>Support Requests</span>
    <div class="popup" id="popup_384" style="display: none;">Support Requests</div>
</a>
```

---

## 2. Support Dashboard & Ticket List Screen

![CMS Support Dashboard](screenshots/01_cms_support_tickets_list.jpg)

### Top Metric Summary Cards
Clicking any card acts as a single-click status filter:
1. **Open** (Counter: 71) - Default view
2. **Re-Opened** (Counter: 0)
3. **In progress** (Counter: 1)
4. **Ticket Paused** (Counter: 0)
5. **Beyond Target** (Counter: 70) - Highlights SLA breaches
6. **Resolved** (Counter: 0)
7. **Closed** (Counter: 1)
8. **All** (Counter: 73)

### Action Toolbar
* **`Support Tickets | + Create` Button:** Opens the agent ticket creation form to log tickets for customers calling the helpline.
* **`Export (Background)` Button:** Triggers an asynchronous CSV/XLSX export job of the currently filtered ticket list.
* **Date Range Picker:** Defaults to current monthly rolling window (e.g., `October 21, 2026 - November 19, 2026`).
* **Settings Gear:** Allows column re-ordering and visibility toggling.

### Data Grid Columns & Capabilities
| Column Header | Field Name | Sorting / Filtering | Description / Example |
| :--- | :--- | :--- | :--- |
| **Action** | `action` | Static | Hyperlinks: `Edit` \| `View` navigating to ticket detail tabs. |
| **Assigned To** | `assigned_to` | Dropdown Filter | Checkbox for bulk assignment + dropdown of agents. |
| **Ticket Id** | `ticket_id` | Sortable, Numeric Filter | Unique numeric identifier (e.g., `973`, `972`, `971`). |
| **Ticket Type** | `ticket_type` | Filter Icon | Classification (e.g., `Hardware`, `Software`, `Billing`). |
| **Category** | `category` | Filter Icon | Primary category (e.g., `Charging`, `Complaint`). |
| **Sub Category**| `sub_category` | Filter Icon | Secondary category (e.g., `Others`, `Payments`). |
| **Source** | `source` | Filter Icon | Channel (e.g., `Public Charging`, `Mobile App`). |
| **Reason** | `reason` | Search Filter | System/User reason (e.g., `Proactive call on cancellation`). |
| **Station Name**| `station_name` | Text Filter | Location (e.g., `M&M testing`). |
| **UserEmailID** | `user_email` | Text Filter | Customer registered email ID. |
| **Charging Station State** | `state` | Dropdown Filter | Geographic territory (e.g., `Maharashtra`). |

---

## 3. Deep Dive into the 5 Ticket Detail Tabs

Access URL: `/Support/AssistanceNew/EditSupportTicket?Tab=1&TicketNo={ticket_id}`

```
+---------------------------------------------------------------------------------------+
| [ Ticket Details ] | [ Attachments ] | [ Tracker ] | [ Assignment History ] | [ Call Log ] |
+---------------------------------------------------------------------------------------+
```

---

### Tab 1: Ticket Details
![Ticket Details Screen](screenshots/02_cms_ticket_details.jpg)

1. **User Details Header Card:**
   * **User Name:** Displays registered customer name (`Electreefi User`).
   * **Status:** Customer account status (`Active`).
   * **Click-to-Call Button:** Green button initiating an outbound call via cloud telephony (Exotel/Twilio) to the customer's phone.
   * **Demographics:** State, City, Pincode (`Uttar Pradesh / Agra / 201301`).
   * **Address:** Full address string with an inline `[Edit]` button for immediate correction.
2. **Ticket Information Form:**
   * **Ticket Related To:** `Public Charging` / `Fleet`
   * **Vehicles / VIN:** Dropdown mapped to user's registered EV.
   * **Charger ID:** `MPCMH103` (Station charger serial).
   * **Charger Model:** `EXICOM360`
   * **Priority:** Dropdown with `Low`, `Medium`, `High`, `Critical`.
   * **Charger Warranty Status:** `Under Warranty`, `NA`.
   * **BookingId:** Charging transaction reservation link.

---

### Tab 2: Attachments
![Attachments Screen](screenshots/03_cms_ticket_attachments.png)

* **Upload Control:**
  * `[Choose Files]` file browser input.
  * `[Upload]` primary button.
  * Supported formats: Images (`.jpg`, `.png`), documents (`.pdf`).
* **Attachment Data Grid:**
  * **Attachment Name:** Clickable file link to view/download from secure S3 bucket.
  * **Uploaded By:** User or agent name.
  * **Role:** Role of uploader (`EndUser`, `SupportAgent`, `Technician`).
  * **Uploaded On:** Timestamp of upload.
  * **Action:** Delete button (with permission-based visibility).

---

### Tab 3: Tracker & SLA Engine
![Tracker Screen](screenshots/04_cms_ticket_tracker_sla.jpg)

* **Real-Time Visual Countdown:** Large prominent timer showing remaining time: `02:47:54 Open`.
* **Telemetry Data Bar:**
  * SLA Start Time: `18/11/2026 06:45 PM`
  * SLA Duration: `24 hours`
  * Elapsed Time: `21 hours 12 minutes`
  * Total Pause Time: `0 minutes`
  * Priority: `High`
  * SLA Status: `ONTRACK` (changes to `BEYOND TARGET` once expired).
  * Consumption Bar: `88% SLA time consumed`.
* **Controls:** `[Pause Ticket]` button.
* **Sub-Navigation:**
  * `Event Timeline`: Chronological audit log of all system and agent activities.
  * `PII Info Logs`: Security access log auditing which agents viewed customer mobile/email details.

---

### Tab 4: Assignment History
![Assignment History Screen](screenshots/05_cms_ticket_assignment_history.png)

* Tracks every ticket transfer between departments, queues, and individual agents.
* Summary Metric: `Total Assignments: X transfers recorded`.
* Log Table: `Transferred From`, `Transferred To`, `Transfer Reason`, `Transferred By`, `Timestamp`.

---

### Tab 5: Call Log
![Call Log Screen](screenshots/06_cms_ticket_call_log.png)

* Automatically logs records when an agent clicks the `[Click To Call]` button in Tab 1:
* **Table Columns:**
  * **Start Time:** Call initiation timestamp (`0001-01-01 00:00:00` if pending or actual connect time).
  * **End Time:** Call hang-up timestamp (`2026-11-18 18:45:33`).
  * **Call From:** Agent DID / Virtual number.
  * **Call To:** Customer contact number (`Electreefi User`).
  * **Duration (in secs):** Actual talk time.
  * **Remarks:** Telephony status (`Call Initiated Successfully`, `Customer Busy`, `Call Dropped`).
  * **Created On:** Record creation timestamp (`2026-11-18 18:45:01`).
