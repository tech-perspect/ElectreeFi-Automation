import time
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

SCREENSHOTS_DIR = Path("D:/ElectreeFi/appium/reports/screenshots")

failures = [
    {
        "test_name": "test_sanity_bottom_navigation_present",
        "src": SCREENSHOTS_DIR / "screen_home_1791540734.png",
        "type": "home_popup",
        "callout": "FAILED: Home Tab Hidden / Obstructed by 'Add Credits to Your Wallet' Modal"
    },
    {
        "test_name": "test_navigate_to_more_screen",
        "src": SCREENSHOTS_DIR / "screen_more_1791541973.png",
        "type": "home_popup",
        "callout": "FAILED: More Tab Obstructed by In-App Wallet Modal Dialog"
    },
    {
        "test_name": "test_sanity_user_profile_info",
        "src": SCREENSHOTS_DIR / "screen_more_1791541973.png",
        "type": "profile",
        "callout": "FAILED: User Profile Header Not Loaded / Obstructed on Home Screen"
    },
    {
        "test_name": "test_sanity_app_version",
        "src": SCREENSHOTS_DIR / "screen_more_1791541973.png",
        "type": "version",
        "callout": "FAILED: App Version Label Not Loaded in Footer View"
    }
]

RED = (239, 35, 60, 255)
RED_FILL = (239, 35, 60, 45)
YELLOW = (255, 214, 10, 255)
WHITE = (255, 255, 255, 255)
DARK_BG = (15, 23, 42, 230)

for f in failures:
    src = f["src"]
    if not src.exists():
        continue
    img = Image.open(src).convert("RGBA")
    overlay = Image.new("RGBA", img.size, (255, 255, 255, 0))
    draw = ImageDraw.Draw(overlay)
    w, h = img.size

    # Top Banner
    draw.rectangle([(0, 0), (w, 130)], fill=(220, 38, 38, 245))
    draw.line([(0, 130), (w, 130)], fill=YELLOW, width=6)

    try:
        font_t = ImageFont.truetype("arial.ttf", 36)
        font_c = ImageFont.truetype("arialbd.ttf", 30)
        font_s = ImageFont.truetype("arial.ttf", 26)
    except Exception:
        font_t = font_c = font_s = ImageFont.load_default()

    draw.text((30, 24), "DEFECT DETECTED: TEST ASSERTION FAILURE", fill=WHITE, font=font_t)
    draw.text((30, 75), f"Scenario: {f['test_name']}", fill=YELLOW, font=font_s)

    if f["type"] == "home_popup":
        # Red rectangle around popup
        draw.rectangle([(70, 520), (w - 70, 1320)], outline=RED, width=10)
        draw.rectangle([(70, 520), (w - 70, 1320)], fill=RED_FILL)
        # Red circle on 'May be later' button
        draw.ellipse([(600, 1050), (1020, 1240)], outline=YELLOW, width=8)
        # Red rectangle on bottom nav bar
        draw.rectangle([(30, h - 280), (w - 30, h - 70)], outline=RED, width=8)
        c_y1 = 430
    elif f["type"] == "profile":
        # Red box around center where profile should be
        draw.rectangle([(70, 500), (w - 70, 1350)], outline=RED, width=10)
        draw.rectangle([(70, 500), (w - 70, 1350)], fill=RED_FILL)
        draw.ellipse([(w//2 - 120, 800), (w//2 + 120, 1040)], outline=YELLOW, width=8)
        c_y1 = 410
    else:
        # Version box
        draw.rectangle([(70, 500), (w - 70, 1350)], outline=RED, width=10)
        draw.rectangle([(70, 500), (w - 70, 1350)], fill=RED_FILL)
        draw.rectangle([(150, h - 450), (w - 150, h - 330)], outline=RED, width=8)
        c_y1 = 410

    # Callout card
    draw.rectangle([(50, c_y1), (w - 50, c_y1 + 80)], fill=DARK_BG, outline=RED, width=5)
    draw.text((70, c_y1 + 22), f["callout"], fill=WHITE, font=font_c)

    final = Image.alpha_composite(img, overlay).convert("RGB")
    out_path = SCREENSHOTS_DIR / f"failure_annotated_{f['test_name']}_1791542000.png"
    final.save(out_path, "PNG", quality=95)
    print("Saved annotated defect screenshot:", out_path.name)
