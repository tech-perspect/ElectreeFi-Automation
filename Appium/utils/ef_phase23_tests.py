"""
ElectreeFi Phase 2 (CMS web) and Phase 3 (payment gateway) test implementations.
Same contract as ef_phase1_tests: handler(app, ctx) -> PASSED summary | raise StepFailed / Blocked.
"""
import os
import re
import time

from appium.webdriver.common.appiumby import AppiumBy

from utils.ef_android import StepFailed, Blocked
from utils.ef_phase1_tests import D, need, assert_profile_name
from utils.manual_action import ask_tester, ActionFailed, ActionTimeout


# =========================================================================== shared payment helpers
def money(text):
    m = re.search(r"(-?\d[\d,]*\.?\d*)", (text or "").replace("₹", ""))
    if not m:
        raise StepFailed(f"Could not read an amount from '{text}'.")
    return float(m.group(1).replace(",", ""))


def wallet_balance(app):
    app.ensure_logged_in(D["mobile"], D["pin"])
    app.go_home()
    el = app.need_id("wallet_balance_txt", "Home wallet balance", 8)
    return money(el.text)


def tester(ctx, title, steps, timeout=900):
    try:
        return ask_tester(ctx["action_state"], ctx["emit"], ctx["is_running"], title, steps, timeout)
    except ActionTimeout as e:
        raise Blocked(str(e))
    except ActionFailed as e:
        raise StepFailed(str(e))


def start_add_money(app, amount):
    app.tap_id("wallet_constl", "Wallet icon on Home")
    app.tap_text("add (money|amount)|^\\s*add\\s*$|top ?up", "'Add amount' button", 8)
    fields = app.edit_texts()
    if not fields:
        raise StepFailed("Amount field not found.")
    app.type_into(fields[0], str(amount))
    app.hide_keyboard()
    app.tap_text("proceed to pay|proceed|pay now|continue", "'Proceed to Pay'")


def razorpay_checkout(app, ctx, method="net ?banking", bank="bank of baroda"):
    """Razorpay test-mode checkout: Netbanking -> bank -> Success on the mock bank page."""
    rz = app.wait_text("razorpay", 8)
    if rz is not None:
        rz.click()
        time.sleep(1)
        go = app.wait_text("^\\s*(proceed|pay|continue)", 3)
        if go:
            go.click()
    if app.wait_text(method, 25) is None:
        raise StepFailed("Razorpay checkout did not open (no Netbanking option).")
    ctx["artifact"]("razorpay_checkout")
    app.tap_text(method, "Netbanking")
    app.tap_text(bank, f"Bank '{bank}'", 10)
    pay = app.wait_text("^\\s*(pay|pay now|continue|proceed)\\b", 4)
    if pay:
        pay.click()
    succ = app.wait_text("^\\s*success\\s*$", 30)
    if succ is None:
        raise StepFailed("Razorpay mock bank page did not show a 'Success' button.")
    ctx["artifact"]("razorpay_bank_page")
    succ.click()
    time.sleep(5)


# =========================================================================== Phase 2: CMS
def _cms_delete(mobile_key):
    def handler(app, ctx):
        need(mobile_key)
        from config.clients import CLIENTS
        c = CLIENTS[ctx.get("client", "electreefi")]
        url, user, pwd = c["cms_url"], c["cms_user"], c["cms_password"]
        if not (url and user and pwd):
            raise Blocked(f"{c['name']} CMS URL/login/password not set - fill them on the Config page.")
        from utils.cms_web import CMS, CMSError
        cms = CMS(url, user, pwd, ctx["run_dir"], ctx["emit"], headless=os.getenv("CMS_HEADLESS", "0") == "1")
        try:
            cms.login()
            cms.open_end_users()
            msg = cms.delete_user(D[mobile_key])
        except CMSError as e:
            raise StepFailed(str(e))
        finally:
            cms.close()
        app.ensure_logged_out()
        app.enter_mobile_and_login(D[mobile_key])
        reply = app.wait_message(6)
        if app.on_pin_screen(3):
            raise StepFailed(f"CMS reported delete ('{msg}') but the app still accepts {D[mobile_key]} for login.")
        return (f"PASSED: User {D[mobile_key]} deleted in CMS ({msg}); app login now says "
                f"'{reply or 'no PIN screen'}'. Screenshots in {ctx['run_dir'].name}.")
    return handler


TCSU003 = _cms_delete("signup_mobile")
TCSU006 = _cms_delete("signup_mobile_2")


# =========================================================================== Phase 3: wallet
def TCAMW01(app, ctx):
    app.ensure_logged_in(D["mobile"], D["pin"])
    return "PASSED: Logged in and Home displayed."


def TCAMW02(app, ctx):
    amount = int(os.getenv("EF_RECHARGE_AMOUNT", "100"))
    before = wallet_balance(app)
    app.emit(f"   💰 [WALLET] Balance before: ₹{before}")
    start_add_money(app, amount)
    razorpay_checkout(app, ctx)
    msg = app.wait_message(8)
    app.go_home()
    after = wallet_balance(app)
    app.emit(f"   💰 [WALLET] Balance after: ₹{after}")
    if round(after - before, 2) != float(amount):
        raise StepFailed(f"Wallet went ₹{before} -> ₹{after} (+{round(after - before, 2)}), expected +{amount}. Message: '{msg}'.")
    return f"PASSED: Razorpay Netbanking (Bank of Baroda) recharge of ₹{amount}; wallet ₹{before} -> ₹{after}."


def TCAMW03(app, ctx):
    amount = int(os.getenv("EF_RECHARGE_AMOUNT", "100"))
    before = wallet_balance(app)
    start_add_money(app, amount)
    app.tap_text("phone ?pe", "PhonePe option", 15)
    go = app.wait_text("^\\s*(proceed|pay|continue)", 4)
    if go:
        go.click()
    tester(ctx, "Complete the PhonePe payment", [
        f"PhonePe has opened for ₹{amount}.",
        "Complete the payment in PhonePe (UPI PIN / test flow).",
        "Wait until the app returns to ElectreeFi, then click DONE.",
    ], timeout=600)
    app.d.activate_app(app.pkg)
    time.sleep(3)
    app.go_home()
    after = wallet_balance(app)
    if round(after - before, 2) != float(amount):
        raise StepFailed(f"Wallet went ₹{before} -> ₹{after}, expected +{amount} after PhonePe payment.")
    return f"PASSED: PhonePe recharge of ₹{amount}; wallet ₹{before} -> ₹{after}."


# =========================================================================== Phase 3: subscriptions
def open_subscriptions(app):
    app.ensure_logged_in(D["mobile"], D["pin"])
    app.open_menu_item("Manage subscription")
    if not app.has_text("subscription|plan", 8):
        raise StepFailed("Manage Subscription page did not open.")


def has_active_subscription(app):
    return app.has_text("active|valid till|expires|expiry|purchased", 3)


def TCMS001(app, ctx):
    app.ensure_logged_in(D["mobile"], D["pin"])
    app.open_more()
    return "PASSED: Logged in, Home displayed, More menu (side-navigation equivalent) opened."


def TCMC002(app, ctx):
    open_subscriptions(app)
    if has_active_subscription(app):
        card = app.wait_text("active|valid till|expires|expiry|purchased", 2)
        return f"PASSED: Purchased subscription card displayed ('{card.text}')."
    if app.has_text("monthly|yearly|buy now", 3):
        return "PASSED: User has no active subscription; plans are listed (card shown only for active subscriptions)."
    raise StepFailed("Neither an active subscription card nor subscription plans were shown.")


def _buy(plan):
    def handler(app, ctx):
        open_subscriptions(app)
        if has_active_subscription(app):
            raise Blocked("User already has an active subscription - use a user without one (precondition).")
        app.tap_text(plan, f"{plan.title()} plan", 8)
        app.tap_text("buy now", "'Buy Now'")
        razorpay_checkout(app, ctx)
        msg = app.wait_message(10)
        if not msg or not re.search(r"success|purchased|activated", msg, re.I):
            if not has_active_subscription(app):
                raise StepFailed(f"No subscription purchase confirmation (message: '{msg}').")
        return f"PASSED: {plan.title()} subscription purchased via Razorpay ('{msg or 'active subscription shown'}')."
    return handler


TCMC003 = _buy("monthly")
TCMC004 = _buy("yearly")

HANDLERS = {k: v for k, v in dict(globals()).items() if re.match(r"^TC[A-Z]+\d+$", k) and callable(v)}
