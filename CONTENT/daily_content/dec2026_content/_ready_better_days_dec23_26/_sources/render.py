#!/usr/bin/env python3
"""Dec 23-26 feed images in Better Days (Leo, 2026-12-21), replacing the Big Number set."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path.home() / "power_coffee_bot/sales_motor"))
import better_days as bd
from PIL import Image
OUT = Path(__file__).resolve().parent.parent
P = bd.BK / "images"
SET = [
 (23, "Your energy quits at 10am", "Your calendar doesn't. One scoop in your coffee, designed for a steadier morning.", "img_09_power.png", 0.15),
 (24, "Two cups before 9am?", "The second one usually isn't about taste. One scoop gives your first cup backup.", "img_11_power.png", 0.25),
 (25, "3pm, and your brain clocks out", "One scoop is designed to support focus that lasts into the afternoon.", "adhoc_oct19_afternoon_slump.png", 0.1),
 (26, "Zero sugar, all the warmth", "Warm from cinnamon and ginger, never from sugar.", "img_04_power.png", 0.9),
]
ims = []
for day, h, s, ph, lv in SET:
    im = bd.carousel_slide(h, s, 0, 0, "photo", P / ph, level=lv)
    im.save(OUT / f"dec{day}.jpg", quality=93); ims.append(im)
sheet = Image.new("RGB", (4 * 560, 700), "white")
for i, im in enumerate(ims):
    sheet.paste(im.resize((552, 690)), (i * 560 + 4, 5))
sheet.save(OUT / "_sources/preview.jpg")
