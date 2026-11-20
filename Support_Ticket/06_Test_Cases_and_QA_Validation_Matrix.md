# 06 - Comprehensive QA Validation Matrix & Test Scenarios

This document outlines the master Quality Assurance test scenarios covering **Mobile App (Android/iOS)** and **Web CMS** for manual verification and sign-off before automating.

---

## Test Suite 1: Mobile App Ticket Creation (Android & iOS)

| Test ID | Test Scenario | Pre-Conditions | Test Steps | Expected Result | Priority |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **TC-MOB-01** | Verify successful ticket creation under `Complaint -> Payments -> Others` | User logged into mobile app. | 1. Go to Help & Support -> Raise Ticket.<br>2. Select Complaint -> Payments -> Others.<br>3. Search & select "M&M testing".<br>4. Enter remarks (>=10 chars).<br>5. Attach PNG screenshot.<br>6. Check both consent boxes.<br>7. Tap Submit. | Ticket is created with status `Open`. Success modal shows Ticket ID and 24h SLA. Ticket appears in "My Tickets" tab. | **P0 (Blocker)** |
| **TC-MOB-02** | Validate mandatory consent checkboxes prevent submission when unchecked | On Ticket Creation screen. | 1. Fill Category, Sub-category, Station, Remarks.<br>2. Leave "Authorised to call" unchecked.<br>3. Tap Submit. | Form shows validation error: *"Please authorize our support agent to call you"*. Submit button disabled or blocked. | **P1 (Critical)** |
| **TC-MOB-03** | Validate declaration checkbox is mandatory | On Ticket Creation screen. | 1. Fill all details.<br>2. Check "Authorised to call".<br>3. Leave "Declaration" unchecked.<br>4. Tap Submit. | Error displayed: *"You must accept the declaration to submit the ticket"*. API call is not triggered. | **P1 (Critical)** |
| **TC-MOB-04** | Validate Station Name search & autocomplete | Valid stations configured in backend. | 1. Type "M&M" in station search.<br>2. Verify dropdown results.<br>3. Select "M&M testing". | Station ID and Station Name are populated in ticket payload. | **P1 (Critical)** |
| **TC-MOB-05** | Validate attachment size & format restrictions | Storage permission granted. | 1. Try uploading an executable (`.exe` or `.apk`).<br>2. Try uploading a `.pdf` > 5MB. | System rejects unsupported formats and oversized files with clear error banners. | **P2 (Normal)** |
| **TC-MOB-06** | Verify customer can Re-Open a resolved ticket within 48 hours | Ticket #973 status is `Resolved`. | 1. Open Ticket #973 in app.<br>2. Tap `[Re-Open Ticket]`.<br>3. Enter re-open reason: *"Money still not refunded"*.<br>4. Submit. | Ticket status updates to `Re-Open`. App shows Re-Opened badge. In CMS, ticket counter moves to `Re-Opened`. | **P1 (Critical)** |
| **TC-MOB-07** | Verify customer cannot Re-Open a ticket after 48 hours or if Closed | Ticket status is `Closed`. | 1. Open Closed ticket in app. | `[Re-Open Ticket]` button is hidden. Message shows *"Ticket has been permanently closed"*. | **P2 (Normal)** |

---

## Test Suite 2: CMS Web Portal Ticket Management & Actions

| Test ID | Test Scenario | Pre-Conditions | Test Steps | Expected Result | Priority |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **TC-CMS-01** | Verify navigation to Support Requests page | Agent logged into CMS. | 1. Click "Support" on left navigation (`SuperParent_343`).<br>2. Click "Support Requests" (`Parent_384`). | Page navigates to `/Support/AssistanceNew`. Support menu stays active and expanded. | **P0 (Blocker)** |
| **TC-CMS-02** | Verify metric card counts match table rows | Tickets exist across statuses. | 1. Note count on "Open" card (e.g. 71).<br>2. Click "Open" card.<br>3. Verify total rows in grid pagination. | Grid filters to show only Open tickets; footer shows `1-30 of 71 items`. | **P1 (Critical)** |
| **TC-CMS-03** | Verify clicking "Edit | View" opens 5-tab detail view | On Support Requests grid. | 1. Locate Ticket #973.<br>2. Click `Edit | View`. | Navigates to `/Support/AssistanceNew/EditSupportTicket?Tab=1&TicketNo=973`. All 5 tabs visible. | **P0 (Blocker)** |
| **TC-CMS-04** | Verify Click-to-Call telephony trigger in Tab 1 | Telephony service integrated. | 1. In Ticket Details tab, locate customer phone.<br>2. Click green `[Click To Call]` button. | Webhook triggers outbound agent call. Toast shows *"Call Initiated Successfully"*. Call Log recorded. | **P1 (Critical)** |
| **TC-CMS-05** | Verify Document Upload in Tab 2 (Attachments) | User in Tab 2. | 1. Click "Choose Files".<br>2. Select `receipt.png`.<br>3. Click red `[Upload]` button. | File uploads to S3. New row added to Attachments table with Uploader Name, Role, and Timestamp. | **P1 (Critical)** |
| **TC-CMS-06** | Verify SLA Countdown & Pause Ticket logic in Tab 3 (Tracker) | Ticket in `Open` or `In Progress`. | 1. Open Tab 3.<br>2. Check active countdown timer.<br>3. Click `[Pause Ticket]`.<br>4. Enter pause reason.<br>5. Confirm. | Status changes to `Ticket Paused`. Timer freezes. Event logged in Event Timeline. | **P0 (Blocker)** |
| **TC-CMS-07** | Verify Resume Ticket logic updates total pause time | Ticket currently `Ticket Paused`. | 1. Open Tab 3.<br>2. Click `[Resume Ticket]`. | Status moves back to `In Progress`. `Total Pause Time` increases. SLA deadline shifts forward. | **P1 (Critical)** |
| **TC-CMS-08** | Verify Beyond Target status transition upon SLA breach | Ticket SLA duration = 24h. | 1. Fast-forward clock / simulate elapsed time > 24h.<br>2. Refresh dashboard. | Ticket counter moves to `Beyond Target`. Status changes to `Beyond Target` with red badge. | **P1 (Critical)** |
| **TC-CMS-09** | Verify Call Log auditing in Tab 5 | Outbound call was executed. | 1. Open Tab 5 (Call Log). | Displays Call Start, End, Duration (seconds), Call To (`Electreefi User`), and Remarks. | **P2 (Normal)** |
| **TC-CMS-10** | Verify Background Export functionality | Filter applied (e.g. Maharashtra). | 1. Click `[Export (Background)]`. | Notification confirms export job started. CSV/Excel file downloads with all filtered ticket rows. | **P2 (Normal)** |

---

## Test Suite 3: Automated Proactive Ticket Generation (IoT Session Events)

| Test ID | Test Scenario | Trigger Event | Expected Result | Priority |
| :--- | :--- | :--- | :--- | :--- |
| **TC-IOT-01** | Abrupt session interruption (< 1 minute session duration) | OCPP `StopTransaction` received within 45s of `StartTransaction`. | System auto-generates Ticket with Reason: *"Charging Session Too Short: The charging session ended in less than one minute"*. Priority set to `High`. | **P1 (Critical)** |
| **TC-IOT-02** | Remote stop failure / Connector lock stuck | OCPP `UnlockConnector` returns `UnlockFailed`. | Auto-generates Ticket under Category: `Complaint -> Charger`. Dispatches alert to on-duty operations queue. | **P1 (Critical)** |
