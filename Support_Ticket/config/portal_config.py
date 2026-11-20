"""
Portal Configuration and Target Endpoints for Support Ticketing Automation.
Supports Mahindra ChargeIN portal with credentials, routes, and status codes.
"""

PORTAL = {
    "name": "Mahindra (Charge_IN)",
    "host": "https://web-chargein.m-devsecops.com",
    "username": "AmitSheoran",
    "password": "AmitSheoran@123",
    "has_captcha": True,
}

ROUTES = {
    "LOGIN": f"{PORTAL['host']}/Account/Login",
    "SUPPORT_REQUESTS": f"{PORTAL['host']}/Support/AssistanceNew?moc=2%7CsettingsMenuItems%7CNA%7CSupport%20Requests%7C384",
    "EDIT_TICKET": f"{PORTAL['host']}/Support/AssistanceNew/EditSupportTicket",
}

# The 8 Ticket Statuses in CMS
TICKET_STATUSES = [
    "Open",
    "Re-Opened",
    "In progress",
    "Ticket Paused",
    "Beyond Target",
    "Resolved",
    "Closed",
    "All",
]

# The 5 Ticket Detail Tabs
TICKET_TABS = [
    "Ticket Details",
    "Attachments",
    "Tracker",
    "Assignment History",
    "Call Log",
]
