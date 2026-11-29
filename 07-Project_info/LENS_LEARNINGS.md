# LENS Learnings — rolling, last 4 weeks

Written by run_lens.py every Saturday. Loaded by generate_content.py and
weekly_planner.py alongside BRAND.md. Do not edit by hand — the oldest week
drops off automatically. Full history: Obsidian LENS reports.

### LENS Update — Oct 26–Oct 30, 2026

**Week-over-Week momentum:**
| Metric | Oct 26–Oct 30, 2026 | Oct 19–Oct 23, 2026 | Δ |
|--------|-----------|-----------|---|
| Posts with analytics | 1 | 3 | -2 |
| Days with publish | 5/5 | 5/5 | +0 |
| Reels published | 1 | 0 | +1 |
| Carousels published | 0 | 2 | -2 |
| Avg Reach | 40 | 15 | +173% |
| Avg ER | 0.00% | 20.63% | -20.63 pp |
| Best Reach | 40 | 31 | +9 |
| Best ER | 0.00% | 33.33% | -33.33 pp |

Momentum is **declining sharply**, not building — the reach increase is a mirage caused by having only one data point this week vs. three last week, and that one post landed **zero engagement** (0 likes, 0 saves, 0 comments on 40 reach). The metric that shifted most is ER, which collapsed from a strong 20.63% average to a dead 0.00% — this is a content/format signal, not just noise, since last week's best ER

**Patterns confirmed this week:**
1. **Fix the IG asset pipeline before Monday**: build a pre-flight checklist that confirms instagram.jpg/story.mp4/carousel files are dropped in the daily folder 24 hours ahead — 3 of 5 IG failures this week were missing/malformed assets, not platform issues.
2. **Rotate the hook language**: "Still losing the afternoon" / "three coffees" ran near-verbatim Mon, Wed, Fri. Even strong hooks fatigue — pull fresh phrasing from the 473-hook swipe file for P1/P3/P6 instead of reusing the same scene three times in one week.
3. **Add a platform-health check before the publish job runs**: Friday's simultaneous failure across X/Telegram/LinkedIn/Instagram points to a DNS/network issue upstream of the content — add a connectivity ping step so a bad network doesn't silently kill an entire day's CTA push.

---

**Updated baseline:**
| Format | Posts | Avg Reach | Avg Likes | Avg Comments | Avg ER |
|--------|-------|-----------|-----------|---------------|--------|
| Reels | 2 | 160 | 2 | 0 | ~2.0% (wide variance: 3.94% May 20 vs 0.00% Oct 26) |
| Carousels | 2 | 23 | ~2 | 0 | ~6.4% (10.53% ginkgo vs 2.22% protein) |
| Feed image (single) | 1 | — | — | — | No analytics data this period |

*Baseline sample size remains thin (5 total tracked posts across logged weeks) — treat all averages as directional, not statistically solid, until more weeks accumulate.*

---

**Audience insights this week:**
- **Hook formula consistency**: "Three coffees, still losing the afternoon" / "willpower problem vs. foundation problem" ran across Mon, Wed, Fri — on-brand, persona-first, matches the North Star (leads with the 2pm crash moment, not the product). The problem is distribution broke, not the writing.
- **LinkedIn reliability**: 4 of 5 days posted successfully to LinkedIn with zero failures — the most dependable channel this week, and copy there (launch-week rework angle, caffeine-vs-L-theanine mechanism explained in persona terms) stayed on-voice.
- **X posting mostly held**: 3 of 5 days succeeded (Mon, Wed, Thu) before Friday's full outage.
- **Pillar rotation is intact**: P1 → Consideration → P3 → P5 → P6 sequencing followed the content calendar correctly despite the technical chaos underneath it.
- **Telegram held through midweek**: 2 of 5 days (Mon, Wed) before Thursday's timeout and Friday's outage.

---

### LENS Update — Nov 9–Nov 13, 2026

**Week-over-Week momentum:**
| Metric | Nov 9–Nov 13, 2026 | Nov 2–Nov 6, 2026 | Δ |
|--------|-----------|-----------|---|
| Posts with analytics | — | 2 | -2 |
| Days with publish | 2/5 | 4/5 | -2 |
| Reels published | 0 | 0 | +0 |
| Carousels published | 0 | 2 | -2 |
| Avg Reach | 0 | 10 | -100% |
| Avg ER | 0.00% | 43.38% | -43.38 pp |
| Best Reach | 0 | 17 | -17 |
| Best ER | 0.00% | 75.00% | -75.00 pp |

Momentum is declining sharply, but this is a **pipeline collapse, not a content quality problem**. Only 2 of 5 days published anything (vs. 4/5 prior week), and zero Instagram content survived the week — two days have no publish_confirm at all (Mon, Wed), and the two days that did run (Thu, Tue) either skipped IG by platform-list exclusion or failed on corrupt/unfetchable carousel images (Fri). The metric that m

**Patterns confirmed this week:**
1. **Fix the publish pipeline before anything else** — audit why Mon/Wed have no content.md or publish_confirm, and pre-validate carousel image assets (fetchability check) before the scheduled run, not after a failed retry loop on publish day.
2. **Standardize the --platform list per pillar day** so IG and X are never accidentally excluded — Thu and Fri both lost IG/X slots to list exclusion, not strategic choice.
3. **Re-publish the Fri MORNING15 carousel and Tue VOC slump carousel manually this week** — the copy/hooks are sound and on-brand; don't let a tooling failure waste finished creative.

---

**Updated baseline:**
| Format | Posts | Avg Reach | Avg Likes | Avg Comments | Avg ER |
|---|---|---|---|---|---|
| Reels | 1 | 279 | — | — | 3.94% |
| Carousels | 2+ | 10 | — | — | 43.38%* |

*Carousel baseline ER is inflated by small-reach early posts (May 2026 cohort: 11.17%–75% ER range on single-digit reach). Treat as directional only until sample size grows. No new Reels or Carousels have usable analytics from this week to add to baseline.

---

**Audience insights this week:**
- **LinkedIn publish reliability is 2/2 this week** — both Thu and Fri LinkedIn posts went live cleanly despite IG/X chaos around them.
- **Hook quality on paper is strong and on-brief**: "STILL CRASHING AT 2PM?" and "STILL ADDING A SECOND CUP AT 3PM?" both open on persona pain, not product — correctly following North Star.
- **Research-backed LinkedIn angle (Boice, Lally)** continues the founder-proof/credibility pattern already logged, giving long-form a consistent intellectual hook style.
- Nothing else can be confirmed as "working" this week — the sample is too broken.

---

### LENS Update — Nov 16–Nov 20, 2026

**Week-over-Week momentum:**
| Metric | Nov 16–Nov 20, 2026 | Nov 9–Nov 13, 2026 | Δ |
|--------|-----------|-----------|---|
| Posts with analytics | — | — | +0 |
| Days with publish | 3/5 | 2/5 | +1 |
| Reels published | 0 | 0 | +0 |
| Carousels published | 0 | 0 | +0 |
| Avg Reach | 0 | 0 | n/a |
| Avg ER | 0.00% | 0.00% | +0.00 pp |
| Best Reach | 0 | 0 | +0 |
| Best ER | 0.00% | 0.00% | +0.00 pp |

Publish consistency improved slightly (3/5 days live vs. 2/5), but this is a pipeline story, not a content story — X failed every single day this week on two different errors (`xurl` missing Nov 18, auth error Nov 19–20), and Monday/Tuesday lost entirely with no content.md generated at all. No engagement metric moved because no analytics populated yet for either week — we're comparing blanks to blanks. The real signal 

**Patterns confirmed this week:**
1. **Fix X auth before Monday** — the auth error repeated unresolved Thu→Fri; this needs a credential refresh/token check before next publish window, not another silent skip.
2. **Add a Monday/Tuesday content.md fallback check** — build a pre-publish validation step that flags missing content.md by Sunday night, not after the fact in the confirm log.
3. **Pull analytics 48–72hrs after publish, not same-day** — stop reporting "no data" weeks; schedule the CSV export later in the cycle so LENS has something to actually analyze.

---

**Updated baseline:**
| Format | Posts | Avg Reach | Avg Likes | Avg Comments | Avg ER |
|---|---|---|---|---|---|
| Reels | 0 this period (historical: May 20 Reel — 279 reach, 3.94% ER) | — | — | — | — |
| Carousels | 1 this week (Nov 20, no data yet) | — | — | — | — |
| Story/Static | 3 this week (no data yet) | — | — | — | — |

*Baseline is thin because this week contributed zero measurable posts. Historical bests (Ironman Reel, "not hiding it" Reel at 10.19% ER) remain the benchmark to beat — nothing this week has data to compare against them yet.*

---

**Audience insights this week:**
(see LENS report)

### LENS Update — Nov 23–Nov 27, 2026

**Week-over-Week momentum:**
| Metric | Nov 23–Nov 27, 2026 | Nov 16–Nov 20, 2026 | Δ |
|--------|-----------|-----------|---|
| Posts with analytics | 1 | 1 | +0 |
| Days with publish | 3/5 | 3/5 | +0 |
| Reels published | 1 | 0 | +1 |
| Carousels published | 0 | 1 | -1 |
| Avg Reach | 35 | 5 | +600% |
| Avg ER | 8.57% | 40.00% | -31.43 pp |
| Best Reach | 35 | 5 | +30 |
| Best ER | 8.57% | 40.00% | -31.43 pp |

Reach is up sharply in raw terms, but that 40% prior-week ER was built on a single post with 5 reach and 2 engagements — a sample size too small to mean much, and this week's 8.57% is actually the more statistically honest number. The real story isn't engagement quality shifting — it's **pipeline reliability collapsing further**: 2 of 5 days (Mon, Wed) produced zero confirmed publishes anywhere, X failed on 3

**Patterns confirmed this week:**
1. **Fix the X auth token before Monday** — this is a recurring, named, diagnosable error (`NoAuthMethod`), not a transient failure. Treat it as a P0 pipeline fix, not background noise.
2. **Add a publish_confirm fallback/alert for missing logs** — Monday and Wednesday silently failed with no trace. Build a check that flags "no confirm file found" as its own incident, separate from a logged failure.
3. **Backfill or re-pull analytics for Nov 24 and Nov 27 Instagram posts** before next Friday's report — we're making decisions on 1 data point when 3 should exist.

---

**Updated baseline:**
| Format | Posts | Avg Reach | Avg Likes | Avg Comments | Avg ER |
|---|---|---|---|---|---|
| Reels | 2 | 182 | ~2.5 | ~2 | ~6.3% |
| Carousels | 1 | 5 | 2 | 0 | 40.00% |

*Sample size is too thin across the Sales Motor period to draw format-level conclusions yet — only 3 total posts have analytics logged. This is itself a finding (see below).*

---

**Audience insights this week:**
- **Reel format continues to outpace carousel reach** — Nov 26 Reel hit 35 reach vs. 5 reach for the last tracked carousel (Nov 16–20 week). Directionally consistent with the May 20 Ironman Reel finding already in the winning patterns log.
- **Hook discipline is strong this week** — "Your coffee isn't the problem. What happens at 2pm is," Nov 24's "Your energy quits before you do," and Nov 27's "You know this day. Hour by hour" all lead with persona/moment, zero ingredient-first openers. North Star compliance is clean across all five days' stated hooks.
- **LinkedIn is the most reliable platform this week** — 2/2 attempts succeeded (Tue, Fri) with zero auth failures, while X failed 3/3 attempts on the same error.
- **Friday's hour-by-hour day structure** ("5:30 AM alarm → 12:30 lunch → 2pm slump → 6:30 home on empty") is a new narrative device — mapping the full day instead of a single moment — consistent with North Star's "day falls apart" language.

---
