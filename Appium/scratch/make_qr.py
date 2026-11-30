"""Generate QR codes (black on white) with the value printed below each. Saves PNGs to D:\\Charge_IN App."""
from pathlib import Path
import qrcode
from PIL import Image, ImageDraw, ImageFont

OUT = Path(r"D:\Charge_IN App")
OUT.mkdir(parents=True, exist_ok=True)

VALUES = [
    "MPCMHDC121_1", "MPCMHDC121_2",
    "MPCMHDC122_1", "MPCMHDC122_2",
]

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BOX = 10          # pixels per QR module
BORDER = 4        # quiet zone (modules)
LABEL_H = 70      # space below QR for the text

def load_font(size):
    for name in ("arialbd.ttf", "arial.ttf", "DejaVuSans-Bold.ttf", "DejaVuSans.ttf"):
        try:
            return ImageFont.truetype(name, size)
        except Exception:
            continue
    return ImageFont.load_default()

font = load_font(34)

for value in VALUES:
    qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, box_size=BOX, border=BORDER)
    qr.add_data(value)
    qr.make(fit=True)
    qr_img = qr.make_image(fill_color=BLACK, back_color=WHITE).convert("RGB")

    w, h = qr_img.size
    canvas = Image.new("RGB", (w, h + LABEL_H), WHITE)
    canvas.paste(qr_img, (0, 0))

    draw = ImageDraw.Draw(canvas)
    bbox = draw.textbbox((0, 0), value, font=font)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    draw.text(((w - tw) / 2 - bbox[0], h + (LABEL_H - th) / 2 - bbox[1]), value, fill=BLACK, font=font)

    path = OUT / f"{value}.png"
    canvas.save(path)
    print(f"saved {path}")

print(f"\nDone: {len(VALUES)} QR codes in {OUT}")
