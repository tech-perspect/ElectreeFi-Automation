"""
Chrome-style address bar on every web screenshot.

Headless Chrome screenshots contain only the page, not the browser's address bar, so a reader of
the report cannot tell which URL was open. `add_url_bar()` draws a light address bar (padlock, the
full page URL, capture time) above the picture. `install()` patches SeleniumLibrary so EVERY
"Capture Page Screenshot" (test code, pass/fail evidence listener, run-on-failure) gets the bar,
without changing any test.

Turn it off with the environment variable SCREENSHOT_URL_BAR=0.
"""
import os
from datetime import datetime

BAR_HEIGHT = 56          # px at 1920 px page width; scaled for wider (HiDPI) screenshots
_FONT_CACHE = {}


def _enabled():
    return str(os.getenv("SCREENSHOT_URL_BAR", "1")).strip().lower() not in ("0", "false", "no", "off")


def _font(size, bold=False):
    key = (size, bold)
    if key in _FONT_CACHE:
        return _FONT_CACHE[key]
    from PIL import ImageFont
    names = (["DejaVuSans-Bold.ttf", "arialbd.ttf", "segoeuib.ttf", "Arial Bold.ttf"] if bold
             else ["DejaVuSans.ttf", "arial.ttf", "segoeui.ttf", "Arial.ttf"])
    dirs = ["/usr/share/fonts/truetype/dejavu", "C:/Windows/Fonts", "/Library/Fonts",
            "/System/Library/Fonts/Supplemental", ""]
    font = None
    for n in names:
        for d in dirs:
            try:
                font = ImageFont.truetype(os.path.join(d, n) if d else n, size)
                break
            except Exception:
                continue
        if font:
            break
    if font is None:
        try:
            font = ImageFont.load_default(size=size)
        except Exception:
            font = ImageFont.load_default()
    _FONT_CACHE[key] = font
    return font


def _fit(draw, text, font, max_w):
    if draw.textlength(text, font=font) <= max_w:
        return text
    ell = "\u2026"
    lo, hi = 0, len(text)
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if draw.textlength(text[:mid] + ell, font=font) <= max_w:
            lo = mid
        else:
            hi = mid - 1
    return text[:lo] + ell


def add_url_bar(path, url, when=None):
    """Adds the address bar above the PNG at `path` (in place). Returns True when drawn."""
    if not _enabled() or not url or not path:
        return False
    path = str(path)
    if not path.lower().endswith(".png") or not os.path.isfile(path):
        return False
    if url.startswith(("about:", "data:", "chrome:")):
        return False
    from PIL import Image, ImageDraw

    with Image.open(path) as src:
        src.load()
        if src.info.get("url_bar") == "1":      # already has a bar
            return False
        page = src.convert("RGB")

    s = max(1.0, page.width / 1920.0)
    bar_h = int(BAR_HEIGHT * s)
    out = Image.new("RGB", (page.width, page.height + bar_h), (223, 226, 231))
    d = ImageDraw.Draw(out)

    # time on the right
    when = when or datetime.now()
    stamp = when.strftime("%d-%b-%Y %H:%M:%S")
    f_time = _font(int(17 * s))
    stamp_w = d.textlength(stamp, font=f_time)
    margin = int(16 * s)

    # omnibox (rounded white field)
    top, bottom = int(9 * s), bar_h - int(9 * s)
    box_r = page.width - margin * 2 - int(stamp_w)
    d.rounded_rectangle([margin, top, box_r, bottom], radius=(bottom - top) // 2,
                        fill=(255, 255, 255), outline=(190, 195, 203), width=max(1, int(s)))
    mid_y = (top + bottom) // 2

    # padlock (https) or warning dot (http)
    x = margin + int(18 * s)
    secure = url.lower().startswith("https://")
    col = (60, 64, 67) if secure else (197, 34, 31)
    if secure:
        bw, bh = int(12 * s), int(10 * s)
        d.rounded_rectangle([x, mid_y - bh // 2 + int(3 * s), x + bw, mid_y + bh // 2 + int(3 * s)],
                            radius=int(2 * s), fill=col)
        r = int(4 * s)
        d.arc([x + bw // 2 - r, mid_y - int(9 * s), x + bw // 2 + r, mid_y + int(1 * s)],
              180, 360, fill=col, width=max(2, int(2 * s)))
    else:
        r = int(6 * s)
        d.ellipse([x, mid_y - r, x + 2 * r, mid_y + r], outline=col, width=max(2, int(2 * s)))
    x += int(26 * s)

    # URL: scheme + host in dark, rest in grey, like Chrome
    f_url = _font(int(19 * s))
    max_w = box_r - x - int(18 * s)
    text = _fit(d, url, f_url, max_w)
    scheme_host_end = url.find("/", url.find("://") + 3) if "://" in url else -1
    head = text if scheme_host_end < 0 else text[:scheme_host_end]
    tail = "" if scheme_host_end < 0 else text[scheme_host_end:]
    ty = mid_y - int(12 * s)
    d.text((x, ty), head, font=f_url, fill=(32, 33, 36))
    if tail:
        d.text((x + d.textlength(head, font=f_url), ty), tail, font=f_url, fill=(95, 99, 104))

    d.text((page.width - margin - stamp_w, mid_y - int(10 * s)), stamp, font=f_time, fill=(60, 64, 67))
    d.line([0, bar_h - 1, page.width, bar_h - 1], fill=(190, 195, 203), width=max(1, int(s)))

    out.paste(page, (0, bar_h))
    from PIL import PngImagePlugin
    meta = PngImagePlugin.PngInfo()
    meta.add_text("url_bar", "1")
    meta.add_text("page_url", url[:2000])
    out.save(path, "PNG", pnginfo=meta)
    return True


def install():
    """Patches SeleniumLibrary so every page screenshot saved to a file gets the address bar."""
    try:
        from SeleniumLibrary.keywords.screenshot import ScreenshotKeywords
    except Exception:
        return False
    if getattr(ScreenshotKeywords, "_url_bar_installed", False):
        return True
    original = ScreenshotKeywords._capture_page_screenshot_to_file

    def _capture_with_url_bar(self, filename):
        url = None
        try:
            url = self.driver.current_url
        except Exception:
            url = None            # alert open / browser gone: plain screenshot
        if not url or not _enabled():
            return original(self, filename)
        path = self._get_screenshot_path(filename)
        self._create_directory(path)
        if not self.driver.save_screenshot(path):
            raise RuntimeError(f"Failed to save screenshot '{path}'.")
        try:
            add_url_bar(path, url)
        except Exception:
            pass                  # never fail a test because of the bar
        self._embed_to_log_as_file(path, 800)
        return path

    ScreenshotKeywords._capture_page_screenshot_to_file = _capture_with_url_bar
    ScreenshotKeywords._url_bar_installed = True
    return True


install()
