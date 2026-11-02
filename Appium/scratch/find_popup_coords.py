from PIL import Image

img = Image.open(r"D:\ElectreeFi\Bugs\scratch_regression\after_preferred.png")
w, h = img.size
print(f"Image size: {w}x{h}")

# Find pixels that have the dark grey background of the popup (RGB around (40, 40, 40) to (60, 60, 60))
# between y=1400 and y=2100, x=500 to x=1200
popup_pixels = []
for y in range(1400, 2100):
    for x in range(500, 1200):
        r, g, b = img.getpixel((x, y))[:3]
        # Popup background color is roughly (40, 44, 46) or (45, 45, 45)
        if 35 <= r <= 55 and 35 <= g <= 55 and 35 <= b <= 55:
            popup_pixels.append((x, y))

if popup_pixels:
    min_x = min(p[0] for p in popup_pixels)
    max_x = max(p[0] for p in popup_pixels)
    min_y = min(p[1] for p in popup_pixels)
    max_y = max(p[1] for p in popup_pixels)
    print(f"Popup bounds: [{min_x}, {min_y}][{max_x}, {max_y}]")
    print(f"Popup width={max_x - min_x}, height={max_y - min_y}")
    
    # 4 items inside: Edit, Delete, Mark Preferred, Assign
    item_h = (max_y - min_y) / 4
    for i, name in enumerate(["Edit", "Delete", "Mark Preferred", "Assign"]):
        cy = int(min_y + (i + 0.5) * item_h)
        cx = int((min_x + max_x) / 2)
        print(f"Item '{name}': center=({cx}, {cy})")
else:
    print("Could not find popup background pixels.")
