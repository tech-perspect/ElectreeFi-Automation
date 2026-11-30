# 01 - System Overview & Multi-Platform Architecture

## 1. Feature Overview
The **Support Ticketing System** is a mission-critical module integrated into the **Mahindra ChargeIN (Electreefi)** EV Charging Platform ecosystem. It provides an end-to-end incident management, inquiry tracking, and resolution workflow across three customer-facing and back-office touchpoints:
1. **Android Mobile Application** (EV Drivers / End Users)
2. **iOS Mobile Application** (EV Drivers / End Users)
3. **CMS Web Portal** (Charge Point Operators [CPOs], Call Center Support Agents, Operations Supervisors)

---

## 2. High-Level Architecture Diagram

```mermaid
flowchart TD
    subgraph CustomerTouchpoints["Customer & Trigger Channels"]
        A1["Android App (End User)"]
        A2["iOS App (End User)"]
        A3["Customer Phone Call / Email"]
        A4["IoT Charger Telemetry / Session Event (Auto-Trigger)"]
    end

    subgraph BackendGateway["API Gateway & Telephony Service"]
        B1["REST API Gateway (Auth, Validation, Routing)"]
        B2["Cloud Telephony / Click-to-Call Service (Exotel / Twilio)"]
        B3["Session Watchdog / Proactive Failure Event Bus"]
    end

    subgraph CMSPortal["Mahindra ChargeIN CMS Web Portal"]
        C1["Support Dashboard (/Support/AssistanceNew)"]
        C2["Ticket Management & SLA Engine"]
        C3["Call Center Agent Console"]
    end

    subgraph StorageLayer["Data & File Repositories"]
        D1[("Ticket Master DB (PostgreSQL / MySQL)")]
        D2[("Encrypted Blob Storage (S3 - Attachments)")]
        D3[("Call Logs & Audit Trail DB")]
    end

    A1 -->|POST /api/v1/support/tickets| B1
    A2 -->|POST /api/v1/support/tickets| B1
    A3 -->|Agent manual creation| C3
    A4 -->|Kafka / RabbitMQ Event| B3
    B3 -->|Auto-create proactive ticket| B1

    B1 --> C2
    C3 --> B1
    C1 <--> C2
    C3 <-->|Click-to-Call Trigger| B2
    B2 -->|CDR Webhook| D3

    C2 <--> D1
    C2 <--> D2
    C2 <--> D3
```

---

## 3. Ticket Creation Channels

The ticketing system supports **Three Distinct Creation Channels**:

### Channel 1: Mobile App User-Initiated (Android & iOS)
* **Actor:** Registered EV Driver / End-User.
* **Trigger:** User encounters an issue in the field (e.g., payment deducted but session did not start, gun locked, charger damaged).
* **Flow:**
  1. User navigates to **Help & Support -> Raise a Ticket**.
  2. Selects **Category** (Complaint, Inquiry, Request).
  3. Selects **Sub-Category** (e.g., Payments -> Others).
  4. Selects **Charging Station Name** (via GPS/Station ID search).
  5. Enters **Remarks** / description.
  6. Attaches optional photos/screenshots.
  7. Checks mandatory declarations:
     - `[x] Authorised to call`
     - `[x] I hereby declare that the above furnished details are true to the best of my knowledge`
  8. Clicks **Submit**.
* **System Action:** Ticket created with Status = `Open`, Source = `Mobile App`, Priority = `Medium`/`High`.

### Channel 2: CMS Web Portal Agent-Initiated (Inbound Calls & Emails)
* **Actor:** Call Center / Customer Care Representative.
* **Trigger:** Customer calls customer care helpline or sends an email describing an issue.
* **Flow:**
  1. Agent logs in to the **ChargeIN CMS Web Portal**.
  2. Navigates to **Support -> Support Requests** (`/Support/AssistanceNew`).
  3. Clicks **+ Create** button above the ticket table.
  4. Searches for user by Mobile Number / Email ID / Vehicle VIN.
  5. Selects Category, Sub-Category, Charger ID, Station Name, Priority, and enters customer remarks.
  6. Submits the ticket on behalf of the customer.
* **System Action:** Ticket created with Status = `Open`, Source = `Customer Care / Web`, Assigned To = `Agent / Queue`.

### Channel 3: Automated Proactive System Tickets
* **Actor:** Automated IoT Session Watchdog.
* **Trigger:** Telemetry anomalies (e.g., *"Charging Session Too Short: The charging session ended in less than one minute, indicating a possible interruption"*, or automatic trigger on remote stop failure).
* **System Action:**
  - Auto-creates ticket with Reason = `Proactive call on cancellation` or `Abrupt Session Termination`.
  - Populates Charger ID, Charger Model, Serial Number, and User details automatically.
  - Generates initial call request or assigns to agent queue for proactive outbound calling.

---

## 4. Key Actors & Permissions Matrix

| Actor | Channels | Permissions |
| :--- | :--- | :--- |
| **End User (Driver)** | Android / iOS App | Create ticket, attach images, view ticket status, receive push notification updates, re-open resolved tickets within 48h. |
| **Customer Support Agent** | CMS Web Portal | Create tickets on behalf of users, view assigned tickets, update ticket status, use Click-to-Call, add internal notes, pause ticket. |
| **Field Service Technician** | CMS / Field App | Receive dispatched tickets, update diagnosis, upload site inspection photos, mark ticket as Resolved. |
| **Support Supervisor / Admin** | CMS Web Portal | Re-assign tickets, modify SLAs, view Beyond Target alerts, generate background export reports, audit PII and call logs. |

---

## 5. Unified Ticket Data Model

| Field Name | Type | Description | Mandatory? | Sample Value |
| :--- | :--- | :--- | :--- | :--- |
| `ticket_id` | Integer (Auto-increment) | Unique ticket reference number | System | `973` |
| `ticket_status` | Enum | Current lifecycle state | System | `Open`, `In Progress`, `Ticket Paused`, `Beyond Target`, `Resolved`, `Closed` |
| `ticket_source` | Enum | Origin channel | System | `Mobile App (Android)`, `Mobile App (iOS)`, `Public Charging`, `Call Center` |
| `user_name` | String | Customer registered full name | Yes | `Electreefi User` |
| `mobile_number` | String (E.164) | Customer contact number | Yes | `+919876543210` |
| `email_id` | String | Customer registered email | Optional | `user@electreefi.com` |
| `category` | Enum | Primary ticket classification | Yes | `Complaint`, `Inquiry`, `Request`, `Charging` |
| `sub_category` | Enum | Secondary classification | Yes | `Payments`, `App Usage`, `Charger`, `Others` |
| `station_name` | String | Charging station location | Conditional | `M&M testing` / `Noida Sec 62 CPO` |
| `charger_id` | String | Specific EVSE identifier | Conditional | `MPCMH103` |
| `charger_model` | String | Manufacturer model | System/Auto | `EXICOM360` |
| `serial_number` | String | Hardware serial number | System/Auto | `ABCDEF1234567` |
| `vehicle_vin` | String | Vehicle Identification Number | Optional | `MA1TC2XYZ12345678` |
| `booking_id` | String | Charging session booking reference | Optional | `BK-20261118-091` |
| `priority` | Enum | Criticality level | Yes | `Low`, `Medium`, `High`, `Critical` |
| `sla_duration_hours` | Integer | Allocated SLA resolution window | System | `24` (Hours) |
| `sla_start_time` | Timestamp | Timestamp when ticket was created | System | `18/11/2026 06:45 PM` |
| `is_call_authorized` | Boolean | Customer consent to call back | Yes | `True` |
| `declaration_accepted`| Boolean | Legal truth declaration | Yes | `True` |
