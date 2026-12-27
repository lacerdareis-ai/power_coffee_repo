#!/usr/bin/env python3
"""LinkedIn: HE-OS numbers in the Better Days look (Leo, 2026-12-21: Big Number retired)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path.home() / "power_coffee_bot/sales_motor"))
import better_days as bd
import make_story as m
bd.headline_lines = lambda *a, **k: (132, ["3X MORE POSTS", "WITH HE-OS", "(MY AI AGENT)"])  # hand-set breaks
img = bd.carousel_slide("3x more posts with HE-OS (my AI agent)",
    "17 Instagram posts from January to April. 101 since May. Here is what I learned.",
    0, 0, "photo", m.BG_DIR_LINKEDIN / "biz_desk_02.jpg", W=1080, H=1080)
img.save(Path(__file__).resolve().parent.parent / "linkedin.jpg", quality=92)
