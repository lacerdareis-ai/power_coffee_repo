#!/usr/bin/env python3
"""
Dec 2, 2026 Instagram carousel + story in the LinkedIn "Better Days" look (Leo, 2026-12-01:
"use the linkedin design like a reference").

Same system as custom_carousels/linkedin_dec_better_days.py: full-colour photo with a navy fade
from the left, big Anton headline in cream with the last line in gold, a dim Inter problem line,
the energy battery, kicker top-left, gold counter pill, website + Amazon footer, mascot sticker.
The battery fills across the carousel (drained at the 2:47pm slump, full on the CTA).

Writes carousel_1..7.jpg (1080x1350) + story.jpg (1080x1920) into the dec02_2026 folder; old files
are moved to _previous_media/ (never deleted).
  python3 render_linkedin_style.py [--preview]
"""
import shutil, sys, time
from pathlib import Path
from PIL import Image, ImageDraw

sys.path.insert(0, str(Path.home() / "power_coffee_bot/sales_motor/custom_carousels"))
import nov27_your_day as y  # noqa: E402

DAY = Path(__file__).resolve().parent.parent
OUT = DAY / "_sources/_preview" if "--preview" in sys.argv else DAY
IMG = y.BK / "images"
M = 90
CREAM, DIM, GOLD, CORAL, NAVY_DEEP, NAVY = y.CREAM, y.CREAM_DIM, y.GOLD, y.CORAL, y.NAVY_DEEP, y.NAVY
INK, GRAY = y.INK_NAVY, y.GRAY_NAVY
KICKER = "LEO LACERDA · BETTER DAYS"


def canvas(w, h):
    y.W, y.H = w, h


def photo_base(path, focus=(0.5, 0.5)):
    W, H = y.W, y.H
    ph = Image.open(path).convert("RGB")
    s = max(W / ph.width, H / ph.height)
    ph = ph.resize((int(ph.width * s) + 1, int(ph.height * s) + 1), Image.LANCZOS)
    x0, y0 = int((ph.width - W) * focus[0]), int((ph.height - H) * focus[1])
    img = ph.crop((x0, y0, x0 + W, y0 + H)).convert("RGBA")
    fade = Image.new("L", (W, 1))
    for x in range(W):
        fade.putpixel((x, 0), int(235 - 150 * min(1, max(0, (x - 380) / 600))))
    navy = Image.new("RGBA", (W, H), NAVY_DEEP + (255,)); navy.putalpha(fade.resize((W, H)))
    img.alpha_composite(navy)
    bot = Image.new("L", (1, H))
    for yy in range(H):
        bot.putpixel((0, yy), int(210 * max(0, (yy - (H - 300)) / 300)))
    band = Image.new("RGBA", (W, H), NAVY_DEEP + (255,)); band.putalpha(bot.resize((W, H)))
    img.alpha_composite(band)
    return img


def footer(img, dark, ybase):
    d = ImageDraw.Draw(img)
    fg, dim = (CREAM, DIM) if dark else (INK, GRAY)
    fu = y.inter(28, "SemiBold")
    d.text((M, ybase), "www.thepowercoffee.com", font=fu, fill=fg)
    x = M + d.textlength("www.thepowercoffee.com", font=fu) + 24
    d.line([x, ybase + 2, x, ybase + 38], fill=dim, width=2)
    logo = Image.open(y.BK / "logos" / ("amazon_logo_cream.png" if dark else "amazon_logo_navy.png")).convert("RGBA")
    logo = logo.resize((int(logo.width * 34 / logo.height), 34), Image.LANCZOS)
    img.alpha_composite(logo, (int(x + 24), ybase + 4))


def header(img, n, total, dark, top=70, kicker=KICKER, photo=False):
    d = ImageDraw.Draw(img)
    dim = DIM if dark else GRAY
    d.text((M, top), kicker, font=y.inter(26, "Bold"), fill=dim)
    if n:
        lab = f"{n:02d}/{total:02d}"; f = y.inter(26, "Bold"); tw = d.textlength(lab, font=f)
        d.rounded_rectangle([y.W - 40 - tw - 44, top - 12, y.W - 40, top + 40], radius=26,
                            outline=GOLD if dark else INK, width=3, fill=NAVY_DEEP if photo else None)
        d.text((y.W - 40 - tw - 22, top - 2), lab, font=f, fill=GOLD if dark else INK)


def headline(d, top, white, gold, dark, max_size=132, width=None):
    width = width or y.W - 2 * M
    size = max_size
    while size > 72 and max(d.textlength(s, font=y.anton(size)) for s in white + [gold]) > width:
        size -= 4
    yy = top
    for ln in white:
        d.text((M, yy), ln, font=y.anton(size), fill=CREAM if dark else INK); yy += int(size * 1.08)
    d.text((M, yy), gold, font=y.anton(size), fill=GOLD if dark else CORAL); yy += int(size * 1.08)
    return yy


def sub(d, yy, text, dark, size=36, width=None, color=None):
    fs = y.inter(size, "SemiBold")
    for ln in y.wrap(d, text, fs, width or y.W - 2 * M):
        d.text((M, yy + 40), ln, font=fs, fill=color or (DIM if dark else GRAY)); yy += int(size * 1.33)
    return yy + 40


# ── carousel (1080x1350) ─────────────────────────────────────────────────────
TOTAL = 7


def s_photo(n, photo, focus, white, gold, line, level, head_top=380):
    canvas(1080, 1350)
    img = photo_base(IMG / photo, focus)
    d = ImageDraw.Draw(img)
    header(img, n, TOTAL, True, photo=True)
    yy = headline(d, head_top, white, gold, True)
    yy = sub(d, yy, line, True)
    if level is not None:
        y.battery(d, M, yy + 50, 210, 84, level, CREAM, NAVY_DEEP)
    footer(img, True, 1350 - 80)
    y.sticker(img, True, 190)
    return img.convert("RGB")


def s_question():
    canvas(1080, 1350)
    img = y.base(NAVY_DEEP); d = ImageDraw.Draw(img)
    header(img, 3, TOTAL, True)
    d.text((M - 8, 190), "“", font=y.anton(300), fill=GOLD)
    yy = headline(d, 440, ["DOES THIS", "ACTUALLY"], "WORK?", True, 150)
    yy = sub(d, yy, "“Or is it just another thing I buy and quit?”", True, 44, 700, CREAM)
    sub(d, yy + 10, "A real question we got this month.", True, 30)
    footer(img, True, 1350 - 80)
    y.sticker(img, True, 190)
    return img.convert("RGB")


def s_quotes():
    canvas(1080, 1350)
    img = y.base(CREAM); d = ImageDraw.Draw(img)
    header(img, 4, TOTAL, False)
    yy = headline(d, 200, ["NO INVENTED", "REVIEWS."], "JUST THEIR WORDS.", False, 120)
    qs = [("RENATA", "runs in the morning", "I didn't feel the usual crash of energy mid-morning."),
          ("RITA", "every morning", "More energy and disposition. It's already part of my daily routine.")]
    yy += 55
    for who, note, q in qs:
        d.rounded_rectangle([M, yy, 1080 - M, yy + 10], radius=5, fill=GOLD)
        yy += 40
        d.text((M - 6, yy - 30), "“", font=y.anton(130), fill=CORAL)
        fq = y.inter(46, "SemiBold")
        for ln in y.wrap(d, q, fq, 1080 - 2 * M - 90):
            d.text((M + 90, yy), ln, font=fq, fill=INK); yy += 62
        d.text((M + 90, yy + 14), who, font=y.inter(28, "Bold"), fill=INK)
        d.text((M + 90 + d.textlength(who, font=y.inter(28, "Bold")) + 16, yy + 14), "· " + note,
               font=y.inter(28, "Regular"), fill=GRAY)
        yy += 105
    d.text((M, 1350 - 140), "Individual experiences. Results vary.", font=y.inter(24, "Regular"), fill=GRAY)
    footer(img, False, 1350 - 80)
    y.sticker(img, False, 190)
    return img.convert("RGB")


def s_review():
    canvas(1080, 1350)
    img = y.base(CREAM); d = ImageDraw.Draw(img)
    header(img, 6, TOTAL, False)
    yy = headline(d, 220, ["TRIED IT?", "TELL"], "AMAZON.", False, 170)
    yy = sub(d, yy, "An honest review helps a small, independent brand more than you'd think.", False, 40, 760, INK)
    sub(d, yy, "Good, bad, or in between.", False, 36)
    footer(img, False, 1350 - 80)
    y.sticker(img, False, 190)
    return img.convert("RGB")


def s_cta():
    canvas(1080, 1350)
    img = y.base(NAVY_DEEP); d = ImageDraw.Draw(img)
    header(img, 7, TOTAL, True)
    yy = headline(d, 170, ["THE 45-DAY PACK.", "ABOUT"], "$1.11 A MORNING.", True, 120)
    yy = sub(d, yy, "One scoop in the coffee you already make. Give someone better mornings this December.",
             True, 34, 470)
    y.battery(d, M, yy + 40, 210, 84, 0.95, CREAM, NAVY_DEEP)
    p = y.pack(360, -6)
    y.shadow(img, p, (1080 - p.width - 70, 1350 - p.height - 150))
    img.alpha_composite(p, (1080 - p.width - 70, 1350 - p.height - 150))
    footer(img, True, 1350 - 80)
    return img.convert("RGB")


# ── story (1080x1920, safe zone: top 270, bottom ~420) ───────────────────────
def story():
    canvas(1080, 1920)
    img = photo_base(DAY / "_sources/story_bg_higgsfield.png", (0.5, 0.5))
    d = ImageDraw.Draw(img)
    header(img, 0, 0, True, top=290, kicker="FROM LEO · BETTER DAYS")
    yy = headline(d, 360, ["STILL", "CRASHING"], "AT 2PM?", True, 170)
    yy = sub(d, yy, "Same spot I was in for years. The fix wasn't a second coffee.", True, 40, 700)
    py = yy + 60
    d.text((M, py), "WHAT GETS YOU THROUGH?", font=y.inter(28, "Bold"), fill=GOLD)
    for i, (k, opt) in enumerate([("A", "Lunch + a walk"), ("B", "Need something more")]):
        oy = py + 60 + i * 96
        d.rounded_rectangle([M, oy, M + 600, oy + 78], radius=39, outline=CREAM, width=3, fill=NAVY_DEEP)
        d.ellipse([M + 9, oy + 9, M + 69, oy + 69], fill=GOLD)
        d.text((M + 27, oy + 10), k, font=y.anton(44), fill=NAVY_DEEP)
        d.text((M + 92, oy + 18), opt, font=y.inter(34, "SemiBold"), fill=CREAM)
    d.text((M, py + 270), "Reply A or B. I read every one.", font=y.inter(30, "SemiBold"), fill=DIM)
    footer(img, True, py + 350)
    y.sticker(img, True, 200)
    return img.convert("RGB")


def main():
    slides = [
        s_photo(1, "img_09_power.png", (0.55, 0.5), ["STILL READING", "THE SAME"], "EMAIL.",
                "Third time. Nothing landing.", 0.15),
        s_photo(2, "img_13_power.png", (0.65, 0.5), ["YOU HAD A PLAN", "THIS MORNING."], "NOW IT'S 2:47PM.",
                "And the plan is gone.", 0.05),
        s_question(),
        s_quotes(),
        s_photo(5, "img_17_power.png", (0.35, 0.5), ["TWO YEARS IN.", "SAME"], "SCOOP.",
                "Leo still has it every morning, in the same coffee he already drinks. Not a pitch, just what he does.",
                0.8),
        s_review(),
        s_cta(),
    ]
    OUT.mkdir(parents=True, exist_ok=True)
    if OUT == DAY:
        prev = DAY / "_previous_media"; prev.mkdir(exist_ok=True)
        stamp = time.strftime("%Y%m%d-%H%M%S")
        for f in list(DAY.glob("carousel_*.jpg")) + [DAY / "story.jpg"]:
            if f.exists():
                shutil.move(str(f), prev / f"{stamp}_{f.name}")
    for i, s in enumerate(slides, 1):
        s.save(OUT / f"carousel_{i}.jpg", quality=92)
    story().save(OUT / "story.jpg", quality=92)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
