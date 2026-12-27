#!/usr/bin/env python3
"""LinkedIn: HE-OS numbers, Big Number look. No QR, no shop prompt (LinkedIn rule)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path.home() / "power_coffee_bot/sales_motor"))
import make_big_number as b
from PIL import ImageDraw
def foot(img, y):
    b.centred(ImageDraw.Draw(img), y, "The Power Coffee  ·  Instagram posts, Jan 1 to Dec 21, 2026", b.bd.inter(26, "SemiBold"), b.INK, img.width)
b.footer_centred = foot
b.poster(Path(__file__).resolve().parent.parent / "linkedin.jpg", "Jan to April: 17. Since May:", "101",
         "Likes per post went down.", "Here's what I learned.",
         [b.Figure("pointing", 175, 452, 1240, -4, bottom=True)], num_box=(60, 205, 960, 560))
