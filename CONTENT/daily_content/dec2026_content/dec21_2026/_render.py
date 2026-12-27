import sys
from pathlib import Path
sys.path.insert(0, str(Path.home() / "power_coffee_bot/sales_motor"))
import better_days as bd
bd.carousel_slide("Still rereading the same email?", "It's 2:15pm. Your focus left at lunch. One scoop is designed to help carry it through the afternoon.", 0, 0, "photo", bd.BK / "images/img_13_power.png", level=0.15).save(sys.argv[1], quality=93)
