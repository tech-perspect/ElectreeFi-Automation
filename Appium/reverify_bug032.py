"""
Automated Re-verification Script for BUG-032 / RTC-032
[Wallet] Discrepancy between Wallet Tab and Charger Popup
"""

import sys
import time
import subprocess
import xml.etree.ElementTree as ET

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass

DEVICE_ID = "10.158.61.9:5037"

def run_adb(cmd_list, timeout=25):
    cmd = ["adb", "-s", DEVICE_ID] + cmd_list
    res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, timeout=timeout)
    return res.stdout.strip()

def ensure_awake_and_unlocked():
    run_adb(["shell", "input", "keyevent", "224"])
    time.sleep(0.3)
    run_adb(["shell", "input", "keyevent", "82"])
    time.sleep(0.3)
    run_adb(["shell", "input", "swipe", "600", "2000", "600", "500", "300"])
    time.sleep(0.5)

def dump_ui():
    raw_xml = run_adb(["shell", "uiautomator dump /data/local/tmp/dump.xml > /dev/null && cat /data/local/tmp/dump.xml"])
    if not raw_xml or not raw_xml.startswith("<?xml"):
        start_idx = raw_xml.find("<?xml")
        if start_idx != -1:
            raw_xml = raw_xml[start_idx:]
        else:
            return None
    try:
        return ET.fromstring(raw_xml)
    except Exception:
        return None

def find_nodes_by_text(root, text_sub):
    if root is None:
        return []
    matches = []
    for node in root.iter("node"):
        txt = node.get("text", "")
        if text_sub.lower() in txt.lower():
            matches.append(node)
    return matches

def find_node_by_id(root, res_id):
    if root is None:
        return None
    for node in root.iter("node"):
        rid = node.get("resource-id", "")
        if rid.endswith(":" + res_id) or rid.endswith("/" + res_id) or rid == res_id:
            return node
    return None

def get_current_activity():
    out = run_adb(["shell", "dumpsys", "window", "displays"])
    for line in out.splitlines():
        if "mCurrentFocus" in line:
            return line.strip()
    return "Unknown"

def main():
    print("======================================================================")
    print("RTC-032 / BUG-032 AUTOMATED RE-VERIFICATION")
    print("Target: Charge_IN Android (com.mahendra.chargin)")
    print(f"Device: {DEVICE_ID} (OnePlus 11R 5G)")
    print("======================================================================")

    # Wake and unlock
    ensure_awake_and_unlocked()

    # Step 1: Launch App
    print("\n[Step 1] Bringing Charge_IN to Home Screen...")
    run_adb(["shell", "am", "start", "-n", "com.mahendra.chargin/.code.view.activity.bottomNavBar.BottomNavigationBarActivity"])
    time.sleep(3)

    # Step 2: Navigate to direct Wallet
    print("[Step 2] Tapping 'Wallet' tab in bottom navigation...")
    run_adb(["shell", "input", "tap", "868", "2665"])
    time.sleep(2.5)

    xml_direct = dump_ui()
    title_direct = "Unknown"
    cta_direct = "Unknown"
    node_title = find_node_by_id(xml_direct, "logoTitle")
    if node_title is not None:
        title_direct = node_title.get("text", "")
    node_cta = find_node_by_id(xml_direct, "btn_activate")
    if node_cta is not None:
        cta_direct = node_cta.get("text", "")

    print(f"  -> Direct Wallet Screen Title: '{title_direct}'")
    print(f"  -> Direct Wallet CTA Button:   '{cta_direct}'")

    # Step 3: Return to Home and search station 155040
    print("\n[Step 3] Returning to Home map and opening Search...")
    run_adb(["shell", "input", "tap", "124", "2665"])
    time.sleep(1.5)
    run_adb(["shell", "input", "tap", "993", "237"])
    time.sleep(1.5)

    print("[Step 4] Searching station by typing starting characters 'Charge' with backspace trigger...")
    run_adb(["shell", "input", "tap", "1119", "237"])
    time.sleep(0.5)
    run_adb(["shell", "input", "tap", "500", "237"])
    time.sleep(0.5)
    run_adb(["shell", "input", "text", "Charge"])
    time.sleep(0.6)
    run_adb(["shell", "input", "keyevent", "67"])
    time.sleep(1.5)

    # Tap suggestion
    print("[Step 5] Selecting suggestion 'ChargeIN Gurgaon Hub 155040' from dropdown results...")
    run_adb(["shell", "input", "tap", "500", "375"])
    time.sleep(3.5)

    # Step 6: Tap Available Connector to trigger popup
    print("[Step 6] Tapping Available Connector to trigger 'Please activate wallet' popup...")
    run_adb(["shell", "input", "tap", "500", "1950"])
    time.sleep(2)

    xml_popup = dump_ui()
    popup_matches = find_nodes_by_text(xml_popup, "activate wallet")
    if not popup_matches:
        print("  -> Warning: Popup not detected on first tap, trying connector tap again...")
        run_adb(["shell", "input", "tap", "500", "1950"])
        time.sleep(2)
        xml_popup = dump_ui()

    # Step 7: Tap "GO TO WALLET" button on popup
    print("[Step 7] Clicking 'GO TO WALLET' button on modal dialog...")
    run_adb(["shell", "input", "tap", "832", "1442"])
    time.sleep(3)

    # Step 8: Analyze Opened Wallet Screen
    print("[Step 8] Analyzing opened wallet screen from charger flow...")
    act_popup = get_current_activity()
    xml_popup_wallet = dump_ui()

    title_popup_wallet = "Unknown"
    cta_popup_wallet = "Unknown"
    has_bottom_nav = False

    node_title_p = find_node_by_id(xml_popup_wallet, "logoTitle")
    if node_title_p is not None:
        title_popup_wallet = node_title_p.get("text", "")
    node_cta_p = find_node_by_id(xml_popup_wallet, "btn_activate")
    if node_cta_p is not None:
        cta_popup_wallet = node_cta_p.get("text", "")

    node_bottom = find_node_by_id(xml_popup_wallet, "bottom_navigation")
    if node_bottom is not None:
        has_bottom_nav = True

    print(f"  -> Opened Activity Focus: {act_popup}")
    print(f"  -> Popup Wallet Screen Title: '{title_popup_wallet}'")
    print(f"  -> Popup Wallet CTA Button:   '{cta_popup_wallet}'")
    print(f"  -> Bottom Navigation Present: {has_bottom_nav}")

    print("\n======================================================================")
    print("VERIFICATION COMPARISON RESULTS")
    print("======================================================================")
    discrepancies = []

    if title_direct != title_popup_wallet:
        discrepancies.append(f"Screen Title Mismatch: Direct has '{title_direct}' vs Popup has '{title_popup_wallet}'")

    if cta_direct != cta_popup_wallet:
        discrepancies.append(f"CTA Button Text Mismatch: Direct has '{cta_direct}' vs Popup has '{cta_popup_wallet}'")

    if "Mahindra" in title_popup_wallet or "Mahindra" in cta_popup_wallet:
        discrepancies.append("Branding & Logo Mismatch: Popup displays Mahindra Twin Peaks branding and 'Mahindra Wallet' instead of standard ElectreeFi lightning branding")

    if "RazorPayIntroActivity" in act_popup:
        discrepancies.append("Component Architecture Mismatch: Popup launches standalone RazorPayIntroActivity instead of BottomNavigationBarActivity Wallet Fragment")

    if not has_bottom_nav:
        discrepancies.append("Navigation Bar Missing: Bottom navigation is missing on the popup wallet screen")

    if discrepancies:
        print("[FAIL] STATUS: DEFECT CONFIRMED (RE-VERIFICATION FAILED)")
        print(f"Total Discrepancies Found: {len(discrepancies)}")
        for idx, d in enumerate(discrepancies, 1):
            print(f"  {idx}. {d}")
        print("\nConclusion: BUG-032 is still active in the current app build.")
        sys.exit(1)
    else:
        print("[PASS] STATUS: DEFECT RESOLVED (RE-VERIFICATION PASSED)")
        print("Both routes now navigate to a unified wallet screen with identical labels and navigation.")
        sys.exit(0)

if __name__ == "__main__":
    main()
