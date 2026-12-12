# HE-OS Architecture
**v3.0 · December 2026 · One master agent, 12 specialist agents**

> One intelligence. An entire AI team. HE-OS Core plans, delegates, controls, learns and evolves; 12 agents do the work. The daily content pipeline runs on its QA gate as before; everything new from HE-OS waits for Leo.

---

## Why v3

v2 was 27 independent scheduled jobs (plus 2 five-minute pollers). Each one worked, but nothing owned the whole: no single place to give HE-OS a goal, no shared memory of what worked, and no one reviewing the engine until the self-review was added in June. v3 keeps every job exactly as it runs today and puts a structure on top:

- **HE-OS Core** (master agent) = Claude Code in `power_coffee_bot/sales_motor`, defined in its `CLAUDE.md`.
- **12 agents** = Claude Code subagents in `sales_motor/.claude/agents/`, each owning specific scripts and schedules.
- **One command** = `/heos <goal>` runs the full loop.

No script, schedule or launchd job changed in this update.

---

## The flow

**GOAL → PLAN → EXECUTE → REVIEW → IMPROVE**

| Step | Who | Output |
|---|---|---|
| Goal | HE-OS Core | One measurable outcome + deadline |
| Plan | memory → architect | Step table: owner agent, output, approval Y/N |
| Execute | owner agents (in parallel where possible) | Drafts, assets, reports, code |
| Review | HE-OS Core sends outputs to critic (+ guardian for code/money/customers/credentials); agents can't call each other | Pass/fail with exact fixes |
| Improve | memory → evolver | Decision log entry + max 3 changes |

The scheduled jobs already run this loop every week: Fri plan → daily generate/QA/publish → Sat LENS → Sun self-review → Mon analyze.

---

## The 12 agents

| # | Agent | Ultron role | What it does in HE-OS | Owns (scripts · schedule ET) |
|---|---|---|---|---|
| 01 | **architect** | Architect | Plans the week, turns goals into tasks | weekly_planner (Fri 07:00), weekly_plan_loader, Brain_motor 1–5, Weekly-Rhythm |
| 02 | **builder** | Builder | Writes, fixes and tests code and jobs | all engine scripts, launchd plists, he_common |
| 03 | **researcher** | Researcher | Competitors, review mining, trends, leads | competitor_monitor (10:00), review_scanner (09:00 every 2 days), scrape_store_websites, market.md |
| 04 | **media-buyer** | Trader | Paid reach: boosts, Meta ads, budgets, ROAS | track_boost (20:00), Meta-Ads-Launch-Playbook, /ads |
| 05 | **creator** | Creator | Daily content, images, reels, scripts | generate_content (05:00), generate_media (05:30), inject_reel (03:30), make_cta_story (09:00), UGC reminder (Sun 17:00), make_* |
| 06 | **operator** | Operator | Runs the machine, briefs, dashboards | 27 active launchd jobs + 2 cron pollers, morning brief (07:00), report (08:00), dashboard (12:20), wake guard (04:10). "good morning" stays with HE-OS Core |
| 07 | **marketer** | Marketer | Distribution on IG, LinkedIn, TikTok, X, email, WhatsApp | publisher (04:00 text, 12:00 IG), weekly_broadcast (Mon 09:00), biweekly_digest (Mon 09:15), offer_email |
| 08 | **sales** | Sales | Store outreach, DMs, reorder and review drips | outreach emails/DMs (preview unless `--send`), review drip day 7 (11:00), reorder drip day 14 (11:10) |
| 09 | **memory** | Memory | What worked, decision log, brain files | fetch_analytics (06:00), Winning-Patterns, HE-OS-Memory, brain/references |
| 10 | **critic** | Critic | QA before anything ships | qa_critic (06:30), review_and_push gate (17:00), qa_callback_poller (every 5 min) |
| 11 | **evolver** | Evolver | Weekly analysis, upgrades prompts and strategy | run_lens (Sat 04:00), /lens, /pulse, prompt files |
| 12 | **guardian** | Guardian | Risk, tokens, approvals, engine health | self_review (Sun 16:00), IG/LinkedIn token checks (08:00/08:05), approval gates |

**Trader → media-buyer.** The Ultron graphic includes stock trading. HE-OS does not trade securities; the equivalent risk-and-return role for the business is managing ad dollars, so agent 04 is a media buyer with a hard rule: it never changes spend without Leo's approval.

---

## Daily timeline (ET)

| Time | Agent | Job |
|---|---|---|
| 03:30 | creator | Reel queue drops scheduled reel into today's folder |
| 04:00 | marketer | Text platforms publish (approved content only) |
| 04:10 | operator | Wake guard |
| 05:00 | creator | Generate today's content.md |
| 05:30 | creator | Generate images |
| 06:00 | memory | Pull IG + Shopify analytics |
| 06:30 | critic | QA: auto-approve or escalate to Telegram |
| 07:00 | operator | Morning brief to Leo's DM |
| 08:00 | operator / guardian | Daily report · LinkedIn and IG token checks |
| 09:00 | creator / researcher | Amazon CTA story · competitor review scan (every 2 days) |
| 10:00 | researcher | Competitor monitor |
| 11:00 | sales | Review drip (day 7) · 11:10 reorder drip (day 14) |
| 12:00 | marketer | Instagram publish |
| 12:20 | operator | Dashboard refresh |
| 17:00 | critic | Content gate for tomorrow |
| 20:00 | media-buyer | Boost tracker |

Weekly: Mon 09:00 WhatsApp broadcast (+ 09:15 digest on odd weeks) · Fri 07:00 weekly plan · Sat 04:00 LENS · Sun 16:00 self-review · Sun 17:00 UGC reminder.

---

## Approval gates (unchanged, now owned by guardian)

1. **Daily content (automatic by design)**: `qa_critic.py` auto-ticks `[x] APPROVED` at a score of 80+ and the scheduler publishes it unless Leo holds it; below 80, Telegram asks Leo (approve / regen / hold). `check_approval.py` blocks anything not ticked.
1b. **HE-OS work (always waits for Leo)**: anything made by `/heos` or an agent is saved in `CONTENT/heos_drafts/`, outside the publishing pipeline. Agents never tick APPROVED, remove a HOLD, or run publishing/sending scripts except in preview.
2. **Money**: media-buyer prepares campaigns PAUSED; only Leo activates or changes budget.
3. **Customers**: new email sequences, lists and DM campaigns need Leo's OK before the first send. Outreach scripts (`send_store_followup2.py`, `send_instagram_dms.py`, `send_store_outreach_emails.py`) and `weekly_broadcast.py` only preview unless run with `--send`; the Monday broadcast wrapper passes `--send`.
4. **Code**: builder's changes are `py_compile`-checked; self-review auto-reverts anything that breaks the build.
5. **Alerts**: always Leo's personal DM, never the group.

---

## Gaps this version opens (roadmap)

| Gap | Owner | Next step |
|---|---|---|
| No structured memory of decisions and results | memory | Use `04-Analytics/HE-OS-Memory.md` from now on; later move to a small SQLite table read by LENS |
| Media buying is mostly manual | media-buyer | Weekly spend/ROAS summary from Meta Ads into the Monday brief |
| Builder work isn't logged | builder + memory | Each code change gets a one-line entry in HE-OS-Memory |
| `/heos` runs only when Leo asks | HE-OS Core | After 4 weeks of manual use, consider a Monday 08:30 launchd run for the weekly goal |
| Content repo / he-os product package drift | builder | Rebuild the encrypted he-os release from this architecture |

---

## How to use

- In Claude Code, open `~/power_coffee_bot/sales_motor` and type: `/heos get 20 Ritual Kit orders this week`
- Or call one agent directly: "Use the researcher agent to check what Ryze launched this month."
- "good morning" still runs the morning briefing.

*Related: [[HE-OS-Setup]] · [[HE-OS-Self-Review-Protocol]] · [[Weekly-Rhythm]] · [[HE-OS-Memory]]*
