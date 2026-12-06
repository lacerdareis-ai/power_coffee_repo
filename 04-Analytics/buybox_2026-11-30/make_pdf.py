#!/usr/bin/env python3
"""Render the 1,000 US shoppers analysis (sim_results.json) as a 4-page Letter PDF with Pillow.
Usage: python3 make_pdf.py  ->  Power_Coffee_1000_US_Shoppers.pdf next to this file
"""
import json
import sys
from pathlib import Path
from PIL import Image, ImageDraw

sys.path.insert(0, str(Path.home() / "power_coffee_bot/sales_motor/custom_carousels"))
import nov27_your_day as y  # noqa: E402  (brand fonts)

HERE = Path(__file__).parent
D = json.loads((HERE / "sim_results.json").read_text())
W, H, M = 1275, 1650, 90          # US Letter at 150 dpi
NAVY, INK, DIM, LINE = (16, 27, 51), (30, 36, 48), (110, 118, 132), (222, 226, 232)
GOLD, GREEN, AMBER, RED, BLUE, SOFT = (214, 150, 20), (16, 150, 105), (222, 140, 20), (210, 60, 60), (59, 110, 220), (245, 247, 250)


def F(s, w="Regular"):
    return y.inter(s, w)


def col(v):
    return GREEN if v >= 60 else AMBER if v >= 40 else RED


class Page:
    def __init__(self, n, title):
        self.img = Image.new("RGB", (W, H), "white")
        self.d = ImageDraw.Draw(self.img)
        self.d.rectangle([0, 0, W, 16], fill=GOLD)
        self.d.text((M, 46), "THE POWER COFFEE · 1,000 US SHOPPERS", font=F(20, "Bold"), fill=DIM)
        self.d.text((W - M, 46), f"Nov 30, 2026 · page {n}/4", font=F(20), fill=DIM, anchor="ra")
        self.d.text((M, 84), title, font=y.anton(54), fill=NAVY)
        self.y = 170
        self.d.line([M, H - 70, W - M, H - 70], fill=LINE, width=2)
        self.d.text((M, H - 55), "Simulation model, not a survey. It shows where demand breaks, not whether it exists. "
                    "Source: sim_1000.py v2.", font=F(17), fill=DIM)

    def h(self, t, size=28):
        self.d.text((M, self.y), t, font=F(size, "Bold"), fill=INK)
        self.y += size + 14

    def p(self, t, size=21, fill=INK, width=None, x=None, gap=8):
        x = M if x is None else x
        for ln in y.wrap(self.d, t, F(size), width or (W - 2 * M)):
            self.d.text((x, self.y), ln, font=F(size), fill=fill)
            self.y += size + gap
        self.y += 6

    def hbars(self, rows, maxv, x0=None, label_w=330, bar_w=None, fmt="{}", color=None, row_h=40):
        x0 = M if x0 is None else x0
        bar_w = bar_w or (W - 2 * M - label_w - 70)
        for lab, v in rows:
            c = color(v) if callable(color) else (color or BLUE)
            self.d.text((x0, self.y + 6), lab, font=F(20), fill=INK)
            bx = x0 + label_w
            self.d.rounded_rectangle([bx, self.y + 6, bx + bar_w, self.y + 28], radius=6, fill=SOFT)
            ln = max(4, int(bar_w * min(v, maxv) / maxv))
            self.d.rounded_rectangle([bx, self.y + 6, bx + ln, self.y + 28], radius=6, fill=c)
            self.d.text((bx + ln + 10, self.y + 4), fmt.format(v), font=F(20, "Bold"), fill=INK)
            self.y += row_h
        self.y += 10

    def box(self, x, yy, w, h, label, value, sub, vcol=NAVY):
        self.d.rounded_rectangle([x, yy, x + w, yy + h], radius=14, fill=SOFT, outline=LINE, width=2)
        self.d.text((x + 20, yy + 16), label.upper(), font=F(16, "Bold"), fill=DIM)
        self.d.text((x + 20, yy + 42), value, font=F(40, "Bold"), fill=vcol)
        self.d.text((x + 20, yy + 96), sub, font=F(17), fill=DIM)


def page1():
    pg = Page(1, "BUYABLE SCORE")
    u, w = D["buyable"]["usa"], D["buyable"]["warm"]
    sc = {s["name"]: s for s in D["scenarios"]}
    d = pg.d
    d.rounded_rectangle([M, pg.y, W - M, pg.y + 300], radius=18, fill=SOFT, outline=col(u["score"]), width=4)
    d.text((M + 40, pg.y + 30), "USA · 1,000 COFFEE DRINKERS", font=F(20, "Bold"), fill=DIM)
    d.text((M + 40, pg.y + 60), str(u["score"]), font=y.anton(150), fill=col(u["score"]))
    d.text((M + 40 + d.textlength(str(u["score"]), font=y.anton(150)) + 14, pg.y + 160), "/100", font=F(34), fill=DIM)
    d.text((M + 40, pg.y + 232), u["band"].upper(), font=F(22, "Bold"), fill=col(u["score"]))
    d.text((M + 40, pg.y + 262), f'range {u["range"]["lo"]}–{u["range"]["hi"]} over 50 reruns', font=F(18), fill=DIM)
    yy = pg.y + 40
    for lab, v, wt in [("Demand", u["demand"], "30%"), ("Price fit", u["price"], "20%"), ("Repeat", u["repeat"], "20%"),
                       ("Trust", u["trust"], "20%"), ("Caffeine fit", u["caffeine"], "10%")]:
        x0 = 600
        d.text((x0, yy), f"{lab} ({wt})", font=F(20), fill=INK)
        d.rounded_rectangle([x0 + 200, yy + 4, x0 + 480, yy + 24], radius=6, fill="white")
        d.rounded_rectangle([x0 + 200, yy + 4, x0 + 200 + int(280 * v / 100), yy + 24], radius=6, fill=col(v))
        d.text((x0 + 495, yy), str(v), font=F(20, "Bold"), fill=INK)
        yy += 46
    pg.y += 330
    bw = (W - 2 * M - 40) // 3
    pg.box(M, pg.y, bw, 130, "Warm network", str(w["score"]), w["band"], col(w["score"]))
    pg.box(M + bw + 20, pg.y, bw, 130, "With 50+ reviews", str(sc["50+ reviews (Vine)"]["score"]), sc["50+ reviews (Vine)"]["band"],
           col(sc["50+ reviews (Vine)"]["score"]))
    pg.box(M + 2 * (bw + 20), pg.y, bw, 130, "Every fix combined", str(sc["All of these"]["score"]), sc["All of these"]["band"],
           col(sc["All of these"]["score"]))
    pg.y += 170
    pg.h("How the score works")
    pg.p("Buyable Score (0–100) = 30% demand + 20% price fit + 20% repeat + 20% trust + 10% caffeine fit.", 20)
    pg.p("Demand: share who would probably or definitely buy (50%+ = full marks). Price fit: share whose budget "
         "per scoop covers the offer. Repeat: share who reorder after the first bag (50%+ = full marks). Trust: share "
         "not held back by 5 reviews / an unknown brand. Caffeine fit: share who stay under 400 mg/day with their own coffee.", 19, DIM)
    pg.p("Bands: under 40 hard to sell · 40–59 sellable with work · 60–79 buyable · 80+ easy buy.", 19, DIM)
    pg.y += 10
    pg.h("Key findings")
    r = D["rob"]
    for t in [
        f'Across the US, about {r["t2b"]["mean"]}% would buy (warm network {w["t2b"]}%). Expected trial ~{r["trial"]["mean"]}%: '
        f'about {r["trial"]["mean"] * 10} of 1,000 actually buy.',
        f'People who try it come back: repeat ~{r["repeat"]["mean"]}% (real first-sales result ~35%). That is the strongest part of the score.',
        f'Price is the #1 objection nationally ({D["objections"][0]["n"]}), then reviews ({D["objections"][1]["n"]}). '
        f'Only {[p for p in D["price"] if p["price"] == "$18.90"][0]["would_pay_pct"]}% budget $1.26 a scoop.',
        "50+ Amazon reviews is the one fix that makes it buyable: would-buy 15% → 34%, score 45 → 64.",
        "Best shopper types: people who train (60) and founders / side hustlers (59). Skip 55+, light drinkers and students in paid ads.",
    ]:
        d.ellipse([M, pg.y + 9, M + 10, pg.y + 19], fill=GOLD)
        pg.p(t, 21, x=M + 26, width=W - 2 * M - 26)
    return pg.img


def page2():
    pg = Page(2, "WHO WANTS IT")
    pg.h("Buyable Score by shopper type")
    pg.p("Green 60+ buyable · amber 40–59 sellable with work · red under 40", 18, DIM)
    pg.hbars([(s["segment"], s["score"]) for s in D["segments"]], 100, color=col)
    pg.h("Would buy (%) and trial (%), by shopper type")
    d = pg.d
    cols = [M, M + 420, M + 600, M + 760, M + 900]
    for i, hd in enumerate(["Shopper type", "Shoppers", "Would buy", "Trial", "Score"]):
        d.text((cols[i], pg.y), hd.upper(), font=F(16, "Bold"), fill=DIM)
    pg.y += 34
    for s in D["segments"]:
        d.line([M, pg.y - 6, W - M, pg.y - 6], fill=LINE)
        for i, v in enumerate([s["segment"], s["n"], f'{s["t2b"]}%', f'{s["trial"]}%', s["score"]]):
            d.text((cols[i], pg.y), str(v), font=F(20, "Bold" if i == 4 else "Regular"),
                   fill=col(s["score"]) if i == 4 else INK)
        pg.y += 38
    pg.y += 24
    pg.h("By region")
    pg.hbars([(f'{r["region"]} ({r["n"]})', r["score"]) for r in D["regions"]], 100, color=col,
             fmt="{}")
    pg.p(" · ".join(f'{r["region"]}: {r["t2b"]}% would buy' for r in D["regions"]), 19, DIM)
    pg.p("The Northeast is ahead because that's where people already know you. The West is ahead on budget and wellness "
         "interest. The South and Midwest are more price-sensitive.", 19, DIM)
    pg.y += 10
    pg.h("Purchase intent (number of the 1,000)")
    pg.hbars([(i["k"], i["n"]) for i in D["intent"]], max(i["n"] for i in D["intent"]),
             color=lambda v: GOLD, row_h=36)
    return pg.img


def page3():
    pg = Page(3, "WHY YES, WHY NO")
    no = D["objections"]
    tot = sum(o["n"] for o in no)
    pg.h(f"Why people say no (main objection among the {tot} who would not buy)")
    pg.hbars([(o["k"], o["n"]) for o in no], no[0]["n"], color=lambda v: RED if v == no[0]["n"] else AMBER if v == no[1]["n"] else DIM,
             label_w=400)
    pg.h("Why buyers say yes")
    pg.hbars([(o["k"], o["n"]) for o in D["draws"]], D["draws"][0]["n"], color=GREEN, label_w=400)
    pg.h("First choice side by side")
    pg.p("Plain coffee is the real competitor.", 18, DIM)
    pg.hbars([(c["k"], c["n"]) for c in D["choice"]], D["choice"][0]["n"],
             color=lambda v: BLUE, label_w=400)
    pg.h("Price sensitivity, 15-scoop bag (% whose budget covers it)")
    pg.hbars([(f'{p["price"]}  (${p["pps"]:.2f}/scoop)', p["would_pay_pct"]) for p in D["price"]], 100,
             color=lambda v: GOLD, fmt="{}%", label_w=400)
    pk = {p["k"]: p["n"] for p in D["packs"]}
    tb = sum(pk.values())
    pg.p(f'Pack chosen by would-buyers: 15-day {pk.get("15-day", 0)} ({round(100 * pk.get("15-day", 0) / tb)}%) · '
         f'45-day {pk.get("45-day", 0)} ({round(100 * pk.get("45-day", 0) / tb)}%).  Buyers\' channel: website '
         f'{D["channel"]["website"]}% · Amazon {D["channel"]["amazon"]}%.  Over 400 mg/day with their own coffee: '
         f'{round(100 * D["base"]["over_fda_limit"] / D["base"]["n"])}%.', 19, DIM)
    return pg.img


def page4():
    pg = Page(4, "WHAT MOVES THE SCORE")
    pg.h("Same 1,000 US shoppers, only the offer changes (average of 10 reruns)")
    d = pg.d
    cols = [M, M + 400, M + 580, M + 730, M + 880]
    for i, hd in enumerate(["Offer", "Would buy", "Repeat", "Score", "Band"]):
        d.text((cols[i], pg.y), hd.upper(), font=F(16, "Bold"), fill=DIM)
    pg.y += 34
    for s in D["scenarios"]:
        d.line([M, pg.y - 6, W - M, pg.y - 6], fill=LINE)
        for i, v in enumerate([s["name"], f'{s["t2b"]}%', f'{s["repeat"]}%', s["score"], s["band"]]):
            d.text((cols[i], pg.y), str(v), font=F(20, "Bold" if i == 3 else "Regular"),
                   fill=col(s["score"]) if i in (3, 4) else INK)
        pg.y += 40
    pg.y += 20
    pg.hbars([(s["name"], s["score"]) for s in D["scenarios"]], 100, color=col, label_w=330)
    pg.h("Verdict")
    for b, t in [
        ("Nationally it's sellable with work (46/100). ", "Among strangers only ~15% would buy, against 31% in your warm network "
         "(score 60). The product isn't the problem: strangers have never heard of you and see 5 reviews. People who try it reorder at ~35%."),
        ("Price is the #1 objection nationally, reviews #2. ", "Only 35% of US coffee drinkers budget $1.26 a scoop. "
         "Lead with the 45-day pack ($1.11) and \"about $1 a morning\" outside Massachusetts. 55% would just keep plain coffee."),
        ("Reviews make it buyable. ", "50+ reviews takes the score from 45 to 64 and more than doubles would-buy (15% → 34%). "
         "All fixes combined reach 71. FBA, half-scoop guidance and a $44.90 pack add ~2 points each on their own."),
        ("Where to aim outside your network: ", "people who train (60) and founders / side hustlers (59), then busy "
         "professionals (53). Start in the Northeast and the West. Skip 55+, light drinkers and students in paid ads."),
    ]:
        d.text((M, pg.y), b, font=F(21, "Bold"), fill=NAVY)
        pg.y += 30
        pg.p(t, 20, INK)
    pg.h("Method and limits", 24)
    pg.p("1,000 synthetic US adults who drink coffee at least weekly, weighted by Census region (South 38%, West 24%, "
         "Midwest 21%, Northeast 17%) across 8 shopper types, each with their own coffee habit, caffeine sensitivity, "
         "budget per scoop, 2pm fatigue, reliance on reviews and channel. ~1 in 70 already knows the brand. Offer as sold "
         "today: $18.90 / 15 scoops, $49.90 / 45, ~175 mg caffeine, 5 Amazon reviews. Repeat tuned to the real ~35%. "
         "Segment shares, budgets and score weights are assumptions, not survey data; competitor prices from the Nov 30 "
         "competitor monitor and the earlier dashboard.", 17, DIM, gap=6)
    return pg.img


def main():
    pages = [page1(), page2(), page3(), page4()]
    out = HERE / "Power_Coffee_1000_US_Shoppers.pdf"
    pages[0].save(out, "PDF", resolution=150, save_all=True, append_images=pages[1:])
    for i, p in enumerate(pages, 1):
        p.resize((W // 2, H // 2)).save(Path(sys.argv[1]) / f"_preview_p{i}.jpg", quality=80) if len(sys.argv) > 1 else None
    print("wrote", out)


if __name__ == "__main__":
    main()
