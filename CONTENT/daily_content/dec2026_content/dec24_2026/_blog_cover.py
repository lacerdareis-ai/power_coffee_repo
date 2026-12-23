"""1600x900 blog cover, Better Days look (blue, beige, gold). Usage: _blog_cover.py out.jpg"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
BK = Path("/Users/francy/Documents/Claude/The_Power_Coffee/Sales_motor/00-Brand/brand_kit")
sys.path.insert(0, str(Path.home() / "power_coffee_bot/sales_motor"))
import blog_cover as bc
W, H = 1600, 900
p = Image.open(BK / "images/img_16_power.png").convert("RGB")
s = max(1000 / p.width, H / p.height); p = p.resize((round(p.width * s), round(p.height * s)))
p = p.crop(((p.width - 1000) // 2, max(0, (p.height - H) // 3), (p.width - 1000) // 2 + 1000, max(0, (p.height - H) // 3) + H))
im = Image.new("RGB", (W, H), "#123064"); im.paste(p, (600, 0))
m = Image.new("L", (W, 1)); m.putdata([255 if x < 640 else max(0, round(255 * (1 - (x - 640) / 420))) for x in range(W)])
im.paste(Image.new("RGB", (W, H), "#123064"), (0, 0), m.resize((W, H)))
d = ImageDraw.Draw(im)
anton = next(f for f in list((BK / "fonts").rglob("*nton*.ttf")) + list(Path.home().glob("Library/Fonts/*nton*.ttf")))
f = ImageFont.truetype(str(anton), 150)
for k, (t, c) in enumerate((("TWO CUPS", "#F3EADA"), ("BEFORE 9AM?", "#D9A633"))):
    d.text((90, 250 + k * 178), t, font=f, fill=c)
g = Image.open(BK / "mascot_poses/pose_pointing_cutout.png").convert("RGBA"); g.thumbnail((150, 190)); im.paste(g, (90, 660), g)
im.save(sys.argv[1], quality=92)
