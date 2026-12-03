"""
Charge_IN Android device checks for the More-menu support screens:
  Contact Us (CU-), FAQ's (FAQ-), Complaint or Grievance (CG-) and Support Ticket / Raise A Complaint (ST-).
Verified on OnePlus CPH2487 (Android 16), app 1.0.10, staging, 2026-12-03.

Screens (resource ids / texts):
  Contact Us   WebViewActivity, header_txt "Contact Us"; web nodes "Send an email" (mailto CHARGEINHELP@mahindra.com,
               opens the share chooser), "Call us" (tel:+918069236278, opens the dialer: digits "+91 80 6923 6278"),
               "Our location" + address. Gmail compose shows the recipient in peoplekit_chip; the draft is discarded.
  FAQ's        WebViewActivity, header_txt "FAQ's"; accordion: answers are only in the dump while expanded.
               Baseline text: utils/chargein_faq_content.py.
  Complaint    ComplainHomeActivity, header "Complaint", tabs Open / Closed, cards (assigne_to_txt_val = ticket id,
               issue_commnet_txt_val, reported_date_txt_val, forward_img), no_close_complain_found, create_ticket_txt.
               Detail: "Complaint Detail" (history_issue_id_val, issue_status_txt_val, station_name_txt_val, ...).
  Raise A      CreateComplainActivity: ticket_type_spinner / category_spinner / sub_category_spinner (PopupWindow,
  Complaint    options in text1), autoCompleteFilterByName (suggestions are a popup outside the dump: the first row
               is tapped just below the field), remark_edit_txt, attach_doc_constraintLL (Choose Option: Upload Image
               [Photo(s) / Camera] / Upload Document), doc_name, kyc_delete_img, authorised_call (consent dialog
               alertMessage NO=cancel / YES=okay), here_by_decleration, submit_btn.
               Submit toasts in order: "Please select category" / "Please select sub category" / "Please enter
               details" / "Please check here by declaration.". Category Payments shows a 24-48 hours notice.
No check submits a ticket, sends an email or places a call.
"""
import html
import os
import re
import subprocess
import time

from utils import chargein_phase3_runner as p3

_find, _nodes, _tap_rid, _wait_focus = p3._find, p3._nodes, p3._tap_rid, p3._wait_focus

SUPPORT_CHECKS = (
    {f"CU-{i:03d}" for i in range(1, 7)}          # Contact Us
    | {f"FAQ-{i:03d}" for i in range(1, 11)}      # FAQ's
    | {f"CG-{i:03d}" for i in range(1, 8)}        # Complaint or Grievance
    | {f"ST-{i:03d}" for i in range(1, 16)}       # Support Ticket (Raise A Complaint)
)

CONTACT_EMAIL = "CHARGEINHELP@mahindra.com"
CONTACT_PHONE_DIGITS = "918069236278"               # +91 80-69236278
CONTACT_ADDRESS = "Charge_iN, M&M Automotive division, K Shed 3, Akurli road, Kandivali (East), Mumbai 400101"

# Raise A Complaint dropdown data as shown by the app on 2026-12-03 (dropdown order)
CATEGORY_TYPES = ["Complaint", "Inquiry", "Request"]
CATEGORIES = {
    "Complaint": ["Payments", "App usage", "Charger", "Others", "Payments"],
    "Inquiry": ["App usage", "Charger", "Charging", "Others", "Payments", "Business Inquiry"],
    "Request": ["Charger", "Chargers"],
}
SUB_CATEGORIES = {
    "App usage": ["Scan QR code", "Book a slot", "Start charging from App", "Stop charging from App",
                  "Get OTP for Charging", "I have some other issue", "Others"],
    "Charger": ["Operate the Charger", "locate the QR code", "Locate the Charger", "I have some other issue",
                "Emergency Stop", "Others"],
    "Others": ["I have some other issue", "Login to the App", "Operate the App", "Others"],
    "Charging": ["Pay using payment gateway", "Pay using wallet", "Recharge my account",
                 "Get the refund of my last transaction", "Others"],
    "Payments": ["Others"],
}
PAYMENT_NOTICE = ("Kindly wait for 24 to 48 Hours before registering a payment related complaints. As there are some "
                  "chances of refund in this timeline.")
CONSENT_TEXT = ("By selecting this option, I provide my consent to be contacted over phone in case any further "
                "information is required.")
DECLARATION = "I hereby declare that the above furnished details are true to the best of my knowledge."
TEST_STATION_QUERY = "Bikaner"


def _txt(s):
    return re.sub(r"\s+", " ", html.unescape(s or "").replace("\u00a0", " ")).strip()


def _squash(s):
    return re.sub(r"\s+", "", html.unescape(s or "").replace("\u00a0", " "))


def _size(dev):
    m = re.search(r"(\d+)x(\d+)", dev.sh("wm", "size"))
    return (int(m.group(1)), int(m.group(2))) if m else (1080, 2226)


# ------------------------------------------------------------------------------------------- navigation
def _to_more(dev):
    if any(a in dev.focus() for a in p3.LOGGED_OUT_ACTIVITIES):
        p3.ensure_logged_in(dev, dev.emit, timeout=90)
    for _ in range(6):
        foc = dev.focus()
        if p3.PKG not in foc:
            dev.launch(); time.sleep(3); continue
        if "BottomNavigationBarActivity" in foc:
            break
        x = dev.dump()
        if _find(x, rid="alertMessage"):
            _tap_rid(dev, "cancel", x) or _tap_rid(dev, "okay", x) or dev.back()
        else:
            dev.back()
        time.sleep(1.2)
    p3.go_tab(dev, "more"); time.sleep(1.2)
    return "BottomNavigationBarActivity" in dev.focus()


def _open_more_item(dev, label, activity, timeout=10):
    if not _to_more(dev):
        return False
    w, h = _size(dev)
    for _ in range(3):
        n = next((x for x in _nodes(dev.dump()) if x["id"] == "menu_name" and x["text"].strip() == label), None)
        if n and n["cx"]:
            dev.tap(n["cx"], n["cy"])
            return bool(_wait_focus(dev, [activity], timeout))
        dev.sh("input", "swipe", str(w // 2), str(int(h * 0.75)), str(w // 2), str(int(h * 0.35)), "400"); time.sleep(1.2)
    return False


def _wait_text(dev, text, timeout=15):
    end = time.time() + timeout
    while time.time() < end:
        x = dev.dump()
        if _find(x, text=text):
            return x
        time.sleep(1)
    return ""


def _back_to_app(dev, tries=4):
    for _ in range(tries):
        if p3.PKG in dev.focus():
            return True
        dev.back(); time.sleep(1.2)
    return p3.PKG in dev.focus()


# ------------------------------------------------------------------------------------------- Contact Us
def _open_contact(dev):
    if not _open_more_item(dev, "Contact Us", "WebViewActivity"):
        return ""
    return _wait_text(dev, "Our location", 15)


def check_contact(tid, dev):
    x = _open_contact(dev)
    if not x:
        return ("BLOCKED", "Could not open More > Contact Us, or its page did not load.")

    if tid == "CU-001":
        dev.capture_evidence()
        want = {"header Contact Us": _find(x, text="Contact Us"),
                "logo": next((n for n in _nodes(x) if "logo" in n["desc"].lower()), None),
                "Send an email": _find(x, text="Send an email"), "Call us": _find(x, text="Call us"),
                "Our location": _find(x, text="Our location")}
        missing = [k for k, v in want.items() if not v]
        if missing:
            return ("FAILED", f"Contact Us is missing: {', '.join(missing)}.")
        return ("PASSED", "Contact Us shows the logo, Send an email, Call us and Our location with the address.")

    if tid == "CU-004":
        nodes = _nodes(x)
        i = next((k for k, n in enumerate(nodes) if n["text"].strip() == "Our location"), None)
        addr = next((_txt(n["text"]) for n in nodes[i + 1:] if n["text"].strip()), "") if i is not None else ""
        dev.capture_evidence()
        if not addr:
            return ("FAILED", "No address text below Our location.")
        if addr == CONTACT_ADDRESS:
            return ("PASSED", f"Address matches exactly: {addr}")
        if addr.lower() == CONTACT_ADDRESS.lower():
            return ("PASSED", f"Address matches (letter case differs only): {addr}")
        return ("FAILED", f"Address differs. Shown: '{addr}'. Expected: '{CONTACT_ADDRESS}'.")

    if tid in ("CU-002", "CU-005"):
        btn = _find(x, text="Send an email")
        dev.tap(btn["cx"], btn["cy"]); time.sleep(3)
        foc = dev.focus()
        chooser = "intentresolver" in foc or "ResolverActivity" in foc or "ChooserActivity" in foc
        if tid == "CU-005":
            if not chooser:
                _back_to_app(dev)
                return ("BLOCKED", f"No app chooser opened (screen: {foc.split('/')[-1]}); a default mail app is set.")
            dev.capture_evidence()
            apps = [n["text"] for n in _nodes(dev.dump()) if n["id"] == "resolver_item_name"]
            dev.back(); time.sleep(1.5)
            back = "WebViewActivity" in dev.focus() and _find(dev.dump(), text="Send an email")
            if not back:
                _back_to_app(dev)
                return ("FAILED", "Back from the email app chooser did not return to Contact Us.")
            return ("PASSED", f"Send an email opened the app chooser ({', '.join(apps[:4]) or 'apps'}); Back returned to Contact Us.")
        # CU-002: read the recipient in Gmail, then discard the draft
        if chooser:
            g = _find(dev.dump(), text="Gmail")
            if not g:
                dev.back(); time.sleep(1)
                return ("BLOCKED", "Gmail is not offered in the chooser, so the recipient cannot be read.")
            dev.tap(g["cx"], g["cy"]); time.sleep(3)
            once = _find(dev.dump(), text="Just once")
            if once:
                dev.tap(once["cx"], once["cy"]); time.sleep(3)
        if "com.google.android.gm" not in dev.focus():
            _back_to_app(dev)
            return ("BLOCKED", f"Gmail compose did not open (screen: {dev.focus().split('/')[-1]}).")
        x = dev.dump()
        chips = [n["text"].strip() for n in _nodes(x) if n["id"] == "peoplekit_chip" and n["text"].strip()]
        if not chips:
            m = re.search(r"Recipients: ([^,\"']+)", " ".join(n["desc"] for n in _nodes(x)))
            chips = [m.group(1).strip()] if m else []
        dev.capture_evidence()
        _gmail_discard(dev)
        _back_to_app(dev)
        if not chips:
            return ("FAILED", "Gmail compose opened without a recipient in To.")
        if chips[0] != CONTACT_EMAIL:
            return ("FAILED", f"Email To is '{chips[0]}', expected '{CONTACT_EMAIL}'.")
        return ("PASSED", f"Send an email opened the mail app with To: {chips[0]} (draft discarded, nothing sent).")

    if tid == "CU-003":
        btn = _find(x, text="Call us")
        dev.tap(btn["cx"], btn["cy"])
        end, digits = time.time() + 10, ""
        while time.time() < end and not digits:
            time.sleep(1.2)
            if "dialer" in dev.focus():
                d = _find(dev.dump(), rid="digits")
                digits = (d or {}).get("text", "")
        shown = digits
        if digits:
            dev.capture_evidence()
        _back_to_app(dev)
        if not shown:
            return ("FAILED", "Call us did not open the dialer with a number.")
        if re.sub(r"\D", "", shown) != CONTACT_PHONE_DIGITS:
            return ("FAILED", f"Dialer shows '{shown}', expected +91 80-69236278.")
        return ("PASSED", f"Call us opened the dialer with {shown} (+91 80-69236278); no call was placed.")

    if tid == "CU-006":
        b = _find(x, rid="backBtn")
        dev.tap(b["cx"], b["cy"]); time.sleep(1.5)
        if "BottomNavigationBarActivity" in dev.focus() and _find(dev.dump(), text="Contact Us"):
            return ("PASSED", "Back arrow on Contact Us returned to the More menu.")
        return ("FAILED", f"Back arrow did not return to More (screen: {dev.focus().split('/')[-1]}).")
    return ("FAILED", f"No Contact Us check for {tid}.")


def _gmail_discard(dev):
    for _ in range(2):
        x = dev.dump()
        more = next((n for n in _nodes(x) if n["desc"] == "More options"), None)
        if not more:
            return
        dev.tap(more["cx"], more["cy"]); time.sleep(1.2)
        d = _find(dev.dump(), text="Discard")
        if d:
            dev.tap(d["cx"], d["cy"]); time.sleep(1.2)
            ok = _find(dev.dump(), text="Discard") or _find(dev.dump(), text="DISCARD")
            if ok:
                dev.tap(ok["cx"], ok["cy"]); time.sleep(1.2)
            return
        dev.back(); time.sleep(0.8)


# ------------------------------------------------------------------------------------------- FAQ's
try:
    from utils.chargein_faq_content import FAQ_SECTIONS, FAQ_TITLE
except ImportError:  # pragma: no cover
    from chargein_faq_content import FAQ_SECTIONS, FAQ_TITLE

FAQ_SECTION_CHECK = {f"FAQ-{i + 2:03d}": i for i in range(len(FAQ_SECTIONS))}      # FAQ-002 .. FAQ-009
# Spelling / grammar problems found in the review of 2026-12-03 (question, wrong text, correction)
FAQ_KNOWN_ISSUES = [
    ("Are the stations 24*7 available", "Are the stations 24*7 available", "question mark missing; '24x7' used elsewhere"),
    ("How do I find the nearest available Charge_iN EV charging station?", "visible locations pins", "'location pins'"),
    ("How do I add money to my Charge_iN wallet?", "proceed to payment pay", "stray word 'pay'"),
    ("What should I do if a charging station is down or not working?", "We’ll thrive to resolve", "'strive', not 'thrive'"),
    ("How will I receive invoice after a charging session?", "receive invoice", "'receive an invoice'"),
]


def _open_faq(dev):
    if not _open_more_item(dev, "FAQ's", "WebViewActivity"):
        return ""
    return _wait_text(dev, FAQ_TITLE, 15)


def _faq_locate(dev, text, tries=14):
    """Scroll the FAQ page until `text` is fully on screen; returns (node, xml) or (None, xml)."""
    w, h = _size(dev)
    x = ""
    for _ in range(tries):
        x = dev.dump()
        hits = [n for n in _nodes(x) if n["text"].strip() == text]
        vis = [n for n in hits if (b := p3._bounds(n)) and b[3] - b[1] > 20 and h * 0.15 < n["cy"] < h * 0.92]
        if vis:
            return vis[0], x
        below = not hits or all((p3._bounds(n) or (0, 0, 0, h))[1] > h * 0.5 for n in hits)
        if below:
            dev.sh("input", "swipe", str(w // 2), str(int(h * 0.75)), str(w // 2), str(int(h * 0.40)), "450")
        else:
            dev.sh("input", "swipe", str(w // 2), str(int(h * 0.40)), str(w // 2), str(int(h * 0.75)), "450")
        time.sleep(1.0)
    return None, x


def _faq_answer(dev, question):
    """Expand `question`, return the answer text shown (all new text nodes), and collapse it again."""
    q, x = _faq_locate(dev, question)
    if not q:
        return None
    before = {n["text"] for n in _nodes(x) if n["text"]}
    dev.tap(q["cx"], q["cy"]); time.sleep(1.6)
    x2 = dev.dump()
    new = [n["text"] for n in _nodes(x2) if n["text"] and n["text"] not in before]
    q2 = next((n for n in _nodes(x2) if n["text"].strip() == question and n["cy"]), None)
    if q2:
        dev.tap(q2["cx"], q2["cy"]); time.sleep(1.0)
    # list markers ("1.", "•") are separate nodes in the WebView; parents may repeat their children's text
    new = [t for t in new if not re.fullmatch(r"\s*(\d+\.|[•·\-])\s*", html.unescape(t))]
    parts = [t for t in new if not any(t != o and t in o for o in new)]
    return " ".join(_txt(t) for t in parts)


def check_faq(tid, dev):
    x = _open_faq(dev)
    if not x:
        return ("BLOCKED", "Could not open More > FAQ's, or the page did not load.")

    if tid == "FAQ-001":
        dev.capture_evidence()
        texts = []
        for n in _nodes(x):
            t = n["text"].strip()
            if t and (not texts or texts[-1] != t):
                texts.append(t)
        headings = [s for s, _ in FAQ_SECTIONS]
        found = [t for t in texts if t in headings]
        problems = []
        if FAQ_TITLE not in texts:
            problems.append("page title missing")
        if found != headings:
            problems.append(f"sections shown {found}")
        for s, items in FAQ_SECTIONS:
            if s in texts:
                i = texts.index(s)
                nxt = next((k for k in range(i + 1, len(texts)) if texts[k] in headings), len(texts))
                qs = [t for t in texts[i + 1:nxt] if t in {q for q, _ in items}]
                if len(qs) != len(items):
                    problems.append(f"{s} has {len(qs)} questions, expected {len(items)}")
        if problems:
            return ("FAILED", "FAQ structure: " + "; ".join(problems) + ".")
        return ("PASSED", "FAQ shows 8 sections in order: " + ", ".join(f"{s.rstrip(':')} {len(i)}" for s, i in FAQ_SECTIONS) + ".")

    if tid in FAQ_SECTION_CHECK:
        section, items = FAQ_SECTIONS[FAQ_SECTION_CHECK[tid]]
        diffs, ok = [], 0
        for q, expected in items:
            got = _faq_answer(dev, q)
            if got is None:
                diffs.append(f"'{q[:40]}' not found")
            elif _squash(got) != _squash(expected):
                diffs.append(f"'{q[:40]}' answer differs: shown '{got[:90]}'")
            else:
                ok += 1
        dev.capture_evidence()
        if diffs:
            return ("FAILED", f"{section.rstrip(':')}: {ok}/{len(items)} answers match; " + " | ".join(diffs[:3]))
        return ("PASSED", f"{section.rstrip(':')}: all {len(items)} questions open and every answer matches the reviewed text.")

    if tid == "FAQ-010":
        found = []
        for q, bad, fix in FAQ_KNOWN_ISSUES:
            if bad in q:                                   # error in the question text itself
                present = _faq_locate(dev, q, tries=10)[0] is not None
            else:                                          # error in the answer
                present = bad in (_faq_answer(dev, q) or "")
            if present:
                found.append(f"'{bad}' ({fix})")
        dev.capture_evidence()
        if found:
            return ("FAILED", f"{len(found)} FAQ text errors still present: " + "; ".join(found) + ".")
        return ("PASSED", "None of the reviewed FAQ spelling or grammar errors is present any more.")
    return ("FAILED", f"No FAQ check for {tid}.")


# ------------------------------------------------------------------------------------------- Complaint or Grievance
def _open_complaint(dev):
    if not _open_more_item(dev, "Complaint or Grievance", "ComplainHomeActivity"):
        return ""
    end = time.time() + 12
    while time.time() < end:
        x = dev.dump()
        if _find(x, rid="assigne_to_txt_val") or _find(x, rid="no_open_complain_found") or \
                _find(x, text="No open complaint found") or _find(x, rid="create_ticket_txt"):
            time.sleep(1)
            return dev.dump()
        time.sleep(1)
    return dev.dump()


def _tickets(x):
    ns = _nodes(x)
    out = []
    for i, n in enumerate(ns):
        if n["id"] == "assigne_to_txt_val" and n["text"].strip():
            block = ns[i:i + 12]
            get = lambda rid: next((m for m in block if m["id"] == rid), {})
            out.append({"id": n["text"].strip(), "remark": get("issue_commnet_txt_val").get("text", ""),
                        "date": get("reported_date_txt_val").get("text", ""),
                        "open": next((m for m in ns[max(0, i - 4):i + 4] if m["id"] == "forward_img"), None)})
    return out


def _tab(dev, name):
    t = next((n for n in _nodes(dev.dump()) if n["desc"] == name or n["text"] == name), None)
    if t and t["cx"]:
        dev.tap(t["cx"], t["cy"]); time.sleep(2)
    return dev.dump()


def check_complaint(tid, dev):
    x = _open_complaint(dev)
    if "ComplainHomeActivity" not in dev.focus():
        return ("BLOCKED", "Could not open More > Complaint or Grievance.")

    if tid == "CG-001":
        dev.capture_evidence()
        want = {"header Complaint": _find(x, rid="header_txt") if (_find(x, rid="header_txt") or {}).get("text") == "Complaint" else None,
                "Open tab": _find(x, text="Open"), "Closed tab": _find(x, text="Closed"),
                "Create a ticket": _find(x, rid="create_ticket_txt")}
        missing = [k for k, v in want.items() if not v]
        if missing:
            return ("FAILED", f"Complaint screen is missing: {', '.join(missing)}.")
        return ("PASSED", "Complaint screen shows the Open and Closed tabs and the Create a ticket button.")

    if tid == "CG-002":
        x = _tab(dev, "Open")
        dev.capture_evidence()
        tk = _tickets(x)
        if not tk:
            empty = next((n["text"] for n in _nodes(x) if "no open" in n["text"].lower()), "")
            return ("PASSED", f"Open tab shows the empty message '{empty}'.") if empty else \
                ("FAILED", "Open tab shows neither tickets nor an empty message.")
        bad = [t["id"] for t in tk if not (t["id"].isdigit() and re.match(r"\d\d/\d\d/\d{4} \d\d:\d\d:\d\d", t["date"]))]
        if bad:
            return ("FAILED", f"Open tickets with a bad id or date: {', '.join(bad)}.")
        return ("PASSED", f"Open tab lists {len(tk)} ticket(s) on screen, e.g. #{tk[0]['id']} '{tk[0]['remark'][:30]}' {tk[0]['date']}.")

    if tid == "CG-003":
        x = _tab(dev, "Closed")
        dev.capture_evidence()
        tk = _tickets(x)
        empty = _find(x, rid="no_close_complain_found")
        _tab(dev, "Open")
        if tk:
            return ("PASSED", f"Closed tab lists {len(tk)} closed ticket(s), e.g. #{tk[0]['id']}.")
        if empty:
            return ("PASSED", f"Closed tab shows '{empty['text']}'.")
        return ("FAILED", "Closed tab shows neither tickets nor the empty message.")

    if tid == "CG-004":
        tk = [t for t in _tickets(_tab(dev, "Open")) if t["open"]]
        if not tk:
            return ("BLOCKED", "No open ticket to open.")
        t = tk[0]
        dev.tap(t["open"]["cx"], t["open"]["cy"])
        _wait_text(dev, "Complaint Detail", 10)
        time.sleep(1)
        x = dev.dump()
        dev.capture_evidence()
        iid = (_find(x, rid="history_issue_id_val") or {}).get("text", "")
        status = (_find(x, rid="issue_status_txt_val") or {}).get("text", "")
        parts = {k: _find(x, text=k) for k in ("Charging Station", "Description", "Attachment", "History")}
        dev.back(); time.sleep(1.5)
        miss = [k for k, v in parts.items() if not v]
        if iid != t["id"]:
            return ("FAILED", f"Detail shows Issue ID '{iid}', the list card was #{t['id']}.")
        if miss:
            return ("FAILED", f"Complaint Detail is missing: {', '.join(miss)}.")
        return ("PASSED", f"Ticket #{iid} opened Complaint Detail: status {status}, station, description, attachment, history.")

    if tid in ("CG-005", "CG-006"):
        before = [t["id"] for t in _tickets(_tab(dev, "Open"))]
        _tap_rid(dev, "create_ticket_txt")
        if not _wait_focus(dev, ["CreateComplainActivity"], 8):
            return ("FAILED", "Create a ticket did not open the Raise A Complaint form.")
        x = dev.dump()
        dev.capture_evidence()
        title = (_find(x, rid="header_txt") or {}).get("text", "")
        if tid == "CG-005":
            dev.back(); time.sleep(1.5)
            if title != "Raise A Complaint" or not _find(x, rid="submit_btn"):
                return ("FAILED", f"Create a ticket opened '{title}' without the expected form.")
            return ("PASSED", "Create a ticket opened the Raise A Complaint form with its Submit button.")
        dev.back(); time.sleep(2)
        x = dev.dump()
        after = [t["id"] for t in _tickets(x)]
        if "ComplainHomeActivity" not in dev.focus():
            return ("FAILED", f"Back from Raise A Complaint went to {dev.focus().split('/')[-1]}.")
        if after[:1] != before[:1]:
            return ("FAILED", f"Back from the empty form changed the Open list (first ticket {before[:1]} -> {after[:1]}).")
        return ("PASSED", "Back from Raise A Complaint returned to the Complaint list; no ticket was created.")

    if tid == "CG-007":
        _tap_rid(dev, "backBtn"); time.sleep(1.5)
        if "BottomNavigationBarActivity" in dev.focus() and _find(dev.dump(), text="Complaint or Grievance"):
            return ("PASSED", "Back arrow on Complaint returned to the More menu.")
        return ("FAILED", f"Back arrow did not return to More (screen: {dev.focus().split('/')[-1]}).")
    return ("FAILED", f"No Complaint check for {tid}.")


# ------------------------------------------------------------------------------------------- Support Ticket
def _open_form(dev):
    _open_complaint(dev)
    if "ComplainHomeActivity" not in dev.focus():
        return ""
    _tap_rid(dev, "create_ticket_txt")
    if not _wait_focus(dev, ["CreateComplainActivity"], 8):
        return ""
    time.sleep(1)
    return dev.dump()


def _options(dev, rid):
    for _ in range(3):                    # the first tap right after the form opens is sometimes ignored
        sp = _find(dev.dump(), rid=rid)
        if not (sp and sp["cx"]):
            return []
        dev.tap(sp["cx"], sp["cy"])
        if _wait_focus(dev, ["PopupWindow"], 4):
            time.sleep(0.7)
            return [n for n in _nodes(dev.dump()) if n["id"] == "text1" and n["text"].strip()]
        time.sleep(1)
    return []


def _choose(dev, rid, text, nth=0):
    """Pick option `text` (nth occurrence) from a spinner. Returns the notice text it raised ('' if none) or None."""
    opts = [n for n in _options(dev, rid) if n["text"].strip() == text]
    if len(opts) <= nth:
        dev.back(); time.sleep(0.8)
        return None
    dev.tap(opts[nth]["cx"], opts[nth]["cy"]); time.sleep(1.5)
    x = dev.dump()
    a = _find(x, rid="alertMessage")
    if a:
        _tap_rid(dev, "okay", x); time.sleep(1)
        return a["text"]
    return ""


def _option_texts(dev, rid):
    names = [n["text"].strip() for n in _options(dev, rid)]
    dev.back(); time.sleep(0.8)
    return [t for t in names if not t.startswith("Select")]


def _submit_toasts(dev):
    b = _find(dev.dump(), rid="submit_btn")
    return [re.sub(r",\s*Charge_iN$", "", t) for t in
            dev.toasts(lambda: (dev.tap(b["cx"], b["cy"]), time.sleep(0.6), dev.capture_evidence()), wait=2.5)]


def _attach(dev, path_on_phone):
    """Attach Doc > Upload Image > Photo(s) and pick the newest photo (the test image pushed just before)."""
    for step in ("attach_doc_constraintLL", "Upload Image", "Photo(s)"):
        n = _find(dev.dump(), rid=step) or _find(dev.dump(), text=step)
        if not n:
            return f"'{step}' not found"
        dev.tap(n["cx"], n["cy"]); time.sleep(2.5)
    first = next((n for n in _nodes(dev.dump()) if n["desc"].startswith("Photo taken on")), None)
    if not first:
        _back_to_app(dev)
        return "photo picker shows no photo"
    dev.tap(first["cx"], first["cy"]); time.sleep(1.2)
    done = _find(dev.dump(), text="Done")
    if done:
        dev.tap(done["cx"], done["cy"]); time.sleep(2.5)
    return ""


def _push_file(dev, name, data, folder="Pictures"):
    import tempfile
    local = os.path.join(tempfile.gettempdir(), name)
    with open(local, "wb") as f:
        f.write(data)
    remote = f"/sdcard/{folder}/{name}"
    subprocess.run(["adb", "-s", dev.serial, "push", local, remote], capture_output=True, timeout=60)
    dev.sh("am", "broadcast", "-a", "android.intent.action.MEDIA_SCANNER_SCAN_FILE", "-d", f"file://{remote}")
    os.remove(local)
    time.sleep(2.5)
    return remote


def _remove_file(dev, remote):
    dev.sh("rm", "-f", remote)
    dev.sh("am", "broadcast", "-a", "android.intent.action.MEDIA_SCANNER_SCAN_FILE", "-d", f"file://{remote}")


def _png(w=600, h=400):
    import io
    from PIL import Image, ImageDraw
    im = Image.new("RGB", (w, h), (30, 90, 160))
    ImageDraw.Draw(im).text((30, h // 2), "Charge_IN automation test image", fill="white")
    b = io.BytesIO(); im.save(b, "PNG")
    return b.getvalue()


def check_ticket(tid, dev):
    x = _open_form(dev)
    if not x:
        return ("BLOCKED", "Could not open Complaint or Grievance > Create a ticket.")
    try:
        return _check_ticket_inner(tid, dev, x)
    finally:
        _leave_form(dev)


def _leave_form(dev):
    _tap_rid(dev, "kyc_delete_img")
    for _ in range(4):
        foc = dev.focus()
        if "CreateComplainActivity" not in foc and p3.PKG in foc:
            break
        x = dev.dump()
        if _find(x, rid="alertMessage"):
            _tap_rid(dev, "cancel", x) or _tap_rid(dev, "okay", x)
        else:
            dev.back()
        time.sleep(1.2)


def _check_ticket_inner(tid, dev, x):
    if tid == "ST-001":
        dev.capture_evidence()
        hint = lambda rid: (_find(x, rid=rid) or {}).get("text", "")
        texts = [n["text"] for n in _nodes(x) if n["id"] == "text1"]
        want = {"title Raise A Complaint": hint("header_txt") == "Raise A Complaint",
                "Select Category Type": "Select Category Type" in texts, "Select Category": "Select Category" in texts,
                "Select Sub Category": "Select Sub Category" in texts,
                "Charging Station field": hint("autoCompleteFilterByName") == "Enter Charging Station Name",
                "remarks": hint("remark_edit_txt") == "Enter remarks", "Attach Doc": hint("doc_name") == "Attach Doc",
                "Authorised to call": bool(_find(x, rid="authorised_call")),
                "declaration": _txt(hint("here_by_decleration")) == DECLARATION, "Submit": hint("submit_btn") == "Submit"}
        missing = [k for k, v in want.items() if not v]
        if missing:
            return ("FAILED", f"Raise A Complaint form is missing or differs: {', '.join(missing)}.")
        return ("PASSED", "Form shows Category Type, Category, Sub Category, station, remarks, Attach Doc, both checkboxes, Submit.")

    if tid == "ST-002":
        got = _option_texts(dev, "ticket_type_spinner")
        dev.capture_evidence()
        if got != CATEGORY_TYPES:
            return ("FAILED", f"Category Type options are {got}, expected {CATEGORY_TYPES}.")
        return ("PASSED", "Category Type offers Complaint, Inquiry and Request.")

    if tid == "ST-003":
        diffs, seen = [], {}
        for t in CATEGORY_TYPES:
            _choose(dev, "ticket_type_spinner", t)
            seen[t] = _option_texts(dev, "category_spinner")
            if seen[t] != CATEGORIES[t]:
                diffs.append(f"{t}: {seen[t]}")
        dev.capture_evidence()
        if diffs:
            return ("FAILED", "Category list changed: " + "; ".join(diffs))
        return ("PASSED", "Category follows Category Type: " + "; ".join(f"{t} {len(v)}" for t, v in seen.items()) + ".")

    if tid == "ST-004":
        diffs, done = [], []
        if _choose(dev, "ticket_type_spinner", "Inquiry") is None:
            return ("BLOCKED", "Could not choose Category Type Inquiry.")
        for cat in ("App usage", "Charger", "Others", "Charging", "Payments"):
            if _choose(dev, "category_spinner", cat) is None:
                diffs.append(f"{cat} not offered"); continue
            got = _option_texts(dev, "sub_category_spinner")
            if got != SUB_CATEGORIES[cat]:
                diffs.append(f"{cat}: {got}")
            done.append(f"{cat} {len(got)}")
        dev.capture_evidence()
        if diffs:
            return ("FAILED", "Sub Category list changed: " + "; ".join(diffs))
        return ("PASSED", "Sub Category follows Category: " + ", ".join(done) + ".")

    if tid == "ST-005":
        _choose(dev, "ticket_type_spinner", "Inquiry")
        notice = _choose(dev, "category_spinner", "Payments")
        dev.capture_evidence()
        if not notice:
            return ("FAILED", "Choosing the Payments category showed no notice.")
        if _txt(notice) != PAYMENT_NOTICE:
            return ("FAILED", f"Payments notice text changed: '{notice}'.")
        return ("PASSED", f"Payments shows the notice '{notice[:70]}...' and OK closes it.")

    if tid == "ST-006":
        problems = []
        for t in CATEGORY_TYPES:
            _choose(dev, "ticket_type_spinner", t)
            cats = _option_texts(dev, "category_spinner")
            dup = sorted({c for c in cats if cats.count(c) > 1})
            if dup:
                problems.append(f"{t} lists {', '.join(dup)} twice")
            for c in sorted(set(cats)):
                if _choose(dev, "category_spinner", c) is None:
                    continue
                if not _option_texts(dev, "sub_category_spinner"):
                    problems.append(f"{t} > {c} has no sub category")
        dev.capture_evidence()
        if problems:
            return ("FAILED", "Dropdown data problems: " + "; ".join(problems) + ".")
        return ("PASSED", "No duplicate categories, and every category has at least one sub category.")

    if tid == "ST-007":
        fld = _find(x, rid="autoCompleteFilterByName")
        p3._type_into(dev, fld, TEST_STATION_QUERY)
        time.sleep(2.5)
        fld = _find(dev.dump(), rid="autoCompleteFilterByName")
        b = p3._bounds(fld)
        dev.tap(fld["cx"], b[3] + 110); time.sleep(1.5)
        val = (_find(dev.dump(), rid="autoCompleteFilterByName") or {}).get("text", "")
        dev.capture_evidence()
        if val.strip() == TEST_STATION_QUERY or not val.lower().startswith(TEST_STATION_QUERY.lower()):
            return ("FAILED", f"Typing '{TEST_STATION_QUERY}' offered no station suggestion to pick (field: '{val}').")
        return ("PASSED", f"Typing '{TEST_STATION_QUERY}' suggested a registered station; picked '{val}'.")

    if tid in ("ST-008", "ST-009", "ST-010", "ST-011", "ST-012"):
        steps = []
        if tid in ("ST-009", "ST-010", "ST-011", "ST-012"):
            _choose(dev, "ticket_type_spinner", "Complaint"); steps.append("type")
        if tid in ("ST-010", "ST-011", "ST-012"):
            _choose(dev, "category_spinner", "App usage"); steps.append("category")
        if tid in ("ST-011", "ST-012"):
            _choose(dev, "sub_category_spinner", "Scan QR code"); steps.append("sub category")
        if tid == "ST-012":
            p3._type_into(dev, _find(dev.dump(), rid="remark_edit_txt"), "Automation check, please ignore")
            steps.append("remarks")
        expect = {"ST-008": "category type", "ST-009": "select category", "ST-010": "select sub category",
                  "ST-011": "enter details", "ST-012": "declaration"}[tid]
        toasts = _submit_toasts(dev)
        still = "CreateComplainActivity" in dev.focus()
        filled = ", ".join(steps) or "nothing"
        if not still:
            return ("FAILED", f"Submit with {filled} filled left the form.")
        if any(expect in t.lower() for t in toasts):
            return ("PASSED", f"Submit with {filled} filled was blocked: '{toasts[0]}'.")
        return ("FAILED", f"Submit with {filled} filled showed {toasts or 'no message'}; expected a message about {expect}.")

    if tid == "ST-013":
        cb = _find(x, rid="authorised_call")
        dev.tap(cb["cx"], cb["cy"]); time.sleep(1.2)
        y = dev.dump()
        msg = (_find(y, rid="alertMessage") or {}).get("text", "")
        dev.capture_evidence()
        _tap_rid(dev, "cancel", y); time.sleep(1)
        after_no = (_find(dev.dump(), rid="authorised_call") or {}).get("checked")
        cb = _find(dev.dump(), rid="authorised_call")
        dev.tap(cb["cx"], cb["cy"]); time.sleep(1.2)
        _tap_rid(dev, "okay"); time.sleep(1)
        after_yes = (_find(dev.dump(), rid="authorised_call") or {}).get("checked")
        if _txt(msg) != CONSENT_TEXT:
            return ("FAILED", f"Authorised to call consent text: '{msg or 'none'}'.")
        if after_no != "false" or after_yes != "true":
            return ("FAILED", f"Consent NO left the box {after_no}, YES left it {after_yes}.")
        return ("PASSED", "Authorised to call asks for phone consent; NO keeps it unticked, YES ticks it.")

    if tid == "ST-014":
        remote = _push_file(dev, f"cia_test_{int(time.time())}.png", _png())
        try:
            n = _find(dev.dump(), rid="attach_doc_constraintLL")
            dev.tap(n["cx"], n["cy"]); time.sleep(1.5)
            menu1 = [m["text"] for m in _nodes(dev.dump()) if m["id"] in ("firstText", "SecondText")]
            _tap_rid(dev, "cancel"); time.sleep(1)
            err = _attach(dev, remote)
            y = dev.dump()
            label = (_find(y, rid="doc_name") or {}).get("text", "")
            has_del = bool(_find(y, rid="kyc_delete_img"))
            dev.capture_evidence()
            _tap_rid(dev, "kyc_delete_img"); time.sleep(1.2)
            reset = (_find(dev.dump(), rid="doc_name") or {}).get("text", "")
        finally:
            _remove_file(dev, remote)
        if menu1 != ["Upload Image", "Upload Document"]:
            return ("FAILED", f"Attach Doc options are {menu1}.")
        if err or label == "Attach Doc" or not has_del:
            return ("FAILED", f"Image was not attached ({err or 'label ' + repr(label)}).")
        if reset != "Attach Doc":
            return ("FAILED", f"Removing the image left the label '{reset}'.")
        note = " (label reads 'file_uploaded', not the file name)" if label == "file_uploaded" else ""
        return ("PASSED", f"Test image attached via Upload Image > Photo(s), then removed{note}.")

    if tid == "ST-015":
        name = f"cia_test_doc_{int(time.time())}.pdf"
        data = b"%PDF-1.4\n%" + os.urandom(6 * 1024 * 1024) + b"\n%%EOF\n"
        remote = _push_file(dev, name, data, folder="Download")
        try:
            for step in ("attach_doc_constraintLL", "Upload Document"):
                n = _find(dev.dump(), rid=step) or _find(dev.dump(), text=step)
                dev.tap(n["cx"], n["cy"]); time.sleep(3)
            hit = _find(dev.dump(), text=name)
            if not hit:
                _back_to_app(dev)
                return ("BLOCKED", "The 6 MB test PDF is not listed in the document picker.")
            toasts = dev.toasts(lambda: dev.tap(hit["cx"], hit["cy"]), wait=4)
            time.sleep(1)
            label = (_find(dev.dump(), rid="doc_name") or {}).get("text", "")
            dev.capture_evidence()
        finally:
            _remove_file(dev, remote)
        if label == "Attach Doc" and toasts:
            return ("PASSED", f"A 6 MB PDF was refused: '{toasts[0]}'.")
        if label == "Attach Doc":
            return ("PASSED", "A 6 MB PDF was not attached.")
        return ("FAILED", f"A 6 MB PDF was accepted (label '{label}', messages {toasts or 'none'}); the limit is 5 MB.")
    return ("FAILED", f"No Support Ticket check for {tid}.")


# ------------------------------------------------------------------------------------------- Edit / Delete Profile
# EditUserProfileDetailsActivity (More > pencil icon user_edit_txt). View mode: name_edtxt, mobile_edtxt,
# address_edtxt, zip_code_edtxt disabled; State / City spinners (text1); gstin_disclaimber_txt; buttons
# delete_profile "Delete Profile" and update_profile "Edit Profile". Edit mode: Name, Address, PIN Code, State,
# City enabled (Mobile stays disabled); the buttons become "Cancel" / "Submit".
# Errors (popups next to the field, read from accessibility events): "Name should be between 2 to 45 alphabets",
# "Please enter pincode", "Please enter valid pincode"; toasts "Please select city", "Profile updated successfully".
# The Name field drops digits and symbols; PIN Code accepts digits only. Delete Profile -> alertMessage
# "Are you sure you want to delete your profile?" CANCEL / OK. OK is never tapped (it deletes the shared account,
# and staging does not let a deleted number register again).
# Typing uses io.appium.settings/.EmptyIME (no keyboard): SwiftKey autocorrects even raw key events.
# Every check that can save restores the snapshot of the profile it took before starting.
PROFILE_CHECKS = {f"EP-{i:03d}" for i in range(1, 16)} | {f"DP-{i:03d}" for i in range(1, 4)}
# Collected only after a full verification run (EP-009..EP-015 and DP-001..DP-003 were interrupted on 2026-12-03)
PROFILE_READY = False
# Delete Profile OK / deleted-user login: reported as Skipped (OK deletes the shared account permanently on staging)
PROFILE_SKIPPED = {
    "DP-004": "Not automated: OK deletes the shared test account, and staging does not let a deleted number register again.",
    "DP-005": "Not automated: needs a deleted account; deleting the shared test account cannot be undone on staging.",
}
if PROFILE_READY:
    SUPPORT_CHECKS |= PROFILE_CHECKS
NAME_ERROR = "Name should be between 2 to 45 alphabets"
GSTIN_NOTE = "Customers who wish to share their GSTIN details, please contact customer support."
DELETE_CONFIRM = "Are you sure you want to delete your profile?"
_PLAIN_IME = "io.appium.settings/.EmptyIME"


class _PlainKeyboard:
    """Switch to the Appium EmptyIME while typing, then back to the user's keyboard."""
    def __init__(self, dev):
        self.dev, self.prev = dev, ""

    def __enter__(self):
        self.prev = self.dev.sh("settings", "get", "secure", "default_input_method").strip()
        if _PLAIN_IME in self.dev.sh("ime", "list", "-s", "-a"):
            self.dev.sh("ime", "enable", _PLAIN_IME)
            self.dev.sh("ime", "set", _PLAIN_IME)
        return self

    def __exit__(self, *exc):
        if self.prev and self.prev != _PLAIN_IME:
            self.dev.sh("ime", "set", self.prev)


def _open_profile(dev):
    if not _to_more(dev):
        return ""
    _tap_rid(dev, "user_edit_txt")
    if not _wait_focus(dev, ["EditUserProfileDetailsActivity"], 8):
        return ""
    time.sleep(1.5)
    return dev.dump()


def _profile_values(x):
    v = {k: (_find(x, rid=k) or {}).get("text", "") for k in ("name_edtxt", "mobile_edtxt", "address_edtxt", "zip_code_edtxt")}
    spins = [n["text"] for n in _nodes(x) if n["id"] == "text1"]
    v["state"], v["city"] = (spins + ["", ""])[:2]
    return v


def _edit_mode(dev):
    x = dev.dump()
    if (_find(x, rid="update_profile") or {}).get("text") == "Edit Profile":
        _tap_rid(dev, "update_profile", x); time.sleep(1.2)
    return dev.dump()


_HINTS = {"name_edtxt": "Enter Name", "zip_code_edtxt": "PIN Code*", "address_edtxt": "Address"}


def _set_field(dev, rid, value):
    n = _find(dev.dump(), rid=rid)
    if not n:
        return ""
    dev.tap(n["cx"], n["cy"]); time.sleep(0.3)
    for _ in range(5):
        dev.sh("input", "keyevent", "123")
        dev.sh("input", "keyevent", *(["67"] * 60))
        cur = (_find(dev.dump(), rid=rid) or {}).get("text", "")
        if not cur or cur == _HINTS.get(rid) or cur.startswith("Enter"):
            break
    if value:
        dev.text(value)
    dev.sh("input", "keyevent", "111"); time.sleep(0.4)
    return (_find(dev.dump(), rid=rid) or {}).get("text", "")


def _profile_submit(dev):
    """Tap Submit; return (toasts, field errors)."""
    b = _find(dev.dump(), rid="update_profile")
    lines = dev.events(lambda: (dev.tap(b["cx"], b["cy"]), time.sleep(0.5), dev.capture_evidence()), wait=3)
    toasts = [re.sub(r",\s*Charge_iN$", "", t) for l in lines for t in re.findall(r"Toast; Text: \[(.*?)\];", l)]
    errors = [t for l in lines for t in re.findall(r"ClassName: android\.widget\.FrameLayout; Text: \[([^\]]+)\]", l)]
    return toasts, errors


def _reopen_profile(dev):
    if (_find(dev.dump(), rid="update_profile") or {}).get("text") == "Submit":
        _tap_rid(dev, "delete_profile"); time.sleep(1)                 # Cancel
    dev.back(); time.sleep(1.5)
    return _open_profile(dev)


def _pick_spinner(dev, index, text):
    sp = [n for n in _nodes(dev.dump()) if n["id"] == "text1"]
    if len(sp) <= index:
        return False
    dev.tap(sp[index]["cx"], sp[index]["cy"])
    if not _wait_focus(dev, ["PopupWindow"], 4):
        return False
    time.sleep(0.7)
    w, h = _size(dev)
    for _ in range(12):
        opt = next((n for n in _nodes(dev.dump()) if n["id"] == "text1" and n["text"].strip() == text), None)
        if opt:
            dev.tap(opt["cx"], opt["cy"]); time.sleep(1.5)
            return True
        dev.sh("input", "swipe", str(w // 2), str(int(h * 0.7)), str(w // 2), str(int(h * 0.4)), "300"); time.sleep(0.8)
    dev.back(); time.sleep(0.8)
    return False


def _profile_restore(dev, snap):
    """Put back name / address / PIN / state / city if a check changed the saved profile. Returns a note."""
    x = _reopen_profile(dev)
    now = _profile_values(x)
    diff = [k for k in ("name_edtxt", "address_edtxt", "zip_code_edtxt", "state", "city") if now.get(k) != snap.get(k)]
    if not diff:
        return ""
    _edit_mode(dev)
    for k in ("name_edtxt", "address_edtxt", "zip_code_edtxt"):
        if k in diff:
            _set_field(dev, k, snap[k])
    if "state" in diff or "city" in diff:
        _pick_spinner(dev, 0, snap["state"]); _pick_spinner(dev, 1, snap["city"])
    _profile_submit(dev)
    after = _profile_values(_reopen_profile(dev))
    left = [k for k in diff if after.get(k) != snap.get(k)]
    return f"restore failed for {', '.join(left)}" if left else f"restored {', '.join(diff)}"


def check_profile(tid, dev):
    x = _open_profile(dev)
    if not x:
        return ("BLOCKED", "Could not open the profile (More > edit icon).")
    snap = _profile_values(x)
    with _PlainKeyboard(dev):
        try:
            status, msg = _check_profile_inner(tid, dev, x, snap)
        finally:
            note = _profile_restore(dev, snap) if tid.startswith("EP-") else ""
    if note.startswith("restore failed"):
        return ("FAILED", f"{msg} Profile {note}.")
    return (status, msg + (f" ({note})" if note else ""))


def _check_profile_inner(tid, dev, x, snap):
    en = lambda xml, rid: (_find(xml, rid=rid) or {}).get("enabled") == "true"
    btn = lambda xml, rid: (_find(xml, rid=rid) or {}).get("text", "")

    if tid == "EP-001":
        dev.capture_evidence()
        locked = [k for k in ("name_edtxt", "mobile_edtxt", "address_edtxt", "zip_code_edtxt") if not en(x, k)]
        problems = []
        if len(locked) != 4:
            problems.append("some fields are editable before Edit Profile")
        if not snap["name_edtxt"] or not snap["mobile_edtxt"]:
            problems.append("name or mobile is empty")
        if _txt(btn(x, "gstin_disclaimber_txt")) != GSTIN_NOTE:
            problems.append("GSTIN note missing or changed")
        if btn(x, "delete_profile") != "Delete Profile" or btn(x, "update_profile") != "Edit Profile":
            problems.append("buttons are not Delete Profile / Edit Profile")
        if problems:
            return ("FAILED", "Profile view: " + "; ".join(problems) + ".")
        return ("PASSED", f"Profile shows {snap['name_edtxt']}, {snap['mobile_edtxt']}, {snap['state']}/{snap['city']}, "
                          f"PIN {snap['zip_code_edtxt']}, read-only, with Delete Profile and Edit Profile.")

    if tid == "EP-002":
        y = _edit_mode(dev)
        dev.capture_evidence()
        editable = [k for k in ("name_edtxt", "address_edtxt", "zip_code_edtxt") if en(y, k)]
        spins = [n for n in _nodes(y) if n["id"] == "text1" and n["enabled"] == "true"]
        problems = []
        if len(editable) != 3 or len(spins) < 2:
            problems.append(f"editable: {editable}, dropdowns {len(spins)}")
        if en(y, "mobile_edtxt"):
            problems.append("Mobile Number can be edited")
        if (btn(y, "delete_profile"), btn(y, "update_profile")) != ("Cancel", "Submit"):
            problems.append(f"buttons are {btn(y, 'delete_profile')} / {btn(y, 'update_profile')}")
        if problems:
            return ("FAILED", "Edit mode: " + "; ".join(problems) + ".")
        return ("PASSED", "Edit Profile enables Name, Address, PIN Code, State, City; Mobile stays locked; Cancel / Submit.")

    if tid in ("EP-003", "EP-004", "EP-006"):
        value = {"EP-003": "", "EP-004": "A", "EP-006": "Abcdefghij" * 4 + "Abcdef"}[tid]
        _edit_mode(dev)
        _set_field(dev, "name_edtxt", value)
        toasts, errors = _profile_submit(dev)
        saved = any("updated successfully" in t.lower() for t in toasts)
        label = {"EP-003": "an empty Name", "EP-004": "a one-letter Name", "EP-006": "a 46-letter Name"}[tid]
        if saved:
            kept = _profile_values(_reopen_profile(dev))["name_edtxt"]
            how = "and saved it" if kept == value else f"but the reopened Name is '{kept}'"
            return ("FAILED", f"Submit with {label} said 'Profile updated successfully' {how}; expected '{NAME_ERROR}'.")
        if any(NAME_ERROR.lower() in e.lower() for e in errors + toasts):
            return ("PASSED", f"Submit with {label} was blocked: '{NAME_ERROR}'.")
        return ("FAILED", f"Submit with {label} showed {errors + toasts or 'no message'}.")

    if tid == "EP-005":
        _edit_mode(dev)
        held = _set_field(dev, "name_edtxt", "Anup123@#")
        dev.capture_evidence()
        if held == "Anup":
            return ("PASSED", "Typing Anup123@# in Name keeps only the letters: Anup (nothing saved).")
        return ("FAILED", f"Typing Anup123@# in Name left '{held}'; digits and symbols should be refused.")

    if tid in ("EP-007", "EP-008", "EP-010"):
        value = {"EP-007": "", "EP-008": "1234", "EP-010": "000000"}[tid]
        want = {"EP-007": "please enter pincode", "EP-008": "valid pincode", "EP-010": "valid pincode"}[tid]
        _edit_mode(dev)
        _set_field(dev, "zip_code_edtxt", value)
        toasts, errors = _profile_submit(dev)
        saved = any("updated successfully" in t.lower() for t in toasts)
        label = {"EP-007": "an empty PIN Code", "EP-008": "the 4-digit PIN Code 1234", "EP-010": "PIN Code 000000"}[tid]
        if saved:
            return ("FAILED", f"Submit with {label} saved the profile; it should be refused.")
        hit = next((m for m in errors + toasts if want in m.lower()), "")
        if hit:
            return ("PASSED", f"Submit with {label} was blocked: '{hit}'.")
        return ("FAILED", f"Submit with {label} showed {errors + toasts or 'no message'}.")

    if tid == "EP-009":
        _edit_mode(dev)
        held = _set_field(dev, "zip_code_edtxt", "ABC12x")
        dev.capture_evidence()
        if held == "12":
            return ("PASSED", "PIN Code accepts digits only: typing ABC12x leaves 12 (nothing saved).")
        return ("FAILED", f"Typing ABC12x in PIN Code left '{held}'; only digits should be accepted.")

    if tid == "EP-011":
        new_addr = "Automation test " + time.strftime("%H%M%S")
        _edit_mode(dev)
        _set_field(dev, "address_edtxt", new_addr)
        toasts, _ = _profile_submit(dev)
        if not any("updated successfully" in t.lower() for t in toasts):
            return ("FAILED", f"Saving a new Address showed {toasts or 'no message'}.")
        shown = _profile_values(_reopen_profile(dev))["address_edtxt"]
        dev.capture_evidence()
        if shown != new_addr:
            return ("FAILED", f"'Profile updated successfully', but the reopened profile shows '{shown}'.")
        return ("PASSED", f"Address '{new_addr}' saved ('Profile updated successfully') and shown after reopening.")

    if tid == "EP-012":
        _edit_mode(dev)
        target = "Punjab" if snap["state"] != "Punjab" else "Rajasthan"
        if not _pick_spinner(dev, 0, target):
            return ("BLOCKED", f"State {target} is not offered.")
        vals = [n["text"] for n in _nodes(dev.dump()) if n["id"] == "text1"]
        sp = [n for n in _nodes(dev.dump()) if n["id"] == "text1"]
        dev.tap(sp[1]["cx"], sp[1]["cy"]); _wait_focus(dev, ["PopupWindow"], 4); time.sleep(0.7)
        cities = [n["text"] for n in _nodes(dev.dump()) if n["id"] == "text1" and not n["text"].startswith("Please")]
        dev.back(); time.sleep(0.8)
        toasts, errors = _profile_submit(dev)
        dev.capture_evidence()
        if vals[1:2] != ["Please select city"]:
            return ("FAILED", f"After choosing {target}, City still shows '{vals[1:2]}'.")
        if snap["city"] in cities:
            return ("FAILED", f"City list for {target} still offers {snap['city']}.")
        if not any("select city" in t.lower() for t in toasts + errors):
            return ("FAILED", f"Submit without a city showed {toasts + errors or 'no message'}.")
        return ("PASSED", f"State {target} clears City and lists {', '.join(cities[:3])}...; Submit asks 'Please select city'.")

    if tid in ("EP-013", "EP-014"):
        _edit_mode(dev)
        _set_field(dev, "name_edtxt", "Cancelled Name")
        _tap_rid(dev, "delete_profile"); time.sleep(1.2)                   # Cancel
        y = dev.dump()
        shown = (_find(y, rid="name_edtxt") or {}).get("text", "")
        dev.capture_evidence()
        if tid == "EP-014":
            if shown == snap["name_edtxt"]:
                return ("PASSED", f"Cancel discarded the edit and shows the saved Name '{shown}' again.")
            return ("FAILED", f"After Cancel the screen still shows '{shown}' instead of the saved '{snap['name_edtxt']}'.")
        saved = _profile_values(_reopen_profile(dev))["name_edtxt"]
        if saved != snap["name_edtxt"]:
            return ("FAILED", f"Cancel saved the edited Name: profile now shows '{saved}'.")
        return ("PASSED", f"Cancel did not save the edit; reopened profile shows '{saved}'.")

    if tid == "EP-015":
        _edit_mode(dev)
        _set_field(dev, "address_edtxt", "Not saved by back")
        _tap_rid(dev, "backBtn"); time.sleep(1.5)
        on_more = "BottomNavigationBarActivity" in dev.focus()
        dev.capture_evidence()
        saved = _profile_values(_open_profile(dev))["address_edtxt"]
        if not on_more:
            return ("FAILED", f"Back arrow went to {dev.focus().split('/')[-1]}, not More.")
        if saved != snap["address_edtxt"]:
            return ("FAILED", f"Back arrow saved the edited Address '{saved}'.")
        return ("PASSED", "Back arrow in edit mode returned to More without saving the edited Address.")

    # ------------------------------------------------------------------- Delete Profile (never confirms)
    if tid == "DP-001":
        view_btn = btn(x, "delete_profile")
        y = _edit_mode(dev)
        edit_btn = btn(y, "delete_profile")
        dev.capture_evidence()
        if view_btn == "Delete Profile" and edit_btn == "Cancel":
            return ("PASSED", "Delete Profile shows in view mode; in edit mode its place is taken by Cancel.")
        return ("FAILED", f"Delete button reads '{view_btn}' in view mode and '{edit_btn}' in edit mode.")

    if tid in ("DP-002", "DP-003"):
        if btn(x, "delete_profile") != "Delete Profile":
            return ("FAILED", "Delete Profile button not shown on the profile.")
        _tap_rid(dev, "delete_profile", x); time.sleep(1.5)
        y = dev.dump()
        alert = (_find(y, rid="alertMessage") or {}).get("text", "")
        buttons = (btn(y, "cancel"), btn(y, "okay"))
        dev.capture_evidence()
        if not _tap_rid(dev, "cancel", y):                                 # never OK
            dev.back()
        time.sleep(1.5)
        if tid == "DP-002":
            if alert != DELETE_CONFIRM or buttons != ("CANCEL", "OK"):
                return ("FAILED", f"Delete confirmation reads '{alert}' with {buttons}.")
            return ("PASSED", f"Delete Profile asks '{alert}' with CANCEL and OK (OK not tapped).")
        still = _profile_values(dev.dump())
        on_profile = "EditUserProfileDetailsActivity" in dev.focus()
        dev.back(); time.sleep(1.5)
        more = dev.dump()
        logged_in = (_find(more, rid="user_mobile_txt") or {}).get("text", "") == snap["mobile_edtxt"]
        if not (on_profile and still["name_edtxt"] == snap["name_edtxt"] and logged_in):
            return ("FAILED", "After CANCEL the profile or login changed.")
        return ("PASSED", f"CANCEL closed the dialog; profile {snap['name_edtxt']} and login {snap['mobile_edtxt']} unchanged.")
    return ("FAILED", f"No profile check for {tid}.")


def check(tid, dev):
    if tid.split("-")[0] in ("EP", "DP"):
        return check_profile(tid, dev)
    if tid.startswith("CU-"):
        return check_contact(tid, dev)
    if tid.startswith("FAQ-"):
        return check_faq(tid, dev)
    if tid.startswith("CG-"):
        return check_complaint(tid, dev)
    if tid.startswith("ST-"):
        return check_ticket(tid, dev)
    return ("FAILED", f"Unknown support check {tid}.")
