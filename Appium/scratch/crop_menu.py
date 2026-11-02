from PIL import Image

p = r"D:\ElectreeFi\Bugs\scratch_regression\menu_open.png"
img = Image.open(p)
# Crop around top right where popup appeared
# popup req=570x495 near (1127, 723)
crop_area = (500, 600, 1200, 1300)
cropped = img.crop(crop_area)
crop_p = r"D:\ElectreeFi\Bugs\scratch_regression\menu_popup_crop.png"
cropped.save(crop_p)
print(f"Saved crop: {crop_p}, size={cropped.size}")
