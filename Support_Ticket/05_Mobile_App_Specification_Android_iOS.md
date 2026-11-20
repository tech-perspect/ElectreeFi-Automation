# 05 - Mobile App Specification (Android & iOS)

## 1. Overview & Mobile App Architecture
The **Mahindra ChargeIN / Electreefi** mobile application (available on both Android and iOS) provides EV drivers with direct access to raise and track support tickets.

```mermaid
journey
    title EV Driver Ticket Creation Journey
    section Access
      Open App: 5: Driver
      Navigate to 'Help & Support': 5: Driver
      Tap 'Raise a Ticket': 5: Driver
    section Input Details
      Select Category (Complaint): 4: Driver
      Select Sub-Category (Payments -> Others): 4: Driver
      Search & Select Station Name: 4: Driver
      Enter Remarks: 4: Driver
      Attach Bank Debit Screenshot: 4: Driver
    section Consents & Submit
      Tick 'Authorised to call': 5: Driver
      Tick 'Declaration': 5: Driver
      Tap 'Submit Ticket': 5: Driver
    section Confirmation
      Receive Ticket ID #973: 5: Driver
      View in 'My Tickets' Tab: 5: Driver
```

---

## 2. Screen-by-Screen User Flow

---

### Screen 1: Help & Support Entry Point
* **Access Path:** Bottom Navigation Bar $\rightarrow$ **More** / **Profile** $\rightarrow$ **Help & Support**.
* **UI Elements:**
  * **Frequently Asked Questions (FAQs):** Searchable list of instant self-service articles.
  * **Customer Care Hotline:** Direct dialer shortcut.
  * **Floating Action Button / Primary Card:** `[ + Raise a Ticket ]` button.
  * **Active Tickets Quick Carousel:** Displays ongoing tickets with status badges (`Open`, `In Progress`).

---

### Screen 2: Step-by-Step Ticket Creation Form

```
+------------------------------------------------------------+
| < Back                  Raise a Ticket                     |
+------------------------------------------------------------+
| 1. Select Category *                                       |
|    (o) Complaint      ( ) Inquiry      ( ) Request         |
|                                                            |
| 2. Select Sub-Category *                                   |
|    [ Payments                                            v]|
|                                                            |
| 3. Sub-Issue Type *                                        |
|    [ Others                                              v]|
|                                                            |
| 4. Charging Station Name *                                 |
|    [ Search Station: "M&M testing"                       Q]|
|    ------------------------------------------------------- |
|    * M&M testing, Pune Expressway                          |
|    * M&M Chakan Fast Hub                                   |
|                                                            |
| 5. Remarks / Problem Description *                         |
|    +-----------------------------------------------------+ |
|    | Amount ₹450 debited from GPay but charging gun      | |
|    | remained locked and session did not start.          | |
|    +-----------------------------------------------------+ |
|    (42 / 500 characters)                                  |
|                                                            |
| 6. Attach Supporting Documents (Optional)                  |
|    [ + Attach Photo / PDF ]                                |
|    [x] Screenshot_20261118.jpg  (1.4 MB)  [Trash Icon]     |
|                                                            |
| 7. Consents & Declarations *                               |
|    [X] Authorised to call                                  |
|        Allow customer support to call my registered number |
|                                                            |
|    [X] I hereby declare that the above furnished           |
|        details are true to the best of my knowledge.       |
|                                                            |
| +--------------------------------------------------------+ |
| |                    SUBMIT TICKET                       | |
| +--------------------------------------------------------+ |
+------------------------------------------------------------+
```

---

### Screen 3: Submission Confirmation & Ticket Success Modal
* **UI Trigger:** User clicks `[ SUBMIT TICKET ]`.
* **API Call:** `POST /api/v1/support/tickets`
* **Success Modal Attributes:**
  * Green Success Animation Icon.
  * **Ticket ID:** `Ticket #973 Created Successfully`.
  * **Assigned SLA:** `Estimated Resolution within 24 Hours`.
  * **Status Badge:** `Status: Open`.
  * **Action Buttons:**
    * `[ View Ticket Details ]` $\rightarrow$ Navigates to Ticket Timeline.
    * `[ Back to Home ]` $\rightarrow$ Returns to Map Screen.

---

### Screen 4: "My Tickets" History & Detail Screen

* **Segmented Filter Tabs:**
  * **Active** (Tickets in `Open`, `In Progress`, `Ticket Paused`, `Beyond Target`)
  * **Resolved** (Tickets marked `Resolved` awaiting user confirmation)
  * **Closed** (Historical resolved/closed tickets)
* **Ticket Card Components:**
  * Header: `Ticket #973` | Date: `18 Nov 2026, 06:45 PM`
  * Category Badge: `Complaint > Payments > Others`
  * Station Name: `M&M testing`
  * Status Pill:
    * `Open` (Blue)
    * `In Progress` (Yellow)
    * `Resolved` (Green)
  * Detail CTA: Tap card to open full ticket thread.
* **Customer Actions on Ticket Detail:**
  * **Add Reply / Comment:** Send additional information to the support agent.
  * **Re-Open Ticket Button:** Visible **only** if status is `Resolved` and timestamp $\le$ 48 hours. Clicking opens a prompt: *"Please tell us why you want to re-open this ticket"* and moves status back to `Re-Open`.
  * **Accept & Close Ticket Button:** User confirms resolution; moves status to `Closed`.

---

## 3. Platform-Specific Permissions & Behaviors

| Feature / Capability | Android (Kotlin / Jetpack Compose) | iOS (Swift / SwiftUI) |
| :--- | :--- | :--- |
| **Document / Photo Attachment** | Requests `READ_MEDIA_IMAGES` / `CAMERA`. Uses Android PhotoPicker API. | Requests `NSPhotoLibraryUsageDescription` & `NSCameraUsageDescription`. Uses `PHPickerViewController`. |
| **Station Name Geolocation** | `ACCESS_FINE_LOCATION` to suggest current GPS charging station. | `NSLocationWhenInUseUsageDescription` for geofenced station matching. |
| **Push Notifications** | Firebase Cloud Messaging (FCM). Alerts on: Ticket Assigned, Status Changed to Resolved, Agent Comment. | Apple Push Notification service (APNs). Silent background badge refresh + interactive alerts. |
| **Offline Mode Handling** | Displays banner: *"No internet connection. Please check your data to submit ticket"*. Form state preserved in Room DB. | Displays network alert. Draft cached in CoreData / SwiftData until connection restored. |
