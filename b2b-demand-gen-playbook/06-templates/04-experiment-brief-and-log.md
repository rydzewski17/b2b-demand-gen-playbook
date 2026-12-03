# Template 04: Growth Experiment Brief & Master Log

| Document Metadata | Fill In |
| :--- | :--- |
| **Experiment ID** | `[EXP-2026-014]` |
| **Experiment Title** | `[e.g., Interactive ROI Estimator vs. Static "Book a Demo" Hero CTA on Pricing Page]` |
| **Owner (DRI)** | `[Name — Role]` |
| **Funnel Lever** | `[Demand Creation / Demand Capture / CRO / Outbound / PLG Activation]` |
| **Status** | `[Proposed / Prioritized / Running / Analyzing / Shipped / Killed]` |
| **Target Dates** | **Start:** `[YYYY-MM-DD]` \| **End / Readout:** `[YYYY-MM-DD]` |

> **How to Use This Template:** Copy **Part A** for every individual test before building assets or spending budget. Maintain **Part B (Master Experiment Log)** as a persistent quarterly ledger reviewed in the Weekly Demand & RevOps Sync ([SOP 01](../05-sops/01-weekly-demand-operating-cadence.md)). Disciplined experimentation turns isolated wins into compounding institutional knowledge.

---

## Part A: Individual Growth Experiment Brief

### 1. Hypothesis & Evidence
*Structure every hypothesis strictly as: **Because we observed [data/qualitative evidence], if we change [specific variable] for [target segment], then [primary metric] will improve by [expected lift], measured by [exact metric] over [duration].***

- **Underlying Evidence / Insight:** `[e.g., Hotjar scrollmaps & 12 Gong calls show Mid-Market buyers leave the Pricing page (74% bounce) because they want a rough budget range before talking to Sales.]`
- **Formal Hypothesis:** `[If we replace the secondary "Contact Sales" button on the Pricing page with an ungated 3-slider Interactive Price Estimator (feeding directly into an instant demo scheduler), then Declared-Intent Demo Submissions from Pricing page visitors will increase by >= 25% without decreasing SAL Accept Rate.]`

---

### 2. Prioritization Score (ICE Framework)

*Score each dimension from **1 (Low)** to **10 (High)**. Prioritize experiments scoring **>= 7.0 average** (or >= 21/30 total).*

| Dimension | Score (1–10) | Rationale |
| :--- | :---: | :--- |
| **Impact** *(Potential pipeline/revenue upside if it wins)* | `[e.g., 9]` | `[Pricing page is our #1 highest-intent conversion URL (38% of inbound SQOs)]` |
| **Confidence** *(Strength of buyer evidence / prior benchmarks)* | `[e.g., 7]` | `[Direct buyer requests in Gong + proven CRO pattern in SaaS]` |
| **Ease** *(Speed & low engineering/creative effort to ship)* | `[e.g., 7]` | `[Can build in 3 days using no-code calculator widget + existing scheduler]` |
| **ICE Average Score** *`(I + C + E) ÷ 3`* | **`[7.7]`** | **Priority Tier:** `[P1 — Ship This Sprint]` |

---

### 3. Metrics Design (Primary, Secondary & Guardrail)

*Never run a test with only a vanity primary metric. Always pair with a **Guardrail Metric** so you don't "win" click-through rate while destroying lead quality or pipeline conversion.*

| Metric Type | Exact Metric Definition | Current Baseline | Minimum Detectable / Success Target | Source of Truth |
| :--- | :--- | :---: | :---: | :--- |
| **Primary Metric (Decision Maker)** | `[Pricing Page -> Qualified Demo Booked Rate (%)]` | `[2.4%]` | `[>= 3.0% (+25% relative lift)]` | `[CRM + Analytics]` |
| **Secondary Leading Metric** | `[Estimator Completion Rate & Form Start-to-Submit %]` | `[N/A / 18%]` | `[>= 45% estimator completion]` | `[GA4 / PostHog]` |
| **Guardrail Metric (Do No Harm)** | `[Demo -> SAL Accept Rate (%) & Non-ICP Share (%)]` | `[78% SAL / 14% Non-ICP]` | `[SAL Accept Rate must stay >= 72%]` | `[CRM Pipeline Report]` |

---

### 4. Experimental Design & Sample / Duration Rules

- **Test Methodology:** `[Select One: 50/50 A/B Split Test | Geo-Holdout / Matched-Market Lift | Time-Series Pre/Post | Isolated Ad Set Sandbox]`
- **Target Audience / Traffic Scope:** `[e.g., All non-customer visitors to /pricing on Desktop & Mobile (exclude internal IPs & active opps)]`
- **Sample Size & Statistical Power:**
  - *High-Traffic B2B (>2,000 sessions/variant/month):* Run to **95% statistical confidence** (80% power) and minimum **14 full days** (2 complete business-week cycles) to avoid day-of-week skew.
  - *Low-Traffic / Enterprise B2B (<1,000 sessions or <50 conversions/month):* Do **not** wait 9 months for 95% p-value on tiny tweaks. Test bold step-change bets, require minimum **14–28 days + minimum spend/volume floor**, and evaluate using **directional Bayesian probability (>= 80% chance to beat control)** triangulated with qualitative buyer/sales feedback.
- **Calculated Min Sample / Spend Floor:** `[e.g., 1,500 visitors per variant OR 28 days max]`
- **Early Stop / Kill Rule:** `[Stop immediately if form submission rate drops > 35% after 48 hours OR technical tracking defect occurs.]`

---

### 5. Control vs. Variant Specification

| Element | Control (A — Current Live) | Variant (B — Treatment) |
| :--- | :--- | :--- |
| **Experience / Asset** | `[Static 3-tier pricing cards + "Request Pricing" gated form]` | `[Interactive 3-slider estimator showing ballpark range + instant Chili Piper demo booking]` |
| **Tracking / UTM / Event ID** | `[exp_2026_014_control]` | `[exp_2026_014_variant_b]` |
| **Visual / Figma / Doc Link** | `[URL]` | `[URL]` |

#### Pre-Launch QA Checklist
- [ ] Tracking events (`experiment_viewed`, `primary_conversion`) verified in staging/preview for both Control and Variant.
- [ ] Sample Ratio Mismatch (SRM) check scheduled for `T+48 hours` (confirm split is within `48%–52%`).
- [ ] Zero overlapping conflicting experiments running on the same URL/audience.
- [ ] SDRs notified of Variant B experience so discovery calls match what buyers saw.

---

### 6. Readout & Decision Record *(Complete Within 48 Hours of Test End)*

| Metric | Control (A) | Variant (B) | Relative Lift (%) | Confidence / Signal Strength |
| :--- | :---: | :---: | :---: | :---: |
| **Sample Size (Visitors / Accounts / Spend)** | `[___]` | `[___]` | `—` | `—` |
| **Primary Metric:** `[___]` | `[___]` | `[___]` | `[+/-___%]` | `[e.g., 94% Bayesian / p=0.04]` |
| **Secondary Metric:** `[___]` | `[___]` | `[___]` | `[+/-___%]` | `—` |
| **Guardrail Metric:** `[___]` | `[___]` | `[___]` | `[+/-___%]` | `[Pass / Fail]` |

- **Final Decision:** `[ ] SHIP / SCALE (Make Variant B new Control)` \| `[ ] ITERATE (Follow-up Test)` \| `[ ] KILL (Revert to Control)`
- **Key Learning (Institutional Memory — 2–3 Sentences):** `[Summarize *why* this won or failed, including qualitative Gong/SRA feedback, so future team members never repeat a dead-end test.]`
- **Follow-Up Action / Next Experiment ID:** `[e.g., Roll estimator out to Paid Search landing pages in EXP-2026-019]`

---

## Part B: Master Quarterly Experiment Log

*Keep this central log updated every Monday. Target velocity: **4–8 completed experiments per month** across Paid Creative, CRO, Outbound Plays, and Lifecycle/PLG.*

| Exp ID | Quarter | Lever | Experiment Title | ICE | Primary Metric | Result / Lift | Guardrail | Decision | DRI | Link / Notes |
| :--- | :---: | :--- | :--- | :---: | :--- | :--- | :---: | :---: | :--- | :--- |
| `EXP-2026-001` | `2026-Q2` | `CRO` | Ungated Interactive Product Tour on Homepage Hero | `8.3` | Demo Booked CVR | `+31% (2.1% -> 2.75%)` | `Pass (SAL 79%)` | **Shipped** | `[Owner]` | `[Scaled to all paid LPs]` |
| `EXP-2026-002` | `2026-Q2` | `Paid` | LinkedIn Thought Leader Ads (CEO/CTO) vs. Brand Page Ads | `8.7` | Cost / Engaged ICP Acct | `-48% Cost ($28 vs $54)` | `Pass (+19% SRA)` | **Shipped** | `[Owner]` | `[Moved to 40% of LI budget]` |
| `EXP-2026-003` | `2026-Q2` | `Outbound` | Funding Announcement Trigger vs. Champion Job Change Trigger | `7.7` | Meeting Booked Rate | `0.6% vs. 4.8%` | `Pass` | **Killed Funding** | `[Owner]` | `[Retired generic funding play]` |
| `EXP-2026-004` | `2026-Q2` | `Capture` | Instant Calendar Modal vs. Async SDR Follow-Up on Demo Form | `9.0` | Demo -> Held Meeting % | `+42% (52% -> 74%)` | `Pass` | **Shipped** | `[Owner]` | `[Permanent CRO standard]` |
| `EXP-2026-___` | `[YYYY-Q#]` | `[Lever]` | `[Experiment Name]` | `[___]` | `[Metric]` | `[___]` | `[___]` | `[Status]` | `[Owner]` | `[Notes]` |

---

## Related Playbooks

- [Experimentation & Growth Loops](../04-measurement-and-analytics/04-experimentation-and-growth-loops.md)
- [CRO & Conversion Architecture](../03-core-methodologies/06-cro-and-conversion-architecture.md)
- [Incrementality & MMM](../04-measurement-and-analytics/02-incrementality-and-mmm.md)
- [SOP 01: Weekly Demand Operating Cadence](../05-sops/01-weekly-demand-operating-cadence.md)
- [SOP 04: Paid Creative Testing](../05-sops/04-paid-creative-testing-sop.md)
- [Template 02: Quarterly Demand Gen Plan](./02-quarterly-demand-gen-plan.md)
