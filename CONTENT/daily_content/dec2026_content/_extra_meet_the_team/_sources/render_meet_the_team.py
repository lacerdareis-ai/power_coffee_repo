#!/usr/bin/env python3
"""Meet the Team in Your Mug: 7-slide carousel, Better Days line.
Format idea: product "employee ID card" posts (seen on a wellness-coffee brand, Dec 2026),
redone as ingredient ID cards with Power Coffee's own look and certified figures only."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path.home() / "power_coffee_bot/sales_motor"))
import better_days as bd
from PIL import Image, ImageDraw

OUT = Path(__file__).resolve().parent.parent
W, H, M = 1080, 1350, bd.M
KICK = "THE POWER COFFEE · MEET THE TEAM"
TOTAL = 7

CARDS = [
    dict(name="COFFEE", role="Chief Morning Officer", big="175", unit="MG CAFFEINE",
         job="Soluble coffee, 175 mg caffeine per serving",
         known="Showing up first. Every single day.",
         taste="Smooth, roasted, no bitter edge",
         served="In your coffee or with hot water", obs="Being the first win of your day"),
    dict(name="MATCHA", role="Head of Calm", big="200", unit="MG L-THEANINE",
         job="600 mg matcha green tea, 200 mg L-theanine",
         known="Keeping the caffeine company",
         taste="Soft and earthy, hidden in the cup",
         served="Always next to the coffee", obs="Skipping the second cup"),
    dict(name="TAURINE", role="Head of Steady", big="2.1", unit="GRAMS",
         job="2.1 g per serving",
         known="Not a stimulant. Never was.",
         taste="You won't notice it",
         served="Quietly, all morning", obs="Correcting people who call it a stimulant"),
    dict(name="GINKGO", role="Director of Long Afternoons", big="207", unit="MG GINKGO",
         job="207 mg ginkgo biloba (EGb 761)",
         known="The long game, not the first ten minutes",
         taste="You won't notice it",
         served="Still on shift at 3pm", obs="The 3pm meeting"),
    dict(name="CINNAMON + GINGER", role="Flavor Department", big="0", unit="G SUGAR",
         job="500 mg Ceylon cinnamon, 250 mg ginger root",
         known="Warmth without a single gram of sugar",
         taste="Warm, a little spicy, vanilla finish",
         served="With your favorite milk", obs="Your oat milk"),
]


def label(d, x, y, text, col):
    d.text((x, y), text, font=bd.inter(22, "Bold"), fill=col)


def id_card(c, n):
    dark_bg = n % 2 == 0           # navy slide with cream card, then cream slide with navy card
    img = bd.flat_base(W, H, dark_bg)
    d = ImageDraw.Draw(img)
    bd.header(img, dark_bg, n, TOTAL, kicker=KICK)
    card_fill = bd.CREAM if dark_bg else bd.NAVY_DEEP
    ink = bd.INK if dark_bg else bd.CREAM
    dim = bd.GRAY if dark_bg else bd.CREAM_DIM
    accent = bd.CORAL if dark_bg else bd.GOLD
    line = (196, 188, 158) if dark_bg else (40, 70, 110)
    x0, y0, x1, y1 = 70, 160, W - 70, 1180
    # soft shadow + card
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([x0 + 10, y0 + 18, x1 + 10, y1 + 18], radius=36, fill=(0, 0, 0, 70))
    from PIL import ImageFilter
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(18)))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([x0, y0, x1, y1], radius=36, fill=card_fill)
    # lanyard slot + gold clip
    cx = W // 2
    d.rounded_rectangle([cx - 70, y0 + 26, cx + 70, y0 + 46], radius=10, fill=bd.NAVY if dark_bg else (30, 60, 100))
    d.rounded_rectangle([cx - 34, y0 - 40, cx + 34, y0 + 36], radius=14, outline=bd.GOLD, width=8)
    ix = x0 + 60
    label(d, ix, y0 + 80, f"EMPLOYEE ID · PC-0{n - 1}", dim)
    # name + role in the left column, clear of the dose badge
    bx0 = x1 - 60 - 290
    colw = bx0 - ix - 30
    names = c["name"].split(" + ")
    names = [names[0] + " +", names[1]] if len(names) == 2 else names
    size = 120 if len(names) == 1 else 92
    while max(d.textlength(nm, font=bd.anton(size)) for nm in names) > colw and size > 60:
        size -= 4
    ny = y0 + 118
    for nm in names:
        d.text((ix, ny), nm, font=bd.anton(size), fill=ink)
        ny += int(size * 1.12)
    ry = ny + 18
    label(d, ix, ry, "ROLE", dim)
    for i, ln in enumerate(bd.wrap(d, c["role"], bd.inter(38, "Bold"), colw)):
        d.text((ix, ry + 32 + i * 48), ln, font=bd.inter(38, "Bold"), fill=accent)
    # dose badge
    bx0, by0, bx1, by1 = x1 - 60 - 290, y0 + 80, x1 - 60, y0 + 370
    d.rounded_rectangle([bx0, by0, bx1, by1], radius=24, fill=bd.NAVY_DEEP if dark_bg else bd.CREAM)
    bf = bd.anton(150 if len(c["big"]) <= 3 else 120)
    bw = d.textlength(c["big"], font=bf)
    d.text(((bx0 + bx1 - bw) / 2, by0 + 30), c["big"], font=bf, fill=bd.GOLD if dark_bg else bd.CORAL)
    uf = bd.inter(24, "Bold")
    uw = d.textlength(c["unit"], font=uf)
    d.text(((bx0 + bx1 - uw) / 2, by1 - 58), c["unit"], font=uf, fill=bd.CREAM if dark_bg else bd.INK)
    # rows
    y = 630
    vf = bd.inter(36, "SemiBold")
    for lab_, key in [("ON THE JOB", "job"), ("KNOWN FOR", "known"), ("TASTES LIKE", "taste")]:
        d.line([ix, y, x1 - 60, y], fill=line, width=2)
        label(d, ix, y + 22, lab_, dim)
        for i, ln in enumerate(bd.wrap(d, c[key], vf, x1 - 60 - ix)):
            d.text((ix, y + 58 + i * 46), ln, font=vf, fill=ink)
        y += 58 + 46 * len(bd.wrap(d, c[key], vf, x1 - 60 - ix)) + 26
    d.line([ix, y, x1 - 60, y], fill=line, width=2)
    mid = (ix + x1 - 60) // 2
    d.line([mid, y, mid, y1 - 50], fill=line, width=2)
    sf = bd.inter(32, "SemiBold")
    for (lab_, key, xx) in [("BEST SERVED", "served", ix), ("CURRENT OBSESSION", "obs", mid + 30)]:
        label(d, xx, y + 22, lab_, dim)
        for i, ln in enumerate(bd.wrap(d, c[key], sf, mid - ix - 40)):
            d.text((xx, y + 58 + i * 42), ln, font=sf, fill=ink)
    bd.footer(img, dark_bg, H - 92)
    bd.sticker(img, dark_bg, size=130, bottom=14)
    return img.convert("RGB")


def main():
    photo = bd.IMGS / "img_16_power.png"
    s1 = bd.carousel_slide("YOUR COFFEE IS\nWORKING ALONE.",
                           "That's why it quits by 10am. Meet the team we hired to back it up.",
                           1, TOTAL, kind="photo", photo=photo, kicker=KICK, level=0.2)
    s1.save(OUT / "carousel_1.jpg", quality=93)
    for i, c in enumerate(CARDS, start=2):
        id_card(c, i).save(OUT / f"carousel_{i}.jpg", quality=93)
    s7 = bd.carousel_slide("HIRE THE\nWHOLE TEAM.",
                           "11 ingredients, 15 servings, $18.90 a pack. One scoop in the coffee you already make.",
                           7, TOTAL, kind="cta", kicker=KICK)
    s7.save(OUT / "carousel_7.jpg", quality=93)
    print("ok")


if __name__ == "__main__":
    main()
