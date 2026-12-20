# LENS Learnings — rolling, last 4 weeks

Written by run_lens.py every Saturday. Loaded by generate_content.py and
weekly_planner.py alongside BRAND.md. Do not edit by hand — the oldest week
drops off automatically. Full history: Obsidian LENS reports.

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

### LENS Update — Nov 30–Dec 4, 2026

**Week-over-Week momentum:**
| Metric | Nov 30–Dec 4, 2026 | Nov 23–Nov 27, 2026 | Δ |
|--------|-----------|-----------|---|
| Posts with analytics | 2 | 3 | -1 |
| Days with publish | 3/5 | 3/5 | +0 |
| Reels published | 0 | 1 | -1 |
| Carousels published | 2 | 2 | +0 |
| Avg Reach | 14 | 204 | -93% |
| Avg ER | 14.35% | 6.91% | +7.44 pp |
| Best Reach | 23 | 560 | -537 |
| Best ER | 20.00% | 14.29% | +5.71 pp |

Reach collapsed 93% week-over-week — but this is a measurement artifact, not a performance collapse: reach is cumulative-at-export and this week's posts are only 1–2 days old at capture vs a full week of accumulation last time. ER is the honest read, and it's up sharply (+7.44pp), meaning the small audience that did see this content engaged at a much higher rate than last week's larger-reach posts. The real

**Patterns confirmed this week:**
1. **Fix X auth before Monday's publish job runs** — this is now a 5-day-in-a-row failure, not an incident. Flag to whoever owns the API key/token refresh; don't let it hit a second week.
2. **Force a Reel into the P1 or P3 slot** — reach has been Reel-led in the baseline (279 vs 114); one week of all-carousel output is capping discoverability while ER improves on tiny audiences.
3. **Build a backup alert for missing publish_confirm.md** — if Monday/Tuesday fail silently again, that's two pillar days a week with zero visibility into performance. This should trigger a same-day Slack/email flag, not get discovered a week later in LENS.

---

**Updated baseline:**
| Format | Posts | Avg Reach | Avg Likes | Avg Comments | Avg ER |
|---|---|---|---|---|---|
| Reels | 1 | 279 | — | — | 3.94% |
| Carousels | 4 | 114 | 1.5 | 0.25 | 10.98% |

*Small sample size (n=5 total posts with analytics across both weeks) — treat baseline as directional, not statistically reliable. Reel data limited to the single May 20 standout cited in the winning patterns log plus Nov 29 context.*

---

**Audience insights this week:**
- **Present-tense pain scenes are still the strongest hook mechanism** — "Same email, third read" (Dec 2) and "Still reading that email? Third time" (Dec 3) both open mid-moment with zero setup, consistent with the May 2026 pattern, and Dec 2 posted the week's best ER (20%).
- **Founder-voice pillar (P3) keeps outperforming** on ER relative to reach — small audience, high resonance, matches the existing "founder daily-use proof" pattern finding.
- **Cross-posting to LinkedIn is now consistent** (3/3 days that published at all also hit LinkedIn) — this diversification wasn't guaranteed last week and gives the same hook a second distribution surface at no extra cost.
- **The "second coffee at 3pm" / crash-timing narrative is becoming a recurring thread** across Dec 2, 3, and 4 — repetition of a single sharp persona moment (afternoon crash, decision fatigue, second cup) across three consecutive days, reinforcing rather than fragmenting the message.

---

### LENS Update — Dec 14–Dec 18, 2026

**Week-over-Week momentum:**
| Metric | Dec 14–Dec 18, 2026 | Dec 7–Dec 11, 2026 | Δ |
|--------|-----------|-----------|---|
| Posts with analytics | 1 | 4 | -3 |
| Days with publish | 5/5 | 4/5 | +1 |
| Reels published | 0 | 2 | -2 |
| Carousels published | 1 | 2 | -1 |
| Avg Reach | 26 | 61 | -57% |
| Avg ER | 3.85% | 8.23% | -4.38 pp |
| Best Reach | 26 | 139 | -113 |
| Best ER | 3.85% | 10.34% | -6.49 pp |

Momentum is declining, but the real story is pipeline failure, not audience fatigue. The Monday Reel — the week's strongest hook ("2:15pm. Third time rereading the same email.") — never reached Instagram because required assets weren't dropped into the folder, and X posted zero days all week due to an unresolved auth error. Only 1 of 5 scheduled Instagram posts generated trackable analytics, so the -57% reach 

**Patterns confirmed this week:**
1. **Fix the Reel asset pipeline before Monday.** Confirm instagram.mp4/jpg assets are dropped into the daily folder 24 hours ahead of the P1 Monday slot — this is the second week this blocked publishing and it's blocking the highest-reach format.
2. **Resolve X auth immediately** — re-authenticate the integration; X has not posted once since before Dec 14 across two auth-error types seen in the log, representing a full week of lost distribution on that channel.
3. **Pull full analytics exports before next Friday's LENS run** — only 1 of 5 IG posts had data available this cycle; verify the CSV/export job is running daily, not just capturing whichever post happens to sync.

---

**Updated baseline:**
| Format | Posts | Avg Reach | Avg Likes | Avg Comments | Avg ER |
|---|---|---|---|---|---|
| Reels | 2 | 209 | ~9 | ~4 | 7.14%* |
| Carousels | 3 | 55 | ~1.7 | ~0.3 | 6.0%* |

*Baseline limited to posts with captured analytics across the two weeks in this dataset (n=5 total). Treat as directional, not statistically stable — sample size is too small for confident benchmarking.

---

**Audience insights this week:**
- **Problem-first present-tense hooks continue to match brand voice correctly.** All 5 days opened with persona/pain, not product — North Star compliance is 5/5 this week.
- **Publish cadence held at 5/5 days** despite tooling issues — up from 4/5 last week. The content calendar itself is operating on schedule.
- **LinkedIn posted successfully 4/5 days** with longer-form framing of the same hooks ("Plenty of busy professionals quietly build their calendar around a crash") — good repurposing discipline across platforms.
- **Social proof pillar (P5) is being used twice this week** (Tue + Thu), leaning into verified-buyer language ("Not our words," "A verified buyer's words, not ours") — this format has previously shown strong resonance and the brand is correctly doubling down.

---
