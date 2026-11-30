# 03 - Ticket Categories, Sub-Categories & Form Hierarchy

## 1. Category & Sub-Category Classification Matrix

The Support Ticketing System organizes customer issues under a **3-Tier Taxonomy**:

```mermaid
graph TD
    Root["Ticket Category"]
    
    Cat1["1. Complaint"]
    Cat2["2. Inquiry"]
    Cat3["3. Request"]
    
    Root --> Cat1
    Root --> Cat2
    Root --> Cat3
    
    Cat1 --> Sub1_1["1.1 Payments"]
    Cat1 --> Sub1_2["1.2 App Usage"]
    Cat1 --> Sub1_3["1.3 Charger"]
    Cat1 --> Sub1_4["1.4 Others"]
    
    Cat2 --> Sub2_1["2.1 Tariff & Pricing"]
    Cat2 --> Sub2_2["2.2 Station Location & Access"]
    Cat2 --> Sub2_3["2.3 Vehicle Compatibility"]
    Cat2 --> Sub2_4["2.4 Others"]
    
    Cat3 --> Sub3_1["3.1 RFID Card Issuance"]
    Cat3 --> Sub3_2["3.2 Wallet / Refund Request"]
    Cat3 --> Sub3_3["3.3 Profile & GST Update"]
    Cat3 --> Sub3_4["3.4 Others"]

    Sub1_1 --> Flow["Sub-Category: Others -> Station Name -> Remarks -> Attach Doc -> Consents -> Submit"]
```

---

## 2. Detailed Category Breakdown

| Primary Category | Sub-Category | Typical Customer Problem Scenarios | Required Diagnostic Inputs | Default Priority |
| :--- | :--- | :--- | :--- | :--- |
| **1. Complaint** | **1.1 Payments** | Amount deducted via UPI/Card but wallet not credited; Overcharged session; Double debit on transaction. | Transaction ID, Bank Ref No, Screenshot | **High** |
| | **1.2 App Usage** | App crashing on QR scan; Bluetooth auto-connect failing; Map not showing live status; Login OTP delay. | App OS (Android/iOS), App Version, Error message | **Medium** |
| | **1.3 Charger** | Connector gun locked in car inlet; Charger screen unresponsive; Emergency stop stuck; Low charging rate (kW). | Station Name, Charger ID, Connector ID, Vehicle VIN | **Critical / High** |
| | **1.4 Others** | Parking bay blocked by ICE vehicle; Poor illumination; Cleanliness; General dissatisfaction. | Station Name, Photo attachment | **Low / Medium** |
| **2. Inquiry** | **2.1 Tariff & Pricing** | Off-peak unit rate query; Idle parking fee clarification; Monthly subscription inquiries. | Station Name, Connection type (AC/DC) | **Low** |
| | **2.2 Station Access** | Gates locked after hours; Security guard refusing entry; Underground parking navigation. | Station Name | **Medium** |
| | **2.3 Vehicle Compatibility** | CCS2 vs CHAdeMO vs GB/T inquiry for new EV models. | Vehicle Make / Model / Year | **Low** |
| | **2.4 Others** | General charging network expansion questions. | City / Highway Route | **Low** |
| **3. Request** | **3.1 RFID Card** | Requesting new RFID physical tag; Lost RFID card deactivation. | Delivery Address, Pincode | **Medium** |
| | **3.2 Refund Request** | Security deposit return; Failed reservation fee refund. | Booking ID, Bank Account/UPI | **High** |
| | **3.3 Profile & GST** | Adding corporate GSTIN to tax invoice; Changing registered mobile number. | GST Certificate, KYC Document | **Medium** |
| | **3.4 Others** | Account deletion or data export requests. | Customer Declaration | **Low** |

---

## 3. End-to-End Field Mapping (Mobile App Creation Form)

Focusing on the primary field creation journey:
**Complaint $\rightarrow$ Payments $\rightarrow$ Others**

```
+-------------------------------------------------------------+
|                     Raise Support Ticket                    |
+-------------------------------------------------------------+
| Select Category:       [ Complaint                        v ]|
| Select Sub-Category:   [ Payments                         v ]|
| Sub-Issue Type:        [ Others                           v ]|
|                                                             |
| Charging Station Name: [ M&M testing, Pune Road          Q ]|
| (Type or search nearby station)                             |
|                                                             |
| Remarks / Description:                                      |
| [ Money debited ₹450 via GPay but session failed to start.  ]|
| [ Please refund my money immediately.                     ] |
|                                                             |
| Attach Document / Photos:                                   |
| [ + Attach doc ] (Supports JPG, PNG, PDF up to 5MB)         |
| [x] bank_receipt_9921.jpg (1.2 MB)                          |
|                                                             |
| Declarations & Consents:                                    |
| [x] Authorised to call                                      |
|     (Allow support agent to call your registered mobile)    |
|                                                             |
| [x] I hereby declare that the above furnished details       |
|     are true to the best of my knowledge.                   |
|                                                             |
|                      [ SUBMIT TICKET ]                      |
+-------------------------------------------------------------+
```

### Detailed Field Specification & Validation Rules

| Field Label | UI Element | Mandatory? | Validation Rule | Error Message on Failure |
| :--- | :--- | :--- | :--- | :--- |
| **Category** | Dropdown / Radio Card | Yes | Must select one of: `Complaint`, `Inquiry`, `Request` | *"Please select a ticket category."* |
| **Sub-Category** | Dependent Dropdown | Yes | Populated dynamically based on chosen Category | *"Please select a valid sub-category."* |
| **Charging Station Name** | Autocomplete Search Box | Conditional (Mandatory for Payments & Charger complaints) | Min 3 characters for autocomplete; must match a valid Station in DB or custom entry. | *"Please search and select the charging station where the incident occurred."* |
| **Remarks** | Multiline Text Area | Yes | Min 10 chars, Max 500 chars. Sanitized against XSS/HTML tags. | *"Please provide descriptive remarks (minimum 10 characters)."* |
| **Attach Document** | File Picker Button (Camera / Storage) | Optional | Allowed formats: `.jpg`, `.jpeg`, `.png`, `.pdf`. Max 5 MB per file. Up to 3 files. | *"File size exceeds 5MB or invalid format."* |
| **Authorised to call** | Checkbox | Yes | Must be checked (`true`) to allow outbound telephony. | *"Please authorize our support agent to call you for resolution."* |
| **Declaration Checkbox** | Checkbox | Yes | Legal declaration: *"I hereby declare that the above furnished details are true to the best of my knowledge"*. | *"You must accept the declaration to submit the ticket."* |
| **Submit Button** | Primary Action Button | Yes | Disabled until all mandatory fields & checkboxes are valid. Emits `POST /api/v1/support/tickets`. | - |

---

## 4. CMS Backend Extended Ticket Attributes

When viewed or edited inside the CMS portal (`EditSupportTicket?Tab=1&TicketNo=973`), the ticket entity binds additional automated diagnostic telemetry:

![CMS Ticket Details View](screenshots/02_cms_ticket_details.jpg)

* **User Details Card:**
  * User Name: `Electreefi User`
  * Status: `Active`
  * Mobile Number: `Click To Call` (Integrates directly with CRM Telephony)
  * Email ID: `user@domain.com`
  * State / City / Pincode: `Uttar Pradesh / Agra / 201301`
  * Address: `Noida uttarpradesh Saharanpur`
* **Hardware & Operational Parameters:**
  * **Ticket Related To:** `Public Charging` / `Fleet Charging` / `Home Charging`
  * **Vehicles / VIN:** Pulled from user profile garage (e.g., `Mahindra XUV400 / MA1TC...`)
  * **Charger ID:** Unique identifier of the EVSE (e.g., `MPCMH103`)
  * **Charger Model:** Hardware OEM model (e.g., `EXICOM360`)
  * **Serial Number:** Physical board serial number (e.g., `ABCDEF1234567`)
  * **Priority:** `Low`, `Medium`, `High`, `Critical`
  * **Charger Warranty Status:** `Under Warranty`, `Out of Warranty`, `NA`
  * **Booking ID:** Associated charging session reservation ID.
