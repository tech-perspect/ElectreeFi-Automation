# 02 - Ticket Status Lifecycle, State Transitions & SLA Tracking Engine

## 1. Ticket Status Definitions

The system defines **8 distinct status categories** represented as metric filters in the CMS dashboard:

```
+-------------------------------------------------------------------------------------------------------+
|  [ 71 ]     |  [ 0 ]       |  [ 1 ]       |  [ 0 ]         |  [ 70 ]         |  [ 0 ]    |  [ 1 ]     |
|   Open      |  Re-Opened   | In progress  | Ticket Paused  | Beyond Target   | Resolved  |  Closed    |
+-------------------------------------------------------------------------------------------------------+
```

| # | Status Name | Visual Identifier | Description & Trigger Conditions |
| :--- | :--- | :--- | :--- |
| **1** | **Open** | Blue Card | **Default state** assigned automatically when a ticket is created via Mobile App, CMS agent creation, or IoT telemetry. Indicates no active agent investigation has commenced yet. |
| **2** | **Re-Open** | Blue Card | Triggered when a customer or agent re-opens a previously **Resolved** ticket within the allowable window (e.g., 48 hours) because the reported issue was not satisfactorily resolved or has recurred. |
| **3** | **In Progress** | Yellow Card | Transitioned when an assigned support engineer or field technician begins active investigation, initiates a diagnostic check, or contacts the customer. |
| **4** | **Ticket Paused** | Dark/Grey Card | Applied when work cannot proceed due to external dependencies: **Waiting on Customer Response**, **Waiting on Spare Parts/OEM (e.g., Exicom/Delta)**, or **Site Inaccessible**. While paused, the SLA countdown timer is frozen. |
| **5** | **Beyond Target** | Red Card (Warning) | Automatically flagged by the background SLA engine when the `Elapsed Time - Total Pause Time` exceeds the committed `SLA Duration` (e.g., 24 hours). Requires supervisor escalation. |
| **6** | **Resolved** | Green Card (Check) | Set by the support agent when the issue is fixed (e.g., payment refunded, charger firmware rebooted, gun unlocked) and a resolution comment is logged. The customer is notified to verify. |
| **7** | **Closed** | Cyan/Cross Card | The terminal state. Triggered when the customer explicitly accepts the resolution in the app, or automatically after 48 hours of inactivity following the "Resolved" status. No further edits allowed. |
| **8** | **All** | Blue/Grid Card | Meta-view aggregating tickets across all active and historical statuses for holistic filtering and reporting. |

---

## 2. State Transition Flow Diagram

```mermaid
stateDiagram-v2
    [*] --> Open: Ticket Created (App / CMS / IoT)
    
    Open --> In_Progress: Agent Assigns & Starts Investigation
    Open --> Beyond_Target: SLA Timer Expires (Auto-trigger)
    
    In_Progress --> Ticket_Paused: Waiting on Customer / Parts
    Ticket_Paused --> In_Progress: Info Received / Agent Resumes
    
    In_Progress --> Beyond_Target: SLA Timer Expires (Auto-trigger)
    Beyond_Target --> In_Progress: Escalated Agent Continues Work
    
    In_Progress --> Resolved: Solution Provided & Verified
    Beyond_Target --> Resolved: Late Solution Provided
    
    Resolved --> Closed: Customer Accepts / Auto-close (48h)
    Resolved --> Re_Open: Customer Rejects Resolution (within 48h)
    
    Re_Open --> In_Progress: Re-assigned to Senior Engineer
    Re_Open --> Beyond_Target: Re-opened SLA Breached
    
    Closed --> [*]: Permanent Terminal State
```

---

## 3. SLA Countdown Engine & Real-Time Tracking

As shown in **Tracker Tab** (`EditSupportTicket?Tab=1&TicketNo=973`), the system includes a dedicated real-time SLA countdown engine:

![CMS Ticket Tracker](screenshots/04_cms_ticket_tracker_sla.jpg)

### Key Metrics Tracked
* **Active Countdown Clock:** Visual timer displaying remaining SLA time (e.g., `02:47:54 Open` in red when near breach, green when comfortable).
* **SLA Start Time:** Exact timestamp of ticket creation (`18/11/2026 06:45 PM`).
* **SLA Duration:** Committed service window based on Priority:
  * **Critical:** 4 Hours
  * **High:** 24 Hours
  * **Medium:** 48 Hours
  * **Low:** 72 Hours
* **Elapsed Time:** Cumulative wall-clock time since creation (`21 hours 12 minutes`).
* **Total Pause Time:** Cumulative duration during which the ticket was in `Ticket Paused` status (`0 minutes`).
* **Effective Time Consumed:** 
  $$\text{Effective Time} = \text{Elapsed Time} - \text{Total Pause Time}$$
* **SLA Consumption Percentage:**
  $$\text{SLA \% Consumed} = \left( \frac{\text{Effective Time}}{\text{SLA Duration}} \right) \times 100$$
  *(In the screenshot: 88% SLA time consumed with a red progress bar).*
* **SLA Status Flag:**
  * **ONTRACK:** $\text{SLA \%} \le 80\%$ (Green)
  * **AT RISK:** $80\% < \text{SLA \%} < 100\%$ (Orange/Amber)
  * **BREACHED (BEYOND TARGET):** $\text{SLA \%} \ge 100\%$ (Red)

### Pause & Resume Ticket Mechanism
* **Pause Action:**
  1. Agent clicks `[Pause Ticket]` button on the Tracker screen.
  2. A mandatory modal asks for **Pause Reason** (e.g., `Waiting for Customer OTP/Confirmation`, `Vendor Replacement Part In Transit`).
  3. System sets status = `Ticket Paused`, records pause start timestamp, and halts the countdown clock.
* **Resume Action:**
  1. Agent clicks `[Resume Ticket]`.
  2. System calculates `Pause Duration = Now - Pause Start`, adds it to `Total Pause Time`, shifts the final deadline forward by that exact delta, and resumes active countdown.

---

## 4. Audit Trail & Event Timeline Logging

Every state transition, agent action, phone call, and comment is appended immutably to the **Event Timeline**:

| Timestamp | Actor | Role | Action / Comments | Status | Priority |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 18 Nov 2026 6:45 PM | System Watchdog | System | Ticket created by Electreefi User | Open | High |
| 18 Nov 2026 6:45 PM | Electreefi User | EndUser | Charging Session Too Short: The charging session ended in less than one minute, indicating a possible interruption. | Open | High |
| 18 Nov 2026 6:45 PM | Telephony Integration | Service | Call Initiated Successfully | Open | High |
| 19 Nov 2026 10:15 AM | Amit Sheoran | Support Agent | Contacted customer; requested screenshot of bank debit. | In Progress | High |
| 19 Nov 2026 10:30 AM | Amit Sheoran | Support Agent | Paused ticket awaiting customer bank statement. | Ticket Paused | High |
