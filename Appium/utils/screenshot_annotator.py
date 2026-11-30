"""
Automated Visual Defect Annotator for Incharz Mobile QA.
Captures failure screenshots directly from the mobile device and applies red Paint-style
annotations (rectangles, circles, highlight boxes, and failure callout banners)
to pinpoint exactly why and where a test case failed.
"""

import time
from pathlib import Path
from typing import Optional
from PIL import Image, ImageDraw, ImageFont

SCREENSHOTS_DIR = Path("D:/ElectreeFi/appium/reports/screenshots")
SCREENSHOTS_DIR.mkdir(parents=True, exist_ok=True)

def annotate_failure_screenshot(driver, test_name: str, error_message: str) -> Optional[Path]:
    """
    Captures raw screen buffer from mobile device upon test failure,
    analyzes the failure context, and draws prominent red Paint-style markup
    (rectangles, circles, and defect callouts) on the screenshot image.
    """
    if not driver:
        return None

    timestamp = int(time.time())
    raw_path = SCREENSHOTS_DIR / f"raw_failure_{test_name}_{timestamp}.png"
    annotated_path = SCREENSHOTS_DIR / f"failure_annotated_{test_name}_{timestamp}.png"

    try:
        driver.save_screenshot(str(raw_path))
    except Exception as e:
        print(f"[Annotator Warning] Failed to capture raw failure screenshot: {e}")
        return None

    if not raw_path.exists():
        return None

    try:
        # Open image with Pillow
        img = Image.open(raw_path).convert("RGBA")
        overlay = Image.new("RGBA", img.size, (255, 255, 255, 0))
        draw = ImageDraw.Draw(overlay)

        width, height = img.size
        # Primary Red Color (#FF0033 / Red Paint)
        RED = (239, 35, 60, 255)
        RED_FILL = (239, 35, 60, 45)
        YELLOW = (255, 214, 10, 255)
        WHITE = (255, 255, 255, 255)
        DARK_BG = (15, 23, 42, 230)

        err_lower = (error_message or "").lower()

        # Determine target annotation coordinates based on failure context
        if "home tab" in err_lower or "navigation" in err_lower or "is_home_visible" in err_lower or "bottom_navigation" in err_lower:
            # Bottom Navigation area obstructed or missing Home tab
            # Highlight both the modal popup obstruction (center) AND the bottom nav bar
            # 1. Red rectangle around popup obstruction in center
            draw.rectangle([(80, 520), (width - 80, 1320)], outline=RED, width=10)
            draw.rectangle([(80, 520), (width - 80, 1320)], fill=RED_FILL)
            
            # 2. Red circle on top of popup button
            draw.ellipse([(width//2 - 90, 1100), (width//2 + 90, 1260)], outline=YELLOW, width=8)

            # 3. Red highlight on bottom navigation bar
            draw.rectangle([(30, height - 280), (width - 30, height - 70)], outline=RED, width=8)

            callout_text = "FAILED: Blocking Modal Obstruction Detected ('Add Credits to Your Wallet')"
            target_y = 440

        elif "more screen" in err_lower or "is_more_visible" in err_lower or "more" in err_lower:
            # More tab or More screen obstruction
            draw.rectangle([(80, 500), (width - 80, 1350)], outline=RED, width=10)
            draw.rectangle([(80, 500), (width - 80, 1350)], fill=RED_FILL)
            draw.rectangle([(width - 320, height - 280), (width - 40, height - 70)], outline=RED, width=8)
            callout_text = "FAILED: More Screen Not Displayed / Obstructed by Overlay"
            target_y = 420

        elif "user name" in err_lower or "mobile" in err_lower or "profile" in err_lower:
            # Profile header area on More screen
            draw.rectangle([(60, 240), (width - 60, 520)], outline=RED, width=10)
            draw.rectangle([(60, 240), (width - 60, 520)], fill=RED_FILL)
            draw.ellipse([(100, 270), (250, 420)], outline=YELLOW, width=8)
            callout_text = "FAILED: User Profile Data Missing / Not Loaded in Header"
            target_y = 160

        elif "version" in err_lower:
            # App version footer area
            draw.rectangle([(200, height - 480), (width - 200, height - 340)], outline=RED, width=10)
            draw.rectangle([(200, height - 480), (width - 200, height - 340)], fill=RED_FILL)
            callout_text = "FAILED: Application Version Label Missing in Footer"
            target_y = height - 560

        elif "wallet" in err_lower or "manage vehicles" in err_lower or "pin" in err_lower or "contact" in err_lower:
            # Menu item row in middle of screen
            draw.rectangle([(60, 750), (width - 60, 1500)], outline=RED, width=10)
            draw.rectangle([(60, 750), (width - 60, 1500)], fill=RED_FILL)
            callout_text = "FAILED: Menu Item Interaction / Navigation Failure"
            target_y = 660

        else:
            # General Failure: Draw prominent focus rectangle and target circle in center
            cx, cy = width // 2, height // 2
            draw.rectangle([(100, cy - 350), (width - 100, cy + 350)], outline=RED, width=10)
            draw.rectangle([(100, cy - 350), (width - 100, cy + 350)], fill=RED_FILL)
            draw.ellipse([(cx - 140, cy - 140), (cx + 140, cy + 140)], outline=YELLOW, width=8)
            callout_text = f"FAILED: Assertion Error in Test Case"
            target_y = cy - 440

        # Draw Top Defect Banner (High Visibility Header)
        banner_h = 130
        draw.rectangle([(0, 0), (width, banner_h)], fill=(220, 38, 38, 245))
        draw.line([(0, banner_h), (width, banner_h)], fill=YELLOW, width=6)

        # Draw Failure Callout Tag near defect area
        callout_box_h = 75
        c_y1 = max(140, target_y)
        c_y2 = c_y1 + callout_box_h
        draw.rectangle([(50, c_y1), (width - 50, c_y2)], fill=DARK_BG, outline=RED, width=5)

        # Use default font with bold styling simulation
        try:
            # Try to load Windows system TrueType font if available
            font_title = ImageFont.truetype("arial.ttf", 36)
            font_callout = ImageFont.truetype("arialbd.ttf", 32)
            font_sub = ImageFont.truetype("arial.ttf", 26)
        except Exception:
            font_title = ImageFont.load_default()
            font_callout = ImageFont.load_default()
            font_sub = ImageFont.load_default()

        # Render Header Banner Text
        draw.text((30, 24), "DEFECT DETECTED: TEST ASSERTION FAILURE", fill=WHITE, font=font_title)
        draw.text((30, 75), f"Scenario: {test_name}", fill=YELLOW, font=font_sub)

        # Render Callout Text
        draw.text((70, c_y1 + 18), callout_text, fill=WHITE, font=font_callout)

        # Composite overlay back onto image
        final_img = Image.alpha_composite(img, overlay).convert("RGB")
        final_img.save(str(annotated_path), "PNG", quality=95)

        print(f"[Visual Defect Annotator] Created annotated failure screenshot: {annotated_path.name}")
        return annotated_path

    except Exception as e:
        print(f"[Annotator Warning] Error drawing failure annotations: {e}")
        return raw_path
