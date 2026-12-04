# `[ESTABLISHED]` PB-01: YouTube Video Waterfall → 50% Viewer Segmentation → Multi-Channel Hand-Raiser Engine

> **Playbook ID:** `PB-01` | **Lifecycle Status:** `ESTABLISHED`: the mechanics are documented by the platforms and standard in paid-media practice, but the numeric thresholds in this file are unvalidated planning defaults until your own data graduates the play (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md#2-proven-vs-experimental-playbook-lifecycle-8020-portfolio-discipline)) | **Best Fit Motions:** Mid-Market Sales-Led ($15K–$100K ACV), High-Velocity SMB ($8K–$25K ACV), PLG/PLS, B2B Advisory | **Autonomy Tier:** `L3` (autonomous pacing, audience hygiene, placement cleanup, and diagnostic routing; human approval for new scripts, offers, and claims) | **Planning Budget (assumption):** ~$12K–$15K/mo across Google/YouTube, LinkedIn, and Meta, so that Stage 1 can produce a readable 50% pool | **Category:** Video & Paid Social | **Entry Level:** Advanced

---

## 0. Evidence Basis: What Is Established, What Is Assumed

An agent must know which parts of this play it can run on platform fact and which parts it must measure before trusting. Read this table before launching.

| Layer | Status | Basis |
| :--- | :--- | :--- |
| **Billing and view definitions.** Skippable in-stream views count at 30 seconds (or the end of a shorter ad, or an engagement). Shorts and in-feed views count at 10 seconds. | **Established (platform-documented)** | Google Ads support documentation on YouTube ad view metrics and video view campaigns. Re-verify when Google changes view definitions. |
| **Quartile viewing.** "Video played to" reports 25/50/75/100% of viewers who started the player. | **Established (platform-documented)** | Google Ads / YouTube video metrics documentation. |
| **Audience-list constraints.** Lists built from views are not compatible with bumper, non-skippable, or in-stream ads under 11 seconds. Lists must meet a minimum size before they serve. | **Established (platform-documented)** | Google Ads audience documentation. Check the current minimum-size rule in your account. |
| **Sequencing logic.** Awareness → mechanism proof → named proof → hand-raiser, with frequency caps and suppression of earlier stages. | **Established in practice** (standard paid-media sequencing; not validated by this repository) | General practice. |
| **The 50% viewer is a higher-intent pool than the 30-second viewer.** | **Hypothesis** | Plausible, not measured here. This is the central claim of PB-01, and it is tested by [PB-11](./11-exp-youtube-50pct-viewer-holdout-validation.md). |
| **CPV bands, view rates, 50% completion rates, SQO conversion rates, pool sizes, budget split (50/20/18/12), channel weights, 14-day sprint, email cadence.** | **Unvalidated assumptions** | Planning defaults. Calibrate from the first 30–60 days of your own data before using them as targets. |

**Rule for agents:** Do not describe any number in §10 as a benchmark. Describe it as "planning default, to be replaced by account data."

---

## 1. Executive Thesis

Cold LinkedIn and cold Search are expensive ways to interrupt buyers who are not yet looking. YouTube is cheaper for a first contact, and it lets a viewer's own behavior sort them. PB-01 uses that sorting in two stages before any expensive channel spends money:

1. **Video 1 buys attention cheaply.** A 60–120 second problem-reframing video reaches people who are researching the category. Anyone who is not interested skips it, and skipped impressions cost nothing on in-stream CPV billing.
2. **Video 2 buys proof selectively.** Only people who watched Video 1 see a 2–4 minute mechanism walkthrough. Watching half of it is the signal that the viewer is evaluating, not browsing.

Only the viewers who pass the 50% gate on Video 2 get the expensive channels (LinkedIn, Meta, Search RLSA, Shorts) pushing a **mid-step asset** such as an interactive tour, a benchmark audit, or a short technical workshop. Only viewers who engage with that mid-step asset enter the **hand-raiser sprint**, which asks for a booked conversation.

The play is designed so that each stage **spends money only on people who have shown the behavior the next stage requires**. Every branch below follows from that rule.

---

## 2. When to Choose PB-01 (and When Not To)

### Choose PB-01 when all of these hold
- **ACV** is roughly $8K–$100K, and a sales cycle involves a short evaluation (a few weeks to a few months).
- **The product or method can be shown on screen** in 2–4 minutes with real UI, a diagram, or a worked example. Talking-head-only products do not fit.
- **Buyers research on YouTube.** Confirm this with self-reported attribution (SRA) or a survey before committing budget. Do not assume it.
- **The ICP can be targeted** by custom intent keywords, competitor URLs, or topic overlays with enough volume to fill the Stage 1 audience.
- **A mid-step asset can be built** (interactive tour, audit, or workshop) that delivers real value without a sales call.
- **Someone owns the hand-raiser calendar** with a response-time commitment (see the speed-to-lead standard in [SOP 05](../05-sops/05-lead-routing-and-speed-to-lead-sop.md)).

### Do not choose PB-01 when any of these hold
- **ACV is above ~$100K with a named-account buying committee.** Use [PB-04](./04-linkedin-thought-leader-to-search-and-abx-harvest.md) or the ABM motion in [02-gtm-motions/01](../02-gtm-motions/01-enterprise-abm-sales-led.md).
- **The product cannot be demonstrated, or the buying decision is driven by compliance or procurement content** that a 2-minute video cannot carry.
- **Buyers do not research on YouTube** (SRA shows little or no mention, and the category is researched in analyst reports or peer communities).
- **There is no server-side tracking or CRM match.** Without them, the hand-raiser and SQO loops cannot be measured, and the agent cannot tell whether the play is working.
- **The budget cannot fund Stage 1 long enough to read Stage 2.** See the sample-size formula in §10.

---

## 3. Required Inputs Before Launch (Agent Pre-Flight Gate)

The agent must **refuse to launch** until every item is present. Missing items produce a written request to the human owner, not a guess.

- [ ] **ICP and anti-ICP** definitions with tiers (Tier 1 / Tier 2 / other), and freemail and competitor domain exclusions.
- [ ] **CRM exclusion lists:** active customers, open opportunities at Stage 1 and above, demos booked in the last 30 days.
- [ ] **Claim-evidence library:** every number, customer name, and outcome used in Video 1, Video 2, ads, and the mid-step asset has an approved `claim_id` and written permission to use it. **If a number has no `claim_id`, it does not appear in the script.**
- [ ] **Approved scripts** for Video 1 and Video 2, with the Video 2 headline phrase identified (it must reappear verbatim on the mid-step page).
- [ ] **Mid-step asset** built and tested (interactive tour, audit template, or workshop registration), with its own URL and measurable completion event.
- [ ] **Server-side tracking:** sGTM on a first-party subdomain, click-ID persistence (`gclid`, `gbraid`, `wbraid`, `li_fat_id`, `fbclid`), and the events in §9 firing end-to-end in a synthetic test.
- [ ] **CRM fields:** declared intent, ICP tier, hand-raiser source, SQO definition, and an offline-conversion path for demo-booked and SQO events.
- [ ] **Hand-raiser owner** with a named SDR or AE, a Slack alert channel, and a response-time commitment.
- [ ] **Baseline metrics:** current CP-SQO (or the closest available proxy), current demo-to-SQO rate, and a target CP-SQO agreed with finance.
- [ ] **Measurement plan:** the cohort window (45–90 days for SQO), the holdout plan (PB-11 or an equivalent), and who reviews results.

---

## 4. Audience Definitions (Canonical, Single Source of Truth)

Earlier drafts defined the 50% gate differently in different places (a landing-page visit, a 30-second site session, and a mid-step completion all appeared as "the gate"). The definitions below are the only ones an agent should use. Native platform names may differ by UI version; verify before building.

| Audience ID | Definition | Platform mechanism (verify in current UI) | Window | Used for |
| :--- | :--- | :--- | :--- | :--- |
| `A1_V1_VIEWERS` | Had a counted view of Video 1 (30 seconds on skippable in-stream, or an engagement; 10 seconds on Shorts or in-feed). | Video-viewed remarketing list from the Video 1 campaign, built from views (not impressions). | 30 days | Stage 2 pool |
| `A2_V2_50PCT` | Played at least 50% of Video 2. | Video played-to-50% remarketing list on Video 2. | 30 days | **Tier A gate** → Stage 3 |
| `B_SITE_ENGAGED` | Reached the Stage 1/2 companion page with a session of 30 seconds or more, and did **not** qualify for `A2`. | First-party site audience, server-side. | 30 days | **Tier B** (limited Stage 3, see §5) |
| `MIDSTEP_ENGAGED` | Completed at least 60% of the interactive tour, or submitted a work email on the mid-step asset. | Event on the mid-step page, sent server-side. | 30 days | Hand-raiser sprint entry |
| `HR_DECLARED` | Booked a call, submitted a demo form, or asked for a pricing or audit conversation. | CRM and form events. | Until resolved | Suppress all acquisition ads |

**Suppression rule (non-negotiable):** A user in `A2_V2_50PCT` is removed from Stage 1 and Stage 2 within one sync cycle. A user in `MIDSTEP_ENGAGED` or `HR_DECLARED` is removed from Stages 1–3 acquisition audiences. Suppression runs before any new impression.

---

## 5. Branch Logic: How the Sequence Changes by Viewer State

This is the core of the play. The agent chooses the branch from the audiences in §4, then applies that branch's rules. A user is in one branch at a time; the highest-intent branch wins.

```mermaid
flowchart TD
    V1["Video 1 served\n(Stage 1, prospecting)"] --> Q1{"Counted view of Video 1?\n(30s skippable, or engagement)"}
    Q1 -- "No (skipped or no view)" --> B0["Branch 0: Non-watcher\nNo Stage 2 or 3 spend\nRefresh Stage 1 hook only"]
    Q1 -- "Yes" --> V2["Video 2 served\n(Stage 2, cap 3 per 7 days)"]
    V2 --> Q2{"Played 50%+ of Video 2?"}
    Q2 -- "No" --> B1["Branch 1: Partial viewer\nStage 2 only, 30-day expiry\nSite visit ≥30s → Tier B"]
    Q2 -- "Yes" --> B2["Branch 2: 50% viewer (Tier A)\nStage 3 multichannel mid-step\n21-day window"]
    B2 --> Q3{"Mid-step engaged?\n(tour 60%+ or work email)"}
    Q3 -- "No, after 21 days" --> B2X["Branch 2b: 50%, no conversion\nProof-led re-message\nthen 45-day low-frequency nurture"]
    Q3 -- "Yes" --> B3["Branch 3: Hand-raiser\n14-day sprint, 5-email sequence,\nSDR alert for Tier 1/2"]
    B3 --> Q4{"Demo or call booked?"}
    Q4 -- "Yes" --> HO["Suppress all acquisition ads\nHand off to AE\nSQO loop starts"]
    Q4 -- "No, after 14 days" --> B2X
```

### Branch 0 — Non-watchers (saw Video 1 but did not count a view, or never reached it)
- **Who:** Anyone in the Video 1 audience who skipped before 30 seconds (or 10 seconds on Shorts), plus anyone who never saw Video 1.
- **Action:** Stay in Stage 1 prospecting only. Do not enter Stage 2, Stage 3, or Stage 4 audiences. Do not buy LinkedIn or RLSA impressions for them.
- **Message:** Refresh the first 5 seconds (the hook) before refreshing the rest of the video. A non-watcher usually rejected the hook, not the product.
- **Cap:** Maximum of 2 Video 1 impressions per 7 days per user.
- **Exit:** After 60 days without a counted view, exclude from Stage 1 for a cooling-off period of 60 days.
- **Site visitors without a view (Branch 0b):** If they visit the companion page for 30 seconds or more, they enter `B_SITE_ENGAGED` and follow the Tier B rules below, not Branch 0.
- **What to measure:** Hook-level performance (view rate, first-5-second hold), not conversion. Conversion is not expected from this branch.

### Branch 1 — Partial viewers (counted Video 1 view, but under 50% of Video 2)
- **Who:** Anyone in `A1_V1_VIEWERS` who did not reach 50% of Video 2 within 30 days.
- **Action:** Stage 2 Video 2 remarketing only, capped at 3 impressions per 7 days and 6 per 30 days. Expire after 30 days.
- **Tier B promotion:** If the user enters `B_SITE_ENGAGED`, they receive **Tier B only**: RLSA on non-brand terms and one LinkedIn proof card at a lower frequency than Tier A. They do not receive the mid-step offer on YouTube Shorts, Meta carousels, or LinkedIn thought-leader ads.
- **Why Tier B is restricted:** A site visit without a 50% video view is a weaker signal than a 50% view. Paying Tier A rates for it burns the margin that the 50% gate is supposed to protect.
- **What to measure:** Video 2 retention curve (where do they stop?). A drop in the first 15 seconds points to a continuity problem between Video 1 and Video 2; a steady decline points to pacing.

### Branch 2 — 50% viewers (Tier A): the mid-step escalation
- **Who:** Anyone in `A2_V2_50PCT`.
- **Action:** Suppress Stage 1 and Stage 2. Start Stage 3 for 21 days across LinkedIn, Meta, RLSA, and Shorts, all pointing to one **message-matched mid-step asset**.
- **Message:** Continue the argument from Video 2. Do not restart the problem frame from Video 1. Reuse the Video 2 headline phrase and one named proof point (a `claim_id`).
- **Offer choice:** Choose one mid-step offer per playbook instance, based on the product (see §7). Do not show a tour and an audit to the same user in the same window; that splits the message and makes attribution unreadable.
- **Frequency:** LinkedIn 4 per 7 days, Meta 5 per 7 days, Shorts 3 per 7 days, RLSA by search query (no fixed cap).
- **Exit:** Mid-step engaged → Branch 3. No mid-step engagement after 21 days → Branch 2b.
- **What to measure:** Mid-step landing-page conversion rate by channel. If one channel converts far worse, reduce that channel before changing the offer.

### Branch 2b — 50% viewers who did not convert
- **Who:** Tier A users who did not engage with the mid-step asset within 21 days.
- **Why this branch matters:** This is where most of the budget leaks. The viewer has already shown high interest but did not take the offered step. The usual failure is to keep repeating the same demo CTA.
- **Action (in order):**
  1. **Re-message to proof, not to the offer.** Replace the CTA with a named customer outcome (approved `claim_id`) or a short operator-led clip answering the most likely objection (implementation effort, data access, or security review).
  2. **Test one alternate mid-step offer** (for example, switch from tour to benchmark audit) for a bounded period. Change only one variable.
  3. **After 45 days in nurture**, move to the low-frequency pool (one email per week, no paid social) and stop paying for Stage 3 impressions.
- **Do not:** Lower the 50% gate to add volume to this branch. That creates a larger pool of weaker viewers, not a better one. See failure mode 2 in §11.

### Branch 3 — Hand-raisers (mid-step engaged)
- **Who:** Anyone in `MIDSTEP_ENGAGED`.
- **Action:** Start the 14-day hand-raiser sprint. Paid ads (YouTube, LinkedIn, Meta, and RLSA at a higher modifier) push one CTA: a booked conversation. Start the 5-part email sequence (§6.4) for anyone with a known email.
- **Alert:** For Tier 1 and Tier 2 accounts only, post a Slack alert to the hot-signals channel. The SDR or AE should respond within **5 minutes**, which matches the team's speed-to-lead standard in [SOP 05](../05-sops/05-lead-routing-and-speed-to-lead-sop.md). The original draft said 15 minutes; that conflicted with the repo standard and has been changed.
- **Opener rule:** The alert opens with the mid-step asset or the pain it covers. It never mentions video watch time or ad exposure.
- **Exit:**
  - **Booked a call** → `HR_DECLARED`. Suppress all acquisition ads. Hand off to the AE, and start the SQO measurement loop.
  - **Did not book in 14 days** → Branch 2b (the proof re-message path), not a repeat of the sprint.
  - **Booked but did not show** → Re-engage with a one-email reschedule path, then stop after two attempts.
  - **Disqualified by sales** → Add to the anti-ICP suppression list with the reason code.

### Cross-Channel Sync When a Viewer Crosses the 50% Gate

```mermaid
sequenceDiagram
    participant YT as YouTube (Google Ads)
    participant SG as sGTM / Audience Sync
    participant GA as Google Search RLSA
    participant LI as LinkedIn
    participant MT as Meta
    participant CRM as CRM / MAP
    YT->>YT: Viewer plays 50 percent of Video 2
    YT->>GA: A2_V2_50PCT available natively for RLSA and Shorts
    YT->>YT: Exclude user from Stage 1 and Stage 2
    Note over YT,SG: LinkedIn and Meta cannot see YouTube views directly
    SG->>LI: Bridge via companion-page visit or CRM account match
    SG->>MT: Bridge via companion-page visit (CAPI)
    LI->>CRM: Mid-step form or tour completion
    CRM->>SG: MIDSTEP_ENGAGED, start hand-raiser sprint
    CRM->>SG: HR_DECLARED, suppress all acquisition audiences
```

**Bridge limitation:** A YouTube view audience reaches Google channels directly. LinkedIn and Meta only see Tier A viewers who also visited the companion page or match a CRM account. Plan Stage 3 budgets around the **bridged** pool size, not the full Tier A count.

---

## 6. Stage Blueprints (Asset Roles and Message Progression)

Each asset has one job. The message progresses from problem, to mechanism, to proof, to next step. Do not ask an asset to do two of these.

| Asset | Job | Viewer should believe | Viewer should do next |
| :--- | :--- | :--- | :--- |
| **Video 1** (60–120s) | Problem and pattern interrupt | "My status quo has a specific cost." | Stay and watch. Clicking is a bonus, not the target. |
| **Video 2** (2–4 min) | Mechanism and proof | "This approach works in a way I can check." | Watch at least half. The companion page is an option, not the requirement. |
| **Mid-step asset** | Hands-on evaluation | "I can see my situation in this." | Complete the tour, the audit, or the workshop signup. |
| **Hand-raiser page** | Commitment | "A conversation with this team is worth my time." | Book a call or submit a demo request. |

### 6.1 Stage 1: Cold YouTube Attraction (Video 1)
- **Targeting:** Only custom intent segments built from specific operational pain terms and competitor or category URLs. **Do not use broad open targeting.** Generic educational terms (for example, "what is X") attract students and researchers, not buyers (see failure mode 4).
- **Creative structure:**
  - 0:00–0:05: Name the role and the broken status quo directly. This repels non-ICP viewers at no cost.
  - 0:05–0:45: Contrarian reframe, with a real diagram or screen recording. No stock footage.
  - 0:45–end: Introduce the mechanism and point to the companion page. The soft CTA is secondary to the view.
- **Placement hygiene (enforced on day 1):** Exclude mobile app placements and kids/gaming categories. Set device bid adjustment to −100% on connected TV.
- **Bidding:** Target CPV (cost per view) with a ceiling set from the baseline. Do not raise CPV bids to force delivery.

### 6.2 Stage 2: Mechanism Remarketing (Video 2)
- **Audience:** Include `A1_V1_VIEWERS` only. Exclude `A2_V2_50PCT`, site converters (180 days), CRM open opportunities, and active customers.
- **Creative structure:**
  - 0:00–0:15: Continuity callback to Video 1's problem, in the same words.
  - 0:15–end minus 30s: The mechanism on real cropped UI, with one customer outcome that has a `claim_id`. Use a consistent visual motif (background color, diagram style) that reappears on the mid-step page.
  - Final 30s: Invitation to the mid-step asset, with the Video 2 headline phrase reused verbatim.
- **Customer outcome placeholder:** Write `[CLM-xxx: approved outcome, permission on file]`. **Do not write a specific outcome, percentage, or customer name unless it has a `claim_id`.** The original draft used an example with a specific percentage and named customer; that example has been removed because it reads as a real result.

### 6.3 Stage 3: Mid-Step Multichannel (Tier A only)
- **Why multichannel:** Tier A viewers are evaluating vendors across platforms. Surrounding them with the same message in several places is the intended effect. It is not the same as repeating an impression.
- **Channel roles** (planning defaults; calibrate from your data):
  - **LinkedIn:** Thought-leader ad by a named operator, cites the same outcome as Video 2. Targeting uses the ICP overlay. Audience Expansion off.
  - **Google Search RLSA:** Positive bid modifier on Tier A users for non-brand and competitor queries. Used to take position when a primed buyer searches.
  - **Meta:** Retargeting carousel and a 20-second proof clip. Audience Network off.
  - **YouTube Shorts:** 15–30 second next-step hook. Frequency-capped.
- **Tier B channels only:** RLSA (non-brand) and one LinkedIn proof card. No Meta, Shorts, or thought-leader ads.

### 6.4 Stage 4: Hand-Raiser Sprint (Branch 3)
- **Entry:** `MIDSTEP_ENGAGED` only. Not "any ad click."
- **Paid:** 14-day sprint on YouTube, LinkedIn, Meta, and RLSA with one commercial CTA: a 20-minute working session on the user's stack or situation. Hard stop at day 14.
- **Email sequence** (for users with a known email; 5 emails at days 0, 2, 5, 9, 13):
  - **Day 0** (within 5 minutes of engagement): The mid-step asset, summarized. No pitch.
  - **Day 2:** A peer case study that matches the bottleneck in Video 2, with a `claim_id`.
  - **Day 5:** A short screen clip answering the most common implementation or security question.
  - **Day 9:** A direct booking offer for a working session.
  - **Day 13:** A closing note with a useful resource and an open door for next quarter.
- **Suppression:** Stop the sequence on booking, on any reply, or on unsubscribe.

---

## 7. Adapting the Play to Offer, Audience, and Data

The same branch logic applies everywhere. What changes is the mid-step asset, the hand-raiser CTA, and the proof.

| Context | Mid-step asset | Hand-raiser CTA | Watch for |
| :--- | :--- | :--- | :--- |
| **Self-serve SaaS, short time-to-value** | Ungated interactive product tour (gate optional at the final step, work email only) | "Book a 20-minute setup review" | Tour completion is high but demo bookings are low. Check whether the tour shows the outcome or only the screens. |
| **Sales-led mid-market, multi-stakeholder** | Benchmark or stack audit, delivered by a human, with a short intake form | "Book the audit readout" | Audit intake forms reduce volume. Test a shorter intake before cutting the offer. |
| **Advisory or services** | Live 30-minute technical workshop with a registration page | "Book a diagnostic call" | Attendance drops sharply without reminders. Use the post-event split in [PB-06](./06-webinar-and-live-workshop-conversion-waterfall.md). |
| **Single decision-maker, low ACV** | Tour only, no audit | "Start a trial" if the product supports it | Do not add a sales step the buyer does not expect. |
| **No CRM match or weak tracking** | Same, but the hand-raiser path uses form fields and SRA only | Same CTA, no Slack routing | You cannot verify SQO. Do not scale; run PB-11 first. |
| **Narrow ICP (few accounts)** | Same offer, but use account-level LinkedIn targeting instead of broad ICP overlays | "Book a named-account review" | Pool size. Below the platform's list minimum, the Tier A pool will not serve. |

**Escalate to a human (do not auto-adapt) when:** the product's claims need legal or compliance review; the ACV is above the motion boundary in §2; a new mid-step offer or pricing is proposed; or a competitor is named in a comparison.

---

## 8. Measurement and Attribution Caveats

1. **View definitions differ by format.** A 30-second in-stream view and a 10-second Shorts or in-feed view are not the same event. Do not compare view rates across formats, and do not pool them into one "view rate."
2. **The 50% gate uses quartile reporting on Video 2.** Quartile reporting counts viewers who started the player. A viewer who never started it is not in the denominator. Read the retention curve alongside the quartile number.
3. **Short videos have a built-in view threshold.** For a 60-second Video 1, the 30-second view point is half the video, so "counted view" and "50% watched" are close. Do not try to make Video 1 a 50% gate. Use the counted view as the Stage 2 entry point.
4. **Audience lists built from views are not compatible with bumper, non-skippable, or in-stream ads under 11 seconds.** Keep Stage 1 and Stage 2 on skippable formats; mixing formats silently breaks the audiences.
5. **Platform-reported conversions are not the same as SQOs.** Use view-through and assisted conversions as directional. Use the holdout (PB-11) and CRM-matched SQOs to judge the play.
6. **Invalid-traffic corrections can take up to 30 days** to finish. Do not evaluate a flight on its first two weeks of data.
7. **Measure SQO on a 45–90 day cohort window.** A seven-day last-click ROAS will underrate Stage 1 and Stage 2. The hand-raiser sprint itself is judged on a 14-day window.
8. **Triangulate:** self-reported attribution (SRA) mentions of YouTube, assisted SQOs, branded search lift during flights, and the holdout. No single number is the verdict.
9. **Audience sizes are planning assumptions** until the platform shows the list size. Check the list before launch, and recheck weekly.

---

## 9. Tracking Contract (Server-Side)

| Element | Requirement |
| :--- | :--- |
| **Architecture** | First-party sGTM container on a custom subdomain. |
| **Click IDs** | Persist `gclid`, `gbraid`, `wbraid`, `li_fat_id`, `fbclid`, and `_fbc`/`_fbp` across sessions. |
| **Campaign tagging** | `utm_content=pb01_s{stage}_v{variant}` on every paid link. |
| **Micro-events** | `yt_lp_engaged_30s`, `midstep_started`, `midstep_completed_60pct`, `midstep_email_submitted`, `demo_form_submitted`, `calendar_booked`. |
| **Fast loop (within 2 hours)** | `demo_booked_icp_qualified` sent to ad platforms via CAPI or offline conversion import. |
| **Revenue loop (daily)** | `stage_2_sqo` and `closed_won` synced from CRM, value-weighted. |
| **PII** | Never place personal data in URLs or query strings. |
| **Synthetic QA** | Run a test click-through every 6 hours: ad → Video 2 → mid-step → form → CRM record. If any link breaks, pause the affected channel and page the owner. Do not change bids. |

---

## 10. Measurement, Test Plan, and Optimization Decisions

### 10.1 Directional Planning Ranges (Not Benchmarks)

These ranges come from planning assumptions in this repository. They are **not** sourced benchmarks. Replace them with account data after 30–60 days, and record the change in the experiment log ([template 04](../06-templates/04-experiment-brief-and-log.md)).

| Metric | Planning range (assumption) | Read as |
| :--- | :--- | :--- |
| Video 1 cost per counted view | $0.03–$0.08 | Cost. Above $0.14 for a sustained flight → diagnose the hook and placements first. |
| Video 1 view rate (counted view ÷ impressions) | 25%–38% | Hook quality. Below ~20% → rotate hook. |
| Video 2: played 50%+ (of viewers who started) | 18%–30% | Mechanism and continuity. Below ~12% → diagnose retention curve. |
| Tier A mid-step conversion rate | 8%–18% | Landing page and message match. |
| Mid-step → booked call | 10%–18% | Offer strength and hand-raiser handling. |
| Demo → SQO | 50%–65% | Qualification quality. |

### 10.2 Test Plan (Bounded, Staged)

**Phase 0 — Pre-flight (about 2 weeks, no paid scale):** Tracking synthetic test passes. Audience lists are built and meet minimum sizes. Video 1 hook variants are tested for view rate at low spend. §3 checklist complete.

**Phase 1 — Stage 1 and Stage 2 only (4–6 weeks):** Measure view rate, Video 2 50% rate, and Tier A pool growth. Stop rule: if the Tier A pool does not grow after the Stage 1 budget is increased, the issue is audience or hook, not spend.

**Phase 2 — Add Stage 3 and 4 with a holdout (60–90 days):** Add mid-step, hand-raiser, and email. Run the holdout from [PB-11](./11-exp-youtube-50pct-viewer-holdout-validation.md): a random share of the Tier A pool is excluded from mid-step paid media and tracked for SQOs.

**Sample-size rule.** Before starting any comparison, compute the minimum sample per arm for the difference you care about. For two proportions at 80% power and a two-sided 5% significance level:

> n per arm ≈ 7.84 × [p₁(1−p₁) + p₂(1−p₂)] ÷ (p₁ − p₂)²

Use the result to decide whether a test can be read at all. If the required n is larger than the pool, the test is not feasible; choose a bigger effect to detect or extend the window. Pre-register the metric, the window, and the minimum effect size before the test starts.

### 10.3 Kill / Iterate / Scale Rules

Agents never change bids to fix a creative, offer, or tracking problem. Diagnose the layer first.

| Observed signal | Probable layer | Action | Forbidden |
| :--- | :--- | :--- | :--- |
| Video 1 view rate low after the sample-size minimum | Layer 3 (hook) | Rotate the first 5 seconds. | Raising CPV bids. Broadening to open audiences. |
| Video 1 placement report shows app or CTV placements | Layer 8 (placements) | Apply exclusions; pause the affected placements. | Adding placements. |
| Video 2 retention drops sharply in the first 15 seconds | Layer 1–2 (narrative continuity) | Tighten the continuity callback to Video 1. | Lowering the 50% gate. |
| Video 2 retention declines steadily | Layer 3 (pacing) | Cut the mechanism section; add an on-screen proof point earlier. | Changing the audience. |
| Mid-step CTR healthy, mid-step conversion low | Layer 4 (landing page scent or friction) | Check headline match to Video 2; reduce form fields; check mobile load. | Pausing LinkedIn, Meta, or Shorts. |
| Mid-step conversion healthy, booked calls low | Layer 1 (hand-raiser offer) | Change the CTA wording or the offer; check the SDR response SLA. | Cutting the sprint without checking routing. |
| Demos booked, SQO low | Layer 6–7 (qualification or handoff) | Review ICP tier of bookings; review AE context and reason codes. | Calling it a traffic problem. |
| Platform conversions down sharply, CRM flat | Layer 5 (tracking) | Run synthetic test; repair sGTM or CAPI first. | Pausing the play or changing bids. |
| CP-SQO at or below target, holdout shows positive lift, pool volume adequate | Scale | Increase Stage 1 budget by a bounded step (for example, 20% per 14 days) and increase Stages 2–4 in the same ratio. | Scaling Stage 1 alone (creates a bottleneck). |
| CP-SQO above 1.4× target for two consecutive review periods | Deprecate or re-architect | Escalate to a human with the post-mortem. | Continuing at the same budget. |

**"Minimum sample" in this table** means the §10.2 formula, not a fixed count of impressions.

### 10.4 Experiment Plan Summary

| Experiment | Hypothesis | Primary metric | Pass | Fail | Next step |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Video 1 hook A/B | A problem-first hook outperforms a result-first hook on counted-view rate | Counted view rate | Winner exceeds loser by the pre-registered effect | No difference | Keep the better-performing hook and move on; do not iterate the rest of the video |
| Tier A holdout (PB-11) | Tier A viewers produce more SQOs per dollar than matched non-Tier-A viewers | SQO per 1,000 exposed users, 60–90 days | Positive lift above the pre-registered minimum | No lift or negative lift | Keep Stage 1–2 for awareness value only; cut Stage 3–4 spend or change the mid-step offer |
| Offer test in Branch 2b | An alternate mid-step offer converts better among non-converting Tier A viewers | Mid-step conversion | Pass the pre-registered effect | No difference | Keep the original offer; move on |

---

## 11. Common Failure Modes and Anti-Patterns

1. **Letting placements eat the budget.** Left at defaults, YouTube campaigns spend on mobile apps and connected TV. The result is very low CPVs with almost no B2B viewers. *Fix:* placement exclusions and CTV bid adjustment on day 1, verified in the pre-flight gate.
2. **Lowering the 50% gate to fill the pool.** A 25% gate produces a bigger pool of weaker viewers, and the expensive channels then spend on people who never engaged with the proof. *Fix:* Hold the gate. If the pool is too small, increase Stage 1 reach or extend the window.
3. **Treating a landing-page visit as a 50% viewer.** A site visit without video engagement is a different and weaker signal. *Fix:* The canonical definitions in §4 separate them. Tier B has limited channels.
4. **Generic intent keywords.** Terms such as "what is X" attract students and researchers, and the CPVs look cheap while SQOs do not appear. *Fix:* Keep only operational pain and competitor terms in Stage 1.
5. **Fabricated or unverified proof.** A script with a specific percentage or a named customer that has no `claim_id` is a compliance risk and a credibility risk. *Fix:* Pre-flight gate (§3). Every number in every asset carries a `claim_id`.
6. **Creepy SDR outreach.** An alert that tells a rep "this account watched 50% of our video" leads to an outreach email that sounds like surveillance. *Fix:* The alert opens with the mid-step asset or the problem it covers.
7. **Suppression not enforced.** Showing Video 1 to someone who is already in the hand-raiser sprint, or showing a tour to someone who booked a call, signals poor operations. *Fix:* Verify suppression in the synthetic test every 6 hours.
8. **Evaluating on 7-day last-click ROAS.** Cold viewers rarely convert within seven days, so the play looks broken when it is working. *Fix:* 45–90 day cohort window, triangulated attribution, holdout.
9. **Running the play without a holdout.** Platform-reported lift is not proof of incremental pipeline. *Fix:* Run PB-11 before scaling Stage 3–4.
10. **Scaling Stage 1 alone.** More Video 1 impressions without more Tier A capacity creates an unfunded bottleneck. *Fix:* Scale in the 50 / 20 / 18 / 12 ratio.
11. **Mixing offers inside one window.** Sending both a tour and an audit to the same viewer splits the message and makes the test unreadable. *Fix:* One mid-step offer per instance.

---

## 12. Next Decision (Decision Log Entry at Each Review)

At each 30-day review and at the 60–90 day gate, the owner records one of the following decisions in the experiment log:

- **Scale** the play by the bounded step in §10.3 (CP-SQO at or below target, holdout lift positive, pool adequate).
- **Iterate** one layer, using the diagnostic table (one layer per cycle, maximum two cycles).
- **Hold** spend and run PB-11 to resolve the open question about Tier A value.
- **Deprecate** the play, or the affected branch, with a written post-mortem.
- **Escalate** to a human when the play crosses a motion boundary (§2), requires a new claim, or needs a new offer.

---

## 13. Canonical YAML Agent Spec

Agents parse this block to provision audiences, enforce suppression, check the pre-flight gate, and run the decision rules.

```yaml
playbook_id: "PB-01"
name: "YouTube Video Waterfall to Multi-Channel Hand-Raiser Engine"
status: "ESTABLISHED"                 # ESTABLISHED = mechanics documented; thresholds unvalidated
version: "3.0.0"
owner_role: "Paid Media Lead / GTM Engineering"
autonomy_tier: "L3_SUPERVISED_CLOSED_LOOP"

budget_allocation:
  planning_budget_usd: 12000          # ASSUMPTION: calibrate from account data
  stage_split_pct:
    stage_1_video1_attraction: 50
    stage_2_video2_mechanism: 20
    stage_3_midstep_multichannel: 18
    stage_4_handraiser_sprint: 12
  daily_pacing_tolerance_pct: 15
  hard_monthly_cap_enforced: true

preflight_gate:                       # Refuse launch unless all true
  icp_and_antiicp_defined: true
  crm_exclusions_loaded: true
  every_number_has_claim_id: true
  scripts_approved: true
  midstep_asset_tested: true
  sgtm_synthetic_test_passed: true
  hand_raiser_owner_and_slack_channel: true
  baseline_cp_sqo_recorded: true
  holdout_plan_defined: true

audiences:
  A1_V1_VIEWERS:  { definition: "counted view of Video 1 (30s skippable; engagement; 10s Shorts/in-feed)", window_days: 30 }
  A2_V2_50PCT:    { definition: "played 50%+ of Video 2", window_days: 30 }
  B_SITE_ENGAGED: { definition: "companion page session >=30s and not A2", window_days: 30, tier: "B" }
  MIDSTEP_ENGAGED:{ definition: "tour >=60% completed OR work email submitted on mid-step", window_days: 30 }
  HR_DECLARED:    { definition: "booked call, demo form, or pricing/audit request", window_days: "until_resolved" }

branches:
  branch_0_non_watcher:
    entry: "no counted view of Video 1"
    allowed_stages: ["stage_1"]
    video1_cap_per_7d: 2
    cooldown_days_after_60d_no_view: 60
  branch_1_partial_viewer:
    entry: "A1 and not A2 after 30d window"
    allowed_stages: ["stage_2"]
    video2_cap_per_7d: 3
    expiry_days: 30
    tier_b_channels: ["rlsa_non_brand", "linkedin_proof_card_low_freq"]
  branch_2_tier_a_midstep:
    entry: "A2"
    suppress: ["stage_1", "stage_2"]
    window_days: 21
    channels: ["linkedin", "meta", "google_rlsa", "youtube_shorts"]
    mid_step_offer_options: ["interactive_tour", "benchmark_audit", "live_workshop"]
    one_offer_per_instance: true
  branch_2b_no_conversion:
    entry: "A2 and no MIDSTEP_ENGAGED after 21d"
    action: ["proof_led_remessage", "one_alternate_offer_test", "45d_low_freq_nurture"]
  branch_3_handraiser:
    entry: "MIDSTEP_ENGAGED"
    window_days: 14
    email_days: [0, 2, 5, 9, 13]
    sales_alert:
      condition: "icp_tier IN ['Tier_1','Tier_2']"
      channel: "slack_hot_signals"
      response_sla_minutes: 5           # aligned with SOP 05
      opener_rule: "never reference video watch time or ad exposure"
  exit:
    on_booked: ["suppress_all_acquisition", "handoff_to_ae"]
    on_no_show: "one_reschedule_email_then_stop_after_two_attempts"

exclusions:
  global:
    - "crm_active_customers"
    - "crm_open_opps_stage_1_plus"
    - "crm_demo_booked_last_30d"
    - "employees_agencies_competitors"
    - "freemail_and_anti_icp_from_retargeting"
  placements:
    mobile_app_categories: "excluded"
    kids_and_gaming: "excluded"
    connected_tv_bid_adjust_pct: -100
  platform_hygiene:
    meta_audience_network: false
    linkedin_audience_expansion: false

tracking:
  architecture: "sgtm_first_party_subdomain"
  click_ids: ["gclid", "gbraid", "wbraid", "li_fat_id", "fbclid", "_fbc", "_fbp"]
  utm_content_pattern: "pb01_s{stage}_v{variant}"
  fast_loop: "demo_booked_icp_qualified within 2h"
  revenue_loop: "stage_2_sqo and closed_won daily, value-weighted"
  synthetic_qa_interval_hours: 6

decision_engine:
  kill_rules:
    - metric: "stage_1_cpv_usd"
      condition: "> 0.14 sustained, after sample-size minimum"
      action: "ROTATE_HOOK_AND_AUDIT_PLACEMENTS"
    - metric: "stage_3_midstep_cvr"
      condition: "below pre-registered floor after sample-size minimum"
      action: "AUDIT_MESSAGE_MATCH_AND_FRICTION_BEFORE_BID_CHANGE"
    - metric: "blended_cp_sqo_vs_target"
      condition: "> 1.4x for two consecutive review periods"
      action: "ESCALATE_TO_HUMAN_POST_MORTEM"
  scale_rules:
    - condition: "cp_sqo <= target AND holdout_lift > pre_registered_min AND tier_a_pool_adequate"
      action: "INCREASE_STAGE_1_BY_BOUNDED_STEP_AND_PROPORTIONALLY_EXPAND_STAGES_2_TO_4"
```

---

## Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nVideo 1 + Video 2 + Tier A RLSA"]
    L2["Level 2: Advanced\nFull multichannel Stage 3-4"]
    L3["Level 3: Expert\nPB-11 validated, automated scaling"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Video 1 to custom-intent segments, Video 2 remarketing to counted viewers, Tier A used only for Google RLSA and Shorts. | Two approved videos; Google Ads; claim library. | Tier A pool fills above platform minimums and RLSA lift is visible. |
| **2. Advanced** | Full Stage 3 multichannel (LinkedIn, Meta via companion-page bridge) and Stage 4 hand-raiser sprint with email and SDR alerts. | sGTM tracking; CRM sync; SDR SLA. | Hand-raisers and SQOs are measurable on a 45-90 day cohort. |
| **3. Expert** | PB-11 holdout validates Tier A premium; scaling rules automated within caps; creative rotation via PB-108. | Holdout design; rules engine. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

---

## Related Playbooks & Templates

- **Schema & Lifecycle Governance:** [PB-00: Agent Playbook Schema, Autonomy Contracts & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md)
- **Validation experiment for this play:** [PB-11: YouTube 50% Viewer Holdout Validation](./11-exp-youtube-50pct-viewer-holdout-validation.md)
- **Adjacent Agent Playbooks:** [PB-02: Interactive Tool / Grader Magnet](./02-interactive-tool-magnet-to-retargeting-blitz.md) · [PB-03: Competitor Displacement](./03-competitor-displacement-surround-sound.md) · [PB-06: Live Workshop Waterfall](./06-webinar-and-live-workshop-conversion-waterfall.md)
- **Core Methodologies:** [07. Full-Stack Agentic Demand Systems](../03-core-methodologies/07-full-stack-agentic-demand-systems.md) · [08. Multi-Channel Paid Funnels & Orchestration](../03-core-methodologies/08-multi-channel-paid-funnels-and-orchestration.md) · [09. High-Traffic B2B Acquisition Engines](../03-core-methodologies/09-high-traffic-b2b-acquisition-engines.md) · [10. End-to-End Conversion Engineering](../03-core-methodologies/10-landing-pages-tracking-and-message-match.md)
- **Execution SOPs & Templates:** [SOP 04: Paid Creative Testing](../05-sops/04-paid-creative-testing-sop.md) · [SOP 05: Lead Routing & Speed-to-Lead](../05-sops/05-lead-routing-and-speed-to-lead-sop.md) · [SOP 06: Full-Funnel Google Ads & Multi-Channel Setup](../05-sops/06-full-funnel-google-multichannel-setup-sop.md) · [Template 04: Experiment Brief & Log](../06-templates/04-experiment-brief-and-log.md) · [Template 08: Multi-Channel Funnel & LP Blueprint](../06-templates/08-multichannel-funnel-and-lp-blueprint.md)
- **Measurement:** [01. Hybrid Attribution Framework](../04-measurement-and-analytics/01-hybrid-attribution-framework.md) · [02. Incrementality Testing & MMM](../04-measurement-and-analytics/02-incrementality-and-mmm.md)
