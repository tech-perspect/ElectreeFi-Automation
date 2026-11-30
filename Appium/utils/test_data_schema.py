"""Fields shown on the runner's Test Data page. Values are stored in .env (one source of truth for the tests)."""

MOBILE = r"^\d{10}$"
PIN = r"^\d{4}$"
NUMBER = r"^\d+(\.\d+)?$"

SECTIONS = [
    ("Main test account (Phase 1-4)", "Registered user used by Login, Change PIN, Profile, Wallet and end-user charging.", [
        ("EF_USER_MOBILE", "Mobile", MOBILE, ""),
        ("EF_USER_PIN", "PIN", PIN, ""),
        ("EF_USER_NAME", "Profile name", None, "Exactly as shown in the app; blank = only check it is not empty"),
        ("EF_NEW_PIN", "Temporary new PIN", PIN, "Used by Change/Forgot PIN tests; the original PIN is restored"),
    ]),
    ("Phase 1 - sign-up & login data", "Fresh numbers must be yours: the OTP is sent to them.", [
        ("EF_UNREGISTERED_MOBILE", "Unregistered mobile", MOBILE, "Login TCLP004"),
        ("EF_SIGNUP_MOBILE", "Sign-up mobile 1", MOBILE, "TCSU001 (Set PIN) and name/validation cases"),
        ("EF_SIGNUP_MOBILE_2", "Sign-up mobile 2", MOBILE, "TCSU004 (Don't set PIN)"),
        ("EF_SIGNUP_NAME", "Sign-up name", None, ""),
        ("EF_NOPIN_MOBILE", "Registered user without PIN", MOBILE, "OTP login TCSU005"),
        ("EF_EXISTING_EMAIL", "Email already used by another account", r"^[^@\s]+@[^@\s]+\.[^@\s]+$", "TCSU034/035, TCEP005"),
        ("EF_STATION_NAME", "Station for station-page tests", None, "Search text, e.g. tstation"),
        ("EF_ROUTE_DESTINATION", "Route planner destination", None, ""),
        ("EF_VEHICLE_NUMBER", "Vehicle number", None, "Blank = auto-generate"),
    ]),
    ("Accounts per user type (Phase 4)", "Mobile / PIN / name for each user type used by the charging sheets.", [
        (f"EF_{p}_{f}", f"{label} - {f.title()}", {"MOBILE": MOBILE, "PIN": PIN, "NAME": None}[f], "")
        for p, label in (("CORP", "Corporate"), ("NEWUSER", "New user"), ("CAPTIVE", "Captive"),
                         ("NONCAPTIVE", "Non-captive"), ("SUB", "Subscription"), ("POSTPAY", "Post-payment"))
        for f in ("MOBILE", "PIN", "NAME")
    ]),
    ("Stations & chargers (Phase 4)", "Station = text searched in the app. Charger ID = shown to you in simulator prompts.", [
        (f"EF_{k}_{t}", f"{t.title() if t != 'THIRDPARTY' else 'Third-party'} - {'Station' if k == 'STATION' else 'Charger ID'}", None, "")
        for t in ("OCPP", "OCPI", "THIRDPARTY", "CAPTIVE", "POSTPAY") for k in ("STATION", "CHARGER")
    ]),
    ("Rates & invoice (Phase 4)", "Price per unit (Rs/kWh) used to recalculate invoices.", [
        *[(f"EF_RATE_{t}", f"Rate - {t.title() if t != 'THIRDPARTY' else 'Third-party'}", NUMBER, "")
          for t in ("OCPP", "OCPI", "THIRDPARTY", "CAPTIVE", "POSTPAY")],
        ("EF_GST_PERCENT", "GST %", NUMBER, ""),
        ("EF_INVOICE_TOLERANCE", "Allowed difference (Rs)", NUMBER, ""),
    ]),
    ("Payments (Phase 3)", "", [
        ("EF_RECHARGE_AMOUNT", "Wallet recharge amount (Rs)", r"^\d+$", ""),
        ("EF_PROMO_CODE", "Promo code", None, "For promo-code charging cases"),
    ]),
]
# CMS URL / login / password are per product and live on the Config page (/config).

QR_IMAGES = [
    ("ocpp", "Valid OCPP charger"), ("ocpi", "Valid OCPI charger"), ("thirdparty", "Third-party charger"),
    ("captive", "Captive charger"), ("postpay", "Post-payment charger"), ("invalid", "Invalid QR"),
    ("nounderscore_ocpp", "OCPP QR without underscore"), ("nounderscore_ocpi", "OCPI QR without underscore"),
    ("nounderscore_thirdparty", "Third-party QR without underscore"),
]

SECRET_KEYS = {k for _, _, fields in SECTIONS for k, _, _, hint in fields if hint == "secret"}
ALL_KEYS = [k for _, _, fields in SECTIONS for k, _, _, _ in fields]
