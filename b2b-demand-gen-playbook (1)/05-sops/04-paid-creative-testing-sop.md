# SOP 04: Paid Creative Testing Sprint

| Metadata | Details |
| :--- | :--- |
| **Document ID** | `SOP-04` |
| **Primary Owner** | Paid Media Lead |
| **Co-Owners** | Creative/Design Lead, Product Marketing (PMM), Head of Demand Gen |
| **Cadence** | Bi-Weekly (14-Day Sprint Cycles) |
| **Last Reviewed** | `YYYY-MM-DD` (Update Quarterly) |
| **Core Objective** | Systematically produce, isolate, test, kill, and scale paid creative grounded in real buyer language—preventing ad fatigue and compounding pipeline efficiency across LinkedIn, Meta, YouTube, and Search. |

---

## 1. Purpose & Core Operating Principle

In modern B2B paid media, **creative is the primary targeting and efficiency lever**. Algorithmic bidding and narrow ICP lists saturate quickly; without a disciplined bi-weekly creative engine, frequency spikes, CTR collapses, and cost per SQO climbs 30–60% over a single quarter.

We test **hypotheses (angles and hooks)**, not random button colors, and we strictly isolate experimental spend from proven evergreen campaigns so losing tests never destabilize core pipeline generation.

---

## 2. Bi-Weekly Creative Sprint Lifecycle

```mermaid
flowchart LR
    D1["Days 1–2: Insight Mining\n(Gong Calls, SRA, Win/Loss)"] --> D2["Days 3–4: Modular Brief\n(Angles, Hooks, Formats)"]
    D2 --> D3["Days 5–7: Asset Production\n& QA Approval"]
    D3 --> D4["Days 8–14: Isolated Sandbox\nLaunch & Signal Collection"]
    D4 --> EVAL{"Day 14 Evaluation:\nHit Scale Threshold?"}
    EVAL -- "Winner" --> SCALE["Graduate to Evergreen\nScaling Campaign & Library"]
    EVAL -- "Iterate" --> ITER["Isolate Winning Hook;\nTest New Format/CTA"]
    EVAL -- "Loser" --> KILL["Pause & Log Learning\nin Creative Library"]
    SCALE -. "Feed Next Sprint" .-> D1
    KILL -. "Feed Next Sprint" .-> D1
```

---

## 3. Step-by-Step Bi-Weekly Sprint Procedure

### Step 1: Insight Mining (`Days 1–2`)
**Owner:** Paid Media Lead + PMM

Never brainstorm ad concepts in a vacuum. Before drafting a single brief, pull **minimum 5 verbatim buyer insights** from the prior 14 days:
1. **Gong / Call Recording Snippets:** Filter calls by `Stage = Discovery` and `Closed-Won`. Extract exact buyer phrasing around:
   - What finally forced them to look for a solution ("trigger event").
   - What failed with their incumbent tool or manual spreadsheet ("status quo pain").
   - What skeptical objection almost killed the deal ("blocker objection").
2. **Self-Reported Attribution (SRA) Verbatims:** Review what recent high-intent demo leads typed into `"How did you hear about us?"` and which podcasts, LinkedIn creators, or competitor comparisons they cited.
3. **Top-Performing Organic / Dark Social Posts:** Identify the top 2 executive LinkedIn posts or community threads with the highest save/comment rate from ICP titles—these are pre-validated paid hooks (Thought Leader Ads / Whitelisting).
4. **Sales Objection Log:** Ask 2 AEs and 1 SDR: *"What question or skepticism did you hear repeatedly this week?"*

---

### Step 2: Modular Creative Matrix (`Days 3–4`)
**Owner:** Paid Media Lead + Creative Lead

Build every sprint batch using a **Modular Creative Matrix** so you can diagnose *why* an asset won or lost. Limit each sprint to **1–2 core variables tested at a time** (e.g., 3 Hooks × 1 Core Format, or 1 Proven Angle × 3 Formats).

| Variable Layer | Definition | Concrete B2B Examples |
| :--- | :--- | :--- |
| **1. Core Angle (Thesis)** | The strategic argument or Category Entry Point | Status-quo cost, Competitor displacement, Security/Compliance risk, Time-to-value |
| **2. Hook (First 3s / Headline)** | Pattern interrupt that stops ICP scroll | Contrarian stat, Verbatim buyer quote, "How [Peer Co] cut X by 62%", Pain-mirroring visual |
| **3. Format / Medium** | Visual delivery mechanism | Static comparison card, Document/Carousel ad, 45s Exec Thought Leader video, Product UI walkthrough GIF, Customer proof card |
| **4. Proof / Mechanism** | Why the buyer should believe you | Specific benchmark metric, Named customer logo + quote, Interactive workflow snippet, Third-party G2 badge |
| **5. CTA / Destination** | Friction level matched to funnel stage | **Creation:** Zero-click consumption, Thought Leader post, Ungated benchmark<br/>**Capture:** Interactive tour, ROI calculator, Book a 15-min technical demo |

**Sprint Output Target:** Produce **4–6 net-new creative variants** per bi-weekly sprint (e.g., 2 Demand Creation variants, 2 Proof/Objection-Handling Retargeting variants, 1–2 Direct Capture variants).

---

### Step 3: Budget Isolation & Campaign Architecture (`Days 5–7`)
**Owner:** Paid Media Lead

Protect evergreen performance by enforcing a strict **80 / 20 Budget Split** (or 70 / 20 / 10 for high-spend accounts > `$100K/mo`):

- **Evergreen Scaling Campaigns (80% of channel spend):** Contain **only** proven winning creatives that graduated from testing. Never drop untested creative directly into Evergreen if using automated delivery optimization (the algorithm will either starve the new ad or disrupt learning).
- **Creative Testing Sandbox Campaigns (20% of channel spend):**
  - Use **Even Ad Rotation** (e.g., LinkedIn "Rotate ads evenly" or dedicated ABO/ad-set splits on Meta) so every variant receives fair impression share.
  - Match the exact same ICP audience and landing page as the Evergreen benchmark so creative is the sole variable.
  - Apply strict UTM `utm_content` naming per [Template 05](../06-templates/05-utm-and-campaign-taxonomy.md) (e.g., `angle-soc2_hook-stat_fmt-carousel_v1`).

---

### Step 4: Statistical & Directional Kill-and-Scale Rules (`Day 14`)
**Owner:** Paid Media Lead | **Reviewer:** Head of Demand Gen

B2B audiences rarely generate consumer-scale sample sizes within 14 days. Therefore, apply **Minimum Spend & Impression Thresholds** paired with **Directional Leading Indicators** (for Creation) and **Downstream Pipeline Signals** (for Capture).

#### Minimum Evaluation Thresholds (Do Not Judge Before Reaching)
- **LinkedIn Feed / Thought Leader Ads:** Minimum **3,000 impressions** OR **$350–$500 spend per variant** (minimum 7 full days live).
- **Meta / YouTube (Retargeting / Broad ICP):** Minimum **5,000 impressions** OR **$250 spend per variant** (minimum 7 days).
- **Paid Search (RSA / Landing Page Copy):** Minimum **200 clicks** OR **20 conversions** per variant (minimum 14 days).

#### Decision Matrix: Kill, Iterate, or Scale

| Funnel Layer | Kill Criteria (Pause Immediately) | Iterate Criteria (Keep Hook, Swap Format/CTA) | Scale Criteria (Graduate to Evergreen) |
| :--- | :--- | :--- | :--- |
| **Demand Creation (Cold ICP)** | CTR < 0.35% (LinkedIn Single Image) or < 1.2% (Thought Leader Ad); Video 3s Thumbstop < 20% or Avg Watch Time < 4s; Engaged Account Cost > 1.5× benchmark | Strong Thumbstop / CTR (> 0.6% LI / > 2.0% TLA) **but** weak dwell time, saves, or landing page engagement | CTR >= 1.3× channel benchmark **AND** Dwell Time / Video Completion / ICP Account Engagement Cost in top quartile (top 25%) |
| **Retargeting / Education (Warm)** | CTR < 0.45% (LI) / < 0.7% (Meta); zero assisted site conversions after $500 spend | Strong CTR **but** high LP bounce rate (> 70%) -> fix message match on landing page | Assisted conversion rate or engaged session rate >= 1.25× control; positive qualitative replies/comments from ICP titles |
| **Demand Capture (High-Intent)** | Spend >= 2× Target Cost per Declared-Intent Lead with **0** conversions; OR > 50% of leads rejected by Sales as off-ICP | Cost per Lead on target **but** SAL Accept Rate < 60% -> tighten hook to qualify out non-ICP | Cost per Qualified SAL <= 0.85× Evergreen benchmark **AND** SAL Accept Rate >= 75% (or verified SQO generation) |

---

### Step 5: Creative Fatigue Thresholds & Refresh Triggers
**Owner:** Paid Media Lead (Audited Weekly)

Even winning Evergreen ads decay in finite B2B TAMs. Monitor rolling 14-day fatigue metrics every Monday:

| Fatigue Indicator | LinkedIn Threshold | Meta / Programmatic Threshold | Mandatory Action |
| :--- | :---: | :---: | :--- |
| **30-Day Rolling Frequency (Cold ICP)** | `> 4.5` | `> 6.0` | Rotate in 2 fresh winning variants from Creative Library; cap frequency. |
| **30-Day Rolling Frequency (Retargeting)** | `> 8.0` | `> 10.0` | Swap creative angle immediately; add 30-day recency exclusion for converters. |
| **CTR Decay (vs. First 14-Day Peak)** | `>= 25% drop` | `>= 30% drop` | Flag as `Fatiguing`; queue hook/visual refresh in next sprint. |
| **CPM / Cost per Engaged Account Creep** | `>= 25% increase` | `>= 25% increase` | Check audience saturation (% of TAM reached > 70%); expand lookalike/segment or refresh creative. |

---

### Step 6: Creative Winner Library & Institutional Memory
**Owner:** Paid Media Lead + Creative Lead

Every tested asset—**winners AND losers**—is logged in the **Master Creative Library** (Notion / Airtable / Repo) with:
- Asset thumbnail / video link & exact `utm_content` ID
- Target ICP Tier & Funnel Stage (Creation / Retargeting / Capture)
- Core Angle, Hook, Format, and CTA tags
- Spend, Impressions, CTR, Dwell/Thumbstop, Cost per Engaged ICP Account, SALs, SQOs
- **Verdict:** `Scaled (Evergreen)` | `Iterated` | `Killed` | `Fatigued/Retired`
- **Key Takeaway (1 sentence):** *Why did this work or fail?* (e.g., *"CFOs ignored 'AI automation' headline; 'Cut audit prep from 6 weeks to 4 days' drove 2.4× CTR and 3 SQOs."*)

---

## 4. Bi-Weekly Sprint Checklist

- [ ] 5+ fresh Gong/sales/SRA buyer verbatims pulled and pasted into the Sprint Brief.
- [ ] Modular matrix defines exact variable being isolated (Angle, Hook, Format, or CTA).
- [ ] All copy peer-reviewed by PMM for positioning accuracy and zero jargon fluff.
- [ ] All assets QA-checked for platform specs (safe zones, captions burned into video, mobile legibility).
- [ ] Standardized `utm_content` tags generated per [Template 05](../06-templates/05-utm-and-campaign-taxonomy.md).
- [ ] Sandbox campaign verified: Even Rotation ON, Audience Expansion OFF, Suppression Lists active.
- [ ] Prior sprint winners graduated to Evergreen; fatigued ads (>25% CTR decay) paused.
- [ ] Master Creative Library updated with results and 1-sentence learnings.

---

## 5. Escalation Triggers

- **Creative Bottleneck:** If design/video turnaround slips > 2 sprints in a row, escalate to VP Marketing to templatize modular Figma frames or allocate fractional creative production support.
- **Zero Winners in 2 Consecutive Sprints (28 Days):** Do not keep tweaking visual layouts. Trigger an immediate **Messaging & Audience Audit** with PMM and VP Sales to verify ICP fit, offer-market resonance, and Category Entry Points.

---

## Related Playbooks

- [Paid Media Architecture](../03-core-methodologies/04-paid-media-architecture.md)
- [Dark Social & Zero-Click Marketing](../03-core-methodologies/01-dark-social-and-zero-click.md)
- [Messaging & Category Design](../01-foundations/03-messaging-category-design.md)
- [Experimentation & Growth Loops](../04-measurement-and-analytics/04-experimentation-and-growth-loops.md)
- [SOP 01: Weekly Demand Operating Cadence](./01-weekly-demand-operating-cadence.md)
- [SOP 02: Campaign Launch & QA](./02-campaign-launch-and-qa-sop.md)
- [Template 04: Experiment Brief & Log](../06-templates/04-experiment-brief-and-log.md)
- [Template 05: UTM & Campaign Taxonomy](../06-templates/05-utm-and-campaign-taxonomy.md)
