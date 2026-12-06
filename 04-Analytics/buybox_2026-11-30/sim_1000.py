#!/usr/bin/env python3
"""1,000-shopper simulation for The Power Coffee, USA-wide (2026-11-30, v2).

Agent-based model. 1,000 synthetic US coffee drinkers (adults who drink coffee at least
weekly; the product is a coffee booster, so non-coffee drinkers are left out). Each is
placed in a Census region (NE 17%, MW 21%, S 38%, W 24%) and a shopper segment with its
own coffee habit, caffeine sensitivity, budget per scoop, 2pm fatigue, reliance on reviews
and channel. A small share already knows the brand (Leo's network, mostly in the Northeast:
Brazilian community in MA, Cape Cod / Martha's Vineyard, LinkedIn).

A second run, "warm network", uses the mix of today's real buyers, for comparison.

Product facts (PRODUCT.md, verified 2026-10-09):
  15-day bag $18.90, 15 scoops ($1.26/scoop) | 45-day pack $49.90 ($1.11/scoop)
  ~175 mg natural caffeine per scoop, added to the coffee you already drink
  Amazon: 3.9 stars from 5 reviews
Calibration: repeat after first bag ~35% (real first-sales result).

BUYABLE SCORE (0-100) = 30% demand + 20% price fit + 20% repeat + 20% trust + 10% caffeine fit
  demand       = would-buy (top-2 box) %, 50% or more = full marks
  price fit    = % whose budget per scoop covers the offer
  repeat       = repeat after first bag %, 50% or more = full marks
  trust        = % not held back by the review count / unknown brand
  caffeine fit = % who stay under 400 mg/day with their own coffee
  Bands: <40 hard to sell, 40-59 sellable with work, 60-79 buyable, 80+ easy buy.
It is a model, not a survey. It shows where demand breaks, not whether it exists.
Usage: python3 sim_1000.py  ->  writes sim_results.json next to this file
"""
import json
import math
import random
from pathlib import Path

N = 1000
RERUNS = 50
FDA_DAILY_MG = 400

# segment: (share, warm_trust, wtp/scoop, fatigue, cups/day, caffeine sensitivity,
#           review dependence, clean-label interest, amazon share)
US_SEGMENTS = {
    "Busy professional":          (0.20, 0.15, 1.30, 0.66, 2.5, 0.40, 0.65, 0.40, 0.60),
    "Older coffee drinker (55+)": (0.22, 0.15, 0.90, 0.45, 2.4, 0.60, 0.55, 0.25, 0.45),
    "Busy parent":                (0.15, 0.15, 1.05, 0.74, 2.2, 0.45, 0.60, 0.35, 0.60),
    "Trains / fitness":           (0.10, 0.15, 1.40, 0.60, 2.0, 0.30, 0.60, 0.75, 0.60),
    "Light coffee drinker":       (0.10, 0.15, 0.90, 0.45, 0.9, 0.55, 0.60, 0.40, 0.55),
    "Wellness shopper":           (0.09, 0.15, 1.40, 0.50, 1.4, 0.60, 0.75, 0.70, 0.70),
    "Student / young adult":      (0.08, 0.10, 0.70, 0.65, 1.6, 0.35, 0.70, 0.35, 0.75),
    "Founder / side hustle":      (0.06, 0.15, 1.40, 0.70, 2.8, 0.30, 0.55, 0.45, 0.55),
}
WARM_SEGMENTS = {
    "Brazilian community (MA)":   (0.17, 0.80, 1.30, 0.62, 2.3, 0.35, 0.25, 0.45, 0.15),
    "Busy professional":          (0.16, 0.35, 1.35, 0.68, 2.6, 0.40, 0.65, 0.40, 0.55),
    "Trains / fitness":           (0.12, 0.40, 1.45, 0.60, 2.0, 0.30, 0.55, 0.75, 0.50),
    "Busy parent":                (0.13, 0.35, 1.05, 0.75, 2.2, 0.45, 0.60, 0.35, 0.55),
    "Founder / side hustle":      (0.09, 0.50, 1.50, 0.70, 2.8, 0.30, 0.45, 0.45, 0.40),
    "Cape Cod / MV local":        (0.08, 0.60, 1.25, 0.55, 2.0, 0.45, 0.35, 0.40, 0.20),
    "Wellness shopper":           (0.10, 0.20, 1.40, 0.50, 1.4, 0.60, 0.75, 0.70, 0.70),
    "Older coffee drinker (55+)": (0.08, 0.30, 0.90, 0.45, 2.4, 0.65, 0.55, 0.25, 0.45),
    "Student / young adult":      (0.07, 0.15, 0.70, 0.65, 1.6, 0.35, 0.70, 0.35, 0.75),
}
# region: (share of US adults, budget multiplier, chance a shopper already knows the brand)
REGIONS = {"Northeast": (0.17, 1.08, 0.04), "Midwest": (0.21, 0.94, 0.004),
           "South": (0.38, 0.95, 0.006), "West": (0.24, 1.08, 0.005)}

ALTS = {  # alternative: (price per serving, appeal 0-1, review trust 0-1)
    "Regular coffee only":          (0.35, 0.50, 1.0),
    "Everyday Dose":                (1.50, 0.62, 0.90),
    "RYZE":                         (0.90, 0.52, 0.92),   # $27 bag, BF promo (competitor monitor, Nov 30)
    "Four Sigmatic Protein Coffee": (1.40, 0.55, 0.85),   # new, $21
    "Om coffee booster":            (0.83, 0.48, 0.60),
}

BASE_OFFER = dict(price15=18.90, price45=49.90, caffeine=175, reviews=5, rating=3.9,
                  half_scoop_msg=False, prime=False)


def clamp(x, lo=0.0, hi=1.0):
    return max(lo, min(hi, x))


def make_people(rng, market):
    segs = US_SEGMENTS if market == "usa" else WARM_SEGMENTS
    names = list(segs)
    weights = [segs[s][0] for s in names]
    rnames = list(REGIONS)
    rweights = [REGIONS[r][0] for r in rnames] if market == "usa" else [1, 0, 0, 0]
    people = []
    for _ in range(N):
        seg = rng.choices(names, weights)[0]
        region = rng.choices(rnames, rweights)[0]
        _, trust, wtp, fat, cups, sens, revdep, clean, amz = segs[seg]
        _, wmult, know = REGIONS[region]
        knows = market == "usa" and rng.random() < know
        if knows:  # already in Leo's orbit: behaves like the warm network
            trust, revdep, amz = 0.70, revdep * 0.5, 0.2
        cups_n = max(0, round(rng.gauss(cups, 1.0)))
        if market == "usa" and seg != "Light coffee drinker":
            cups_n = max(1, cups_n)
        people.append(dict(
            seg=seg, region=region, knows=knows,
            trust=clamp(rng.gauss(trust, 0.15)),
            wtp=max(0.3, rng.lognormvariate(math.log(wtp * (wmult if market == "usa" else 1)), 0.30)),
            fatigue=clamp(rng.gauss(fat, 0.18)),
            cups=cups_n,
            own_mg=cups_n * rng.uniform(80, 120),
            sens=clamp(rng.gauss(sens, 0.18)),
            revdep=clamp(rng.gauss(revdep, 0.15)),
            clean=clamp(rng.gauss(clean, 0.18)),
            amazon=rng.random() < amz,
            skeptic=clamp(rng.gauss(0.45, 0.2)),
        ))
    return people


def evaluate(p, o, rng):
    pps15, pps45 = o["price15"] / 15, o["price45"] / 45
    big = p["wtp"] * 45 >= o["price45"] and rng.random() < 0.25 + 0.35 * p["trust"]
    best_pps = pps45 if big else pps15
    dose = o["caffeine"] * (0.5 if o["half_scoop_msg"] and p["sens"] > 0.5 else 1)
    total_mg = p["own_mg"] + dose

    price_pen = clamp((best_pps - p["wtp"]) / p["wtp"] * 1.4, 0, 1.2)
    caf_pen = p["sens"] * clamp((total_mg - FDA_DAILY_MG) / 250, 0, 1) * 1.3 if total_mg > FDA_DAILY_MG else 0.0
    rev_trust = clamp(math.log10(o["reviews"] + 1) / 2.3) * (o["rating"] / 5)
    trust = p["trust"] * (0.3 if p["amazon"] else 1.0) + (1 - p["trust"]) * rev_trust
    review_pen = p["revdep"] * (1 - rev_trust) * (0.9 if p["amazon"] else 0.35)
    if p["amazon"] and o["prime"]:
        review_pen *= 0.8
    no_coffee = 0.6 if p["cups"] == 0 else 0
    need = p["fatigue"]
    draw_coffee = 0.25 if p["cups"] >= 1 else 0
    draw_clean = p["clean"] * 0.25

    u = (-0.85 + 1.3 * need + draw_coffee + draw_clean + 0.6 * trust
         - price_pen - caf_pen - review_pen - no_coffee - 0.35 * p["skeptic"] + rng.gauss(0, 0.25))
    score = 1 / (1 + math.exp(-2.2 * u))

    pens = {"Price per scoop": price_pen, "Too much caffeine with my coffee": caf_pen,
            "Few reviews / unknown brand": review_pen, "Doesn't drink coffee daily": no_coffee,
            "Not tired enough to need it": max(0, 0.45 - need)}
    objection = max(pens, key=pens.get)
    draws = {"Adds to the coffee I already drink": draw_coffee + 0.01, "Beats my 2pm slump": need * 0.4,
             "Clean label (sugar & lactose free)": draw_clean,
             "I trust Leo / know the brand": p["trust"] * 0.35 * (0 if p["amazon"] else 1)}
    draw = max(draws, key=draws.get)

    opts = {"Power Coffee": u + 0.1}
    for name, (pps, appeal, rt) in ALTS.items():
        a_pen = clamp((pps - p["wtp"]) / p["wtp"] * 1.4, 0, 1.2)
        a_caf = 0 if name == "Regular coffee only" else (0.1 if name == "Om coffee booster" else 0.05)
        base = (-0.55 + 1.3 * need * (0.4 if name == "Regular coffee only" else 0.9) + appeal
                - a_pen - a_caf - p["revdep"] * (1 - rt) * 0.5 - 0.35 * p["skeptic"]
                + (0.5 if name == "Regular coffee only" else 0) + rng.gauss(0, 0.25))
        if name == "Regular coffee only" and p["cups"] == 0:
            base -= 1
        opts[name] = base
    choice = max(opts, key=opts.get)
    return dict(s=score, obj=objection, draw=draw, choice=choice, pack="45-day" if big else "15-day",
                mg=total_mg, price_ok=p["wtp"] >= best_pps, trust_ok=review_pen < 0.25)


def pct(a, b):
    return round(100 * a / b) if b else 0


def run(o, seed, market="usa"):
    rng = random.Random(seed)
    ppl = make_people(rng, market)
    res = [evaluate(p, o, rng) for p in ppl]
    trial_idx = [i for i, r in enumerate(res)
                 if rng.random() < (0.45 if r["s"] >= 0.6 else 0.08 if r["s"] >= 0.4 else 0)]
    rep_idx = []
    for i in trial_idx:
        p, r = ppl[i], res[i]
        caf_ok = r["mg"] <= FDA_DAILY_MG or p["sens"] < 0.35
        pr = 0.25 * p["fatigue"] + (0.10 if caf_ok else -0.10) + (0.08 if p["wtp"] >= 1.11 else -0.05) \
            + (0.06 if not p["amazon"] else 0)
        if rng.random() < clamp(pr):
            rep_idx.append(i)
    return dict(people=ppl, res=res, trial_idx=trial_idx, rep_idx=rep_idx,
                t2b=sum(1 for r in res if r["s"] >= 0.6), pc=sum(1 for r in res if r["choice"] == "Power Coffee"))


def components(ppl, res, trial_idx, rep_idx, idx=None):
    idx = list(range(len(ppl))) if idx is None else idx
    sidx = set(idx)
    n = len(idx) or 1
    tr = [i for i in trial_idx if i in sidx]
    rp = [i for i in rep_idx if i in sidx]
    t2b = pct(sum(1 for i in idx if res[i]["s"] >= 0.6), n)
    rep = pct(len(rp), len(tr)) if len(tr) >= 8 else 34  # small groups: use the overall calibrated rate
    c = dict(demand=min(100, round(t2b / 50 * 100)),
             price=pct(sum(1 for i in idx if res[i]["price_ok"]), n),
             repeat=min(100, round(rep / 50 * 100)),
             trust=pct(sum(1 for i in idx if res[i]["trust_ok"]), n),
             caffeine=pct(sum(1 for i in idx if res[i]["mg"] <= FDA_DAILY_MG), n))
    c["score"] = round(0.30 * c["demand"] + 0.20 * c["price"] + 0.20 * c["repeat"]
                       + 0.20 * c["trust"] + 0.10 * c["caffeine"])
    return c


def avg_components(runs, idx_fn=None):
    cs = [components(r["people"], r["res"], r["trial_idx"], r["rep_idx"],
                     idx_fn(r["people"]) if idx_fn else None) for r in runs]
    return {k: round(sum(c[k] for c in cs) / len(cs)) for k in cs[0]}


def band(score):
    return "Easy buy" if score >= 80 else "Buyable" if score >= 60 else "Sellable with work" if score >= 40 else "Hard to sell"


def main():
    here = Path(__file__).parent
    base = run(BASE_OFFER, 42)
    ppl, res = base["people"], base["res"]
    reruns = [run(BASE_OFFER, s) for s in range(100, 100 + RERUNS)]
    warm_runs = [run(BASE_OFFER, s, "warm") for s in range(100, 120)]

    labels = ["Definitely not", "Probably not", "Might", "Probably would", "Definitely would"]
    intent = [0] * 5
    for r in res:
        intent[0 if r["s"] < 0.2 else 1 if r["s"] < 0.4 else 2 if r["s"] < 0.6 else 3 if r["s"] < 0.8 else 4] += 1

    segs = []
    for s in US_SEGMENTS:
        idx = [i for i, p in enumerate(ppl) if p["seg"] == s]
        sc = avg_components(reruns[:20], lambda P, s=s: [i for i, p in enumerate(P) if p["seg"] == s])
        segs.append(dict(segment=s, n=len(idx), t2b=pct(sum(1 for i in idx if res[i]["s"] >= 0.6), len(idx)),
                         trial=pct(sum(1 for i in base["trial_idx"] if ppl[i]["seg"] == s), len(idx)),
                         score=sc["score"]))
    segs.sort(key=lambda x: -x["score"])

    regions = []
    for rg in REGIONS:
        idx = [i for i, p in enumerate(ppl) if p["region"] == rg]
        sc = avg_components(reruns[:20], lambda P, rg=rg: [i for i, p in enumerate(P) if p["region"] == rg])
        regions.append(dict(region=rg, n=len(idx), t2b=pct(sum(1 for i in idx if res[i]["s"] >= 0.6), len(idx)),
                            score=sc["score"]))

    def tally(key, filt):
        d = {}
        for r in res:
            if filt(r):
                d[r[key]] = d.get(r[key], 0) + 1
        return [dict(k=k, n=v) for k, v in sorted(d.items(), key=lambda kv: -kv[1])]

    price = []
    for p15 in (14.99, 16.90, 18.90, 21.90, 24.90):
        pps = p15 / 15
        wp = pct(sum(1 for p in ppl if p["wtp"] >= pps), N)
        price.append(dict(price=f"${p15:.2f}", pps=round(pps, 2), would_pay_pct=wp, rev_index=round(wp * p15 / 100, 2)))

    scen_defs = [
        ("As listed today", {}),
        ("45-day at $44.90", dict(price45=44.90)),
        ("Half-scoop guidance", dict(half_scoop_msg=True)),
        ("50+ reviews (Vine)", dict(reviews=50, rating=4.3)),
        ("FBA / Prime", dict(prime=True)),
        ("All of these", dict(price45=44.90, half_scoop_msg=True, reviews=50, rating=4.3, prime=True)),
    ]
    scenarios = []
    for name, ch in scen_defs:
        rs = [run(dict(BASE_OFFER, **ch), sd) for sd in range(200, 210)]
        a = lambda f: round(sum(f(r) for r in rs) / len(rs))
        sc = avg_components(rs)
        scenarios.append(dict(name=name, t2b=a(lambda r: pct(r["t2b"], N)), trial=a(lambda r: pct(len(r["trial_idx"]), N)),
                              repeat=a(lambda r: pct(len(r["rep_idx"]), len(r["trial_idx"]))), pc_choice=a(lambda r: r["pc"]),
                              score=sc["score"], band=band(sc["score"])))

    def rband(f, runs=reruns):
        v = sorted(f(r) for r in runs)
        return dict(mean=round(sum(v) / len(v)), lo=v[int(0.05 * len(v))], hi=v[int(0.95 * len(v)) - 1])

    rob = dict(t2b=rband(lambda r: pct(r["t2b"], N)), trial=rband(lambda r: pct(len(r["trial_idx"]), N)),
               repeat=rband(lambda r: pct(len(r["rep_idx"]), len(r["trial_idx"]))), pc=rband(lambda r: pct(r["pc"], N)))
    score_usa = avg_components(reruns)
    score_usa["band"] = band(score_usa["score"])
    score_usa["range"] = rband(lambda r: components(r["people"], r["res"], r["trial_idx"], r["rep_idx"])["score"])
    score_warm = avg_components(warm_runs)
    score_warm["band"] = band(score_warm["score"])
    score_warm["t2b"] = round(sum(pct(r["t2b"], N) for r in warm_runs) / len(warm_runs))

    out = dict(market="USA coffee drinkers (weekly+), Census-region weighted",
               buyable=dict(usa=score_usa, warm=score_warm),
               intent=[dict(k=labels[i], n=intent[i]) for i in range(5)], segments=segs, regions=regions,
               objections=tally("obj", lambda r: r["s"] < 0.6), draws=tally("draw", lambda r: r["s"] >= 0.6),
               choice=tally("choice", lambda r: True), packs=tally("pack", lambda r: r["s"] >= 0.6),
               channel=dict(website=pct(sum(1 for i in base["trial_idx"] if not ppl[i]["amazon"]), len(base["trial_idx"])),
                            amazon=pct(sum(1 for i in base["trial_idx"] if ppl[i]["amazon"]), len(base["trial_idx"]))),
               knows_brand=sum(1 for p in ppl if p["knows"]),
               price=price, scenarios=scenarios,
               base=dict(n=N, top2box_pct=pct(base["t2b"], N), trial_pct=pct(len(base["trial_idx"]), N),
                         trial_n=len(base["trial_idx"]), repeat_pct=pct(len(base["rep_idx"]), len(base["trial_idx"])),
                         over_fda_limit=sum(1 for r in res if r["mg"] > FDA_DAILY_MG)),
               rob=rob)
    (here / "sim_results.json").write_text(json.dumps(out, indent=1))
    print(json.dumps(out["buyable"]))
    print(json.dumps(out["base"]), json.dumps(rob))
    print("segments", [(s["segment"], s["t2b"], s["score"]) for s in segs])
    print("regions", regions)
    print("objections", out["objections"]); print("choice", out["choice"])
    print("scen", [(s["name"], s["t2b"], s["repeat"], s["score"]) for s in scenarios])
    print("packs", out["packs"], out["channel"], "knows", out["knows_brand"])


if __name__ == "__main__":
    main()
