import sys
from pathlib import Path
sys.path.insert(0, str(Path.home() / "power_coffee_bot/sales_motor"))
import better_days as bd, make_story as m
bd.headline_lines = lambda *a, **k: (118, ["WHY WE STOPPED", "SELLING ON", "AMAZON"])
bd.carousel_slide("Why we stopped selling on Amazon", "The math on one $18.90 bag.", 0, 0, "photo",
    bd.BK / "images/adhoc_jul28_storefront.png", W=1920, H=1080, kicker="LEO LACERDA · THE OPERATOR").save(Path(__file__).with_suffix(".jpg"), quality=92)
