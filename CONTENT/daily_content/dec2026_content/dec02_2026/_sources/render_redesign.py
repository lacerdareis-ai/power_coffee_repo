#!/usr/bin/env python3
"""
Dec 2, 2026 redesign (Leo, 2026-12-01): the Dec 1 carousel (regenerated 16:52 version), redone in
Register B (navy/cream vintage athletic), plus a new design for the Dec 2 story.

Writes into the dec02_2026 folder:  carousel_1..7.jpg (1080x1350) and story.jpg (1080x1920).
Old files are moved to _previous_media/ first, never deleted.

  python3 render_redesign.py            # render into the day folder
  python3 render_redesign.py --preview  # render into ./_preview only
"""
import shutil, sys, time
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps

DAY = Path(__file__).resolve().parent.parent
KIT = Path.home() / "Documents/Claude/The_Power_Coffee/Sales_motor/00-Brand/brand_kit"
OUT = DAY / "_sources/_preview" if "--preview" in sys.argv else DAY

NAVY, NAVY_D, BLUE = (17, 58, 110), (10, 34, 66), (66, 158, 235)
CREAM, CREAM_D, GOLD = (238, 230, 202), (196, 188, 158), (212, 163, 58)
ANTON = str(KIT / "fonts/Anton-Regular.ttf")
INTER = str(KIT / "fonts/Inter-Variable.ttf")


def anton(size):
    return ImageFont.truetype(ANTON, size)


def inter(size, weight="Regular"):
    f = ImageFont.truetype(INTER, size)
    try:
        f.set_variation_by_name(weight)
    except Exception:
        pass
    return f


# ── images ───────────────────────────────────────────────────────────────────
def cover_fit(im, w, h, focus=(0.5, 0.5)):
    im = im.convert("RGB")
    s = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x = int((im.width - w) * focus[0]); y = int((im.height - h) * focus[1])
    return im.crop((x, y, x + w, y + h))


def halftone_duotone(im, shade=0.0, cell=5, dot_alpha=0.32):
    """Navy->cream duotone plus a fine newspaper dot layer (cell ~5px at 1080 wide)."""
    g = ImageOps.autocontrast(im.convert("L"), cutoff=1)
    if shade:
        g = g.point(lambda v: int(v * (1 - shade)))
    duo = ImageOps.colorize(g, NAVY_D, CREAM)
    w, h = g.size
    small = g.resize((w // cell + 1, h // cell + 1), Image.BOX)
    px = small.load()
    mask = Image.new("L", (w, h), 0)
    md = ImageDraw.Draw(mask)
    a = int(255 * dot_alpha)
    for j in range(small.height):
        for i in range(small.width):
            r = (1 - px[i, j] / 255) * cell * 0.62
            if r > 0.35:
                cx, cy = i * cell + cell / 2, j * cell + cell / 2
                md.ellipse([cx - r, cy - r, cx + r, cy + r], fill=a)
    return Image.composite(Image.new("RGB", (w, h), NAVY_D), duo, mask)


def load_cutout(path, height):
    im = Image.open(path).convert("RGBA")
    al = im.getchannel("A").point(lambda v: 0 if v < 60 else (255 if v > 200 else v))
    rgb = Image.composite(im.convert("RGB"), Image.new("RGB", im.size, 0), al.point(lambda v: 255 if v else 0))
    im = rgb.convert("RGBA"); im.putalpha(al)
    im = im.crop(al.getbbox())
    return im.resize((round(im.width * height / im.height), height), Image.LANCZOS)


# ── text ─────────────────────────────────────────────────────────────────────
def wrap(text, font, width, d):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    return lines


def tracked(d, xy, text, font, fill, track=3):
    x, y = xy
    for ch in text:
        d.text((x, y), ch, font=font, fill=fill)
        x += d.textlength(ch, font=font) + track
    return x


def tracked_len(d, text, font, track=3):
    return sum(d.textlength(c, font=font) + track for c in text) - track


def paragraph(d, x, y, text, font, fill, width, lh=1.38):
    step = round(font.size * lh)
    for ln in wrap(text, font, width, d):
        d.text((x, y), ln, font=font, fill=fill); y += step
    return y


def stripe(img, x, y, w, lines, size, pad=30):
    """Opaque navy 'jersey stripe' with Anton lines: first cream, rest border-blue."""
    d = ImageDraw.Draw(img)
    f = anton(size)
    step = round(size * 1.08)
    h = pad * 2 + step * len(lines) - round(size * 0.08)
    d.rectangle([x, y, x + w, y + h], fill=NAVY_D)
    d.rectangle([x, y, x + 10, y + h], fill=GOLD)
    ty = y + pad - round(size * 0.12)
    for i, ln in enumerate(lines):
        d.text((x + 44, ty), ln, font=f, fill=CREAM if i == 0 else BLUE)
        ty += step
    return y + h


def frame(img, inset=44):
    d = ImageDraw.Draw(img)
    W, H = img.size
    d.rectangle([inset, inset, W - inset, H - inset], outline=CREAM, width=3)
    d.rectangle([inset + 9, inset + 9, W - inset - 9, H - inset - 9], outline=NAVY_D, width=2)


def chrome(img, n, total, eyebrow, logo=True):
    d = ImageDraw.Draw(img)
    W, H = img.size
    # eyebrow tab top-left
    f = inter(24, "Bold")
    tw = tracked_len(d, eyebrow, f, 4)
    d.rectangle([44, 44, 44 + tw + 52, 100], fill=GOLD)
    tracked(d, (70, 58), eyebrow, f, NAVY_D, 4)
    # counter top-right
    c = f"{n:02d}/{total:02d}"
    cf = inter(24, "Bold")
    cw = tracked_len(d, c, cf, 3)
    d.rectangle([W - 44 - cw - 44, 44, W - 44, 100], fill=NAVY_D)
    tracked(d, (W - 44 - cw - 22, 58), c, cf, CREAM, 3)
    # footer
    tracked(d, (78, H - 104), "@POWERCOFFEE.OFC", inter(22, "SemiBold"), CREAM, 3)
    if logo:
        lg = load_cutout(KIT / "high_energy_guy_whitecolor.png", 118)
        img.paste(lg, (W - 78 - lg.width, H - 78 - lg.height - 6), lg)


# ── carousel ─────────────────────────────────────────────────────────────────
W, H, TOTAL = 1080, 1350, 7
IMG = KIT / "images"


def photo_slide(path, focus=(0.5, 0.5), shade=0.18):
    return halftone_duotone(cover_fit(Image.open(path), W, H, focus), shade=shade)


def photo_hook(n, path, focus, eyebrow, lines, sub, y0, size=110, shade=0.14):
    img = photo_slide(IMG / path, focus, shade)
    chrome(img, n, TOTAL, eyebrow)
    y = stripe(img, 44, y0, 992 - 44, lines, size)
    if sub:
        d = ImageDraw.Draw(img)
        f = inter(38, "SemiBold")
        ls = wrap(sub, f, 820, d)
        h = 60 + len(ls) * 52
        d.rectangle([44, y, 992, y + h], fill=CREAM)
        paragraph(d, 88, y + 28, sub, f, NAVY_D, 820, 1.37)
    frame(img)
    return img


def flat(n, eyebrow, color=NAVY):
    img = Image.new("RGB", (W, H), color)
    d = ImageDraw.Draw(img)
    for yy in range(0, H, 14):
        for xx in range((yy // 14 % 2) * 7, W, 14):
            d.ellipse([xx, yy, xx + 3, yy + 3], fill=tuple(min(255, c + 6) for c in color))
    return img, d


def slide_question():
    img, d = flat(3, "REAL QUESTION", NAVY)
    chrome(img, 3, TOTAL, "REAL QUESTION", logo=False)
    tracked(d, (88, 200), "WE GOT THIS ONE THIS MONTH:", inter(26, "Bold"), CREAM_D, 4)
    d.text((70, 230), "\u201C", font=anton(260), fill=GOLD)
    y = stripe(img, 44, 470, 992 - 44, ["DOES THIS", "ACTUALLY WORK?"], 112)
    paragraph(d, 88, y + 50, "\u201COr is it just another thing I buy and quit?\u201D", inter(46, "SemiBold"), CREAM, 600, 1.3)
    m = load_cutout(KIT / "mascot_poses/pose_skeptical.png", 380)
    img.paste(m, (W - 70 - m.width, H - 110 - m.height), m)
    tracked(d, (88, H - 230), "FAIR. HERE'S WHAT WE KNOW  \u2192", inter(26, "Bold"), GOLD, 4)
    frame(img)
    return img


def slide_two_quotes():
    img = Image.new("RGB", (W, H), NAVY_D)
    ph = halftone_duotone(cover_fit(Image.open(IMG / "img_14_power.png"), W, 420, (0.5, 0.6)), shade=0.05)
    img.paste(ph, (0, 0))
    d = ImageDraw.Draw(img)
    chrome(img, 4, TOTAL, "IN THEIR WORDS")
    y = stripe(img, 44, 330, 992 - 44, ["NO INVENTED REVIEWS.", "NO MADE-UP RATINGS."], 82)
    qs = [("RENATA", "runs in the morning", "I didn't feel the usual crash of energy mid-morning."),
          ("RITA", "every morning", "More energy and disposition. It's already part of my daily routine.")]
    cy = y + 40
    for who, note, q in qs:
        d.text((80, cy - 18), "\u201C", font=anton(150), fill=GOLD)
        qy = paragraph(d, 180, cy + 6, q, inter(40, "SemiBold"), CREAM, 780, 1.34)
        nf = inter(24, "Bold"); nw = tracked_len(d, who, nf, 4)
        d.rectangle([180, qy + 14, 180 + nw + 44, qy + 62], fill=BLUE)
        tracked(d, (202, qy + 26), who, nf, NAVY_D, 4)
        d.text((180 + nw + 68, qy + 22), note, font=inter(26, "Regular"), fill=CREAM_D)
        cy = qy + 120
    d.text((80, H - 150), "Individual experiences. Results vary.", font=inter(22, "Regular"), fill=CREAM_D)
    frame(img)
    return img


def slide_review():
    img, d = flat(6, "SMALL BRAND ASK", NAVY)
    chrome(img, 6, TOTAL, "SMALL BRAND ASK", logo=False)
    y = stripe(img, 44, 300, 992 - 44, ["TRIED IT?", "TELL AMAZON."], 130)
    paragraph(d, 88, y + 60, "An honest review helps a small, independent brand more than you'd think.",
              inter(42, "SemiBold"), CREAM, 600, 1.34)
    tracked(d, (88, y + 330), "GOOD, BAD, OR IN BETWEEN.", inter(28, "Bold"), GOLD, 4)
    m = load_cutout(KIT / "mascot_poses/pose_shouting_cutout.png", 420)
    img.paste(m, (W - 60 - m.width, H - 100 - m.height), m)
    frame(img)
    return img


def slide_cta():
    img = Image.new("RGB", (W, H), NAVY_D)
    d = ImageDraw.Draw(img)
    d.ellipse([200, 430, 880, 1040], fill=NAVY)
    chrome(img, 7, TOTAL, "BEST VALUE", logo=False)
    y = stripe(img, 44, 140, 992 - 44, ["THE 45-DAY PACK.", "ABOUT $1.11 A MORNING."], 96)
    d.text((88, y + 26), "One scoop in the coffee you already make.", font=inter(36, "SemiBold"), fill=CREAM)
    bag = load_cutout(KIT / "cutouts/frente.png", 500)
    bag = bag.crop((max(0, bag.width // 2 - 330), 0, min(bag.width, bag.width // 2 + 330), bag.height))
    img.paste(bag, ((W - bag.width) // 2 - 60, 520), bag)
    m = load_cutout(KIT / "mascot_poses/pose_pointing_cutout.png", 330)
    img.paste(m, (W - 100 - m.width, 700), m)
    gy = 1040
    tracked(d, (88, gy), "GIFT IDEA", inter(26, "Bold"), GOLD, 4)
    d.text((88, gy + 38), "Give someone better mornings this December.", font=inter(32, "Regular"), fill=CREAM)
    by = 1150
    bf = inter(30, "Bold")
    t1 = "THEPOWERCOFFEE.COM"; w1 = tracked_len(d, t1, bf, 3)
    d.rounded_rectangle([88, by, 88 + w1 + 64, by + 74], radius=37, fill=GOLD)
    tracked(d, (120, by + 20), t1, bf, NAVY_D, 3)
    t2 = "ALSO ON AMAZON"; x2 = 88 + w1 + 64 + 22; w2 = tracked_len(d, t2, bf, 3)
    d.rounded_rectangle([x2, by, x2 + w2 + 64, by + 74], radius=37, outline=CREAM, width=3)
    tracked(d, (x2 + 32, by + 20), t2, bf, CREAM, 3)
    frame(img)
    return img


# ── story ────────────────────────────────────────────────────────────────────
def story():
    SW, SH = 1080, 1920
    img = halftone_duotone(cover_fit(Image.open(DAY / "_sources/story_bg_higgsfield.png"), SW, SH, (0.5, 0.5)),
                           shade=0.22, cell=5)
    d = ImageDraw.Draw(img)
    # top safe zone ~270px: keep text below it
    f = inter(26, "Bold")
    t = "FROM LEO, FOUNDER"; tw = tracked_len(d, t, f, 4)
    d.rectangle([65, 290, 65 + tw + 52, 346], fill=GOLD)
    tracked(d, (91, 303), t, f, NAVY_D, 4)
    y = stripe(img, 65, 366, SW - 130, ["STILL CRASHING", "AT 2PM?"], 138)
    d.rectangle([65, y, SW - 65, y + 160], fill=CREAM)
    paragraph(d, 109, y + 30, "Same spot I was in for years. The fix wasn't a second coffee.",
              inter(38, "SemiBold"), NAVY_D, SW - 240, 1.3)
    # reply poll card
    py = 1040
    d.rectangle([65, py, 760, py + 330], fill=NAVY_D)
    d.rectangle([65, py, 760, py + 8], fill=BLUE)
    tracked(d, (105, py + 40), "WHAT GETS YOU THROUGH?", inter(26, "Bold"), GOLD, 4)
    for i, (k, opt) in enumerate([("A", "Lunch + a walk"), ("B", "Need something more")]):
        oy = py + 100 + i * 100
        d.rounded_rectangle([105, oy, 720, oy + 80], radius=40, fill=NAVY)
        d.ellipse([113, oy + 8, 177, oy + 72], fill=CREAM)
        d.text((133, oy + 14), k, font=anton(44), fill=NAVY_D)
        d.text((200, oy + 18), opt, font=inter(36, "SemiBold"), fill=CREAM)
    m = load_cutout(KIT / "mascot_poses/pose_skeptical.png", 380)
    img.paste(m, (SW - 30 - m.width, py - 20), m)
    tracked(d, (105, py + 345), "REPLY A OR B  ·  I READ EVERY ONE", inter(24, "Bold"), CREAM, 3)  # y = py+352
    # CTA just above the bottom safe zone (~420px)
    by = 1440
    bf = inter(30, "Bold")
    t1 = "THEPOWERCOFFEE.COM"; w1 = tracked_len(d, t1, bf, 3)
    d.rounded_rectangle([65, by, 65 + w1 + 64, by + 74], radius=37, fill=GOLD)
    tracked(d, (97, by + 20), t1, bf, NAVY_D, 3)
    t2 = "ALSO ON AMAZON"; x2 = 65 + w1 + 64 + 20; w2 = tracked_len(d, t2, bf, 3)
    d.rounded_rectangle([x2, by, x2 + w2 + 64, by + 74], radius=37, outline=CREAM, width=3, fill=NAVY_D)
    tracked(d, (x2 + 32, by + 20), t2, bf, CREAM, 3)
    return img


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    slides = [
        photo_hook(1, "img_09_power.png", (0.5, 0.5), "SOUND FAMILIAR?", ["STILL READING", "THE SAME EMAIL."],
                   "Third time. Nothing landing.", 720, 112),
        photo_hook(2, "img_13_power.png", (0.6, 0.5), "2:47 PM", ["YOU HAD A PLAN", "THIS MORNING."],
                   "Now it's 2:47pm. The plan is gone.", 250, 108),
        slide_question(),
        slide_two_quotes(),
        photo_hook(5, "img_17_power.png", (0.4, 0.5), "LEO \u00b7 FOUNDER", ["TWO YEARS IN.", "SAME SCOOP."],
                   "Still every morning, in the same coffee he already drinks. Not a pitch, just what he does.", 600, 112),
        slide_review(),
        slide_cta(),
    ]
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
