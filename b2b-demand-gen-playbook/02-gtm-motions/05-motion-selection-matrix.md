# Cross-Motion Selection & Hybrid Transition Matrix

> **Applies to:** CROs, CMOs, VPs of Demand Gen, Founders & RevOps Leaders Selecting, Auditing, or Scaling Multi-Motion B2B GTM Architectures | **Primary Owner:** Chief Revenue Officer & VP of Marketing / Demand Generation | **Review Cadence:** Semi-Annual Strategic Planning & Pre-Annual Operating Plan (AOP) Review

---

## 1. Strategic Premise: Why Motion-Market Fit Precedes Channel Optimization

The single most expensive mistake in B2B demand generation is **running the wrong GTM motion for your unit economics and buyer physics.** No amount of LinkedIn ad optimization can make an Enterprise ABM pod profitable on a $6,000 ACV product, and no amount of self-serve onboarding polish will make a $300,000 regulated core-banking platform close on a credit card.

Before selecting channels, headcount, or martech, leadership must align on **Motion-Market Fit**—and understand precisely *when* and *how* to layer a secondary hybrid motion without breaking the core engine.

### Motion Selection Decision Tree

```mermaid
flowchart TD
    A["Evaluate Product & Market Physics"] --> B{"Is Delivery Primarily Human Expertise / Custom Services?"}
    B -- "Yes (Gross Margin 45%-65%)" --> S["Motion 4: B2B Services & Advisory (Authority + Diagnostics + Referrals)"]
    B -- "No (Software / SaaS, Gross Margin 75%-85%+)" --> C{"Can an End User Reach Core 'Aha Moment' Alone in <30 Min?"}
    C -- "Yes (Low Setup Friction + Large TAM)" --> D{"Is Target Enterprise ACV >$50k with Multi-Team Expansion?"}
    D -- "No (<$25k ACV)" --> P1["Motion 2A: Pure Self-Serve PLG (Reverse Trial / Freemium + Loops)"]
    D -- "Yes ($50k-$250k+ Expansion Ceiling)" --> P2["Motion 2B: Hybrid PLG + Product-Led Sales (PLS + Workspace Clustering)"]
    C -- "No (Complex Integration, Data Migration, or Committee Buy-In Required)" --> E{"What Is Realistic Average ACV?"}
    E -- "$5k-$50k ACV (Large TAM, 1-3 Stakeholders)" --> V["Motion 3: High-Velocity SMB / Inbound-Led (Capture + <5 Min Routing + Group/1:1 Demos)"]
    E -- "$50k-$500k+ ACV (Finite TAM, 6-12+ Stakeholders)" --> ENT["Motion 1: Mid-Market & Enterprise Sales-Led / ABM (1:1 / 1:Few / 1:Many Pods)"]
```

---

## 2. Master Side-by-Side Comparison Matrix

Use this matrix as the canonical blueprint when auditing whether your channels, metrics, team ratios, and tech stack match your declared GTM motion.

| Dimension | 1. Enterprise & Mid-Market ABM | 2. PLG & Product-Led Sales (PLS) | 3. High-Velocity SMB Inbound | 4. B2B Services & Advisory |
| :--- | :--- | :--- | :--- | :--- |
| **Target ACV Range** | `$50k–$500k+` | `$1k–$25k` (Self-Serve) / `$25k–$250k+` (PLS Expansion) | `$5k–$50k` | `$30k–$500k+` (Annual Retainer / Project) |
| **Addressable Account TAM** | Small–Finite (`500–5,000` accounts) | Very Large (`50,000–1M+` accounts / end users) | Large (`15,000–250,000` accounts) | Narrow–Medium (`500–15,000` ICP firms; only need `10–40` wins/yr) |
| **Typical Sales Cycle** | `90–365+` days | `1–14` days (Self-Serve) / `30–90` days (PLS) | `14–60` days | `21–75` days (accelerated via Paid Diagnostic) |
| **Buying Committee Size** | `6–12+` stakeholders (Exec, Champion, Tech, InfoSec, Procurement) | `1` end user (land) → `3–6` stakeholders (IT/VP/Procurement on expand) | `1–3` stakeholders (Department Head + Finance/Founder) | `1–3` senior buyers (Founder, CMO/CRO, VP, or PE Operating Partner) |
| **Primary Demand Channels** | 1:1/1:Few ABX, LinkedIn Thought Leader Ads, Executive Dinners/EBCs, Signal-Based Outbound, Analyst Relations | Viral/Collaborative Loops, Programmatic & Template SEO, Ecosystem Marketplaces, Developer/Practitioner Content, Paid Search (Activation-Bidded) | Non-Branded High-Intent Search, Comparison/Alternative SEO, G2/Capterra, Paid Social (LinkedIn/Meta/YouTube), High-Intent Retargeting | Founder/Partner Authority (LinkedIn, Newsletter, YouTube, Podcasts), Flagship Benchmarks, Dark Social Communities, Client & Partner/VC Referrals |
| **Demand Creation vs. Capture Mix** | `65%–75%` Creation & Acceleration / `25%–35%` Capture | `60%` Product Loops & Organic / `40%` Search & Paid Capture | `60%–70%` Capture (early) → `50/50` Capture/Creation (at scale) | `80%` Authority Creation & Referrals / `20%` Direct Capture |
| **Primary Conversion Architecture** | Ungated POVs → Executive Dinner / Custom Diagnostic / Strategic Discovery → Scoped POV → Deal Room | Free Account / Reverse Trial → Aha Moment → In-App Paywall OR PQA Workspace Rollup → Consultative PLS AE | 2-Step Enriched Form → Instant AE Calendar (`<5 min`) / Interactive Product Tour / Daily Group Demo | High-Trust Content → Direct Partner Scoping Call → Paid Diagnostic / Architecture Audit → Core Retainer |
| **Attribution & Measurement Model** | Account-Level Progression, Self-Reported Attribution, Holdout/Lift Tests, Sourced + Accelerated Pipeline (`$`) | Product Telemetry Cohorts, Loop K-Factor, Cost Per Activated ICP Account (CPAA), PQA-to-ELA Conversion | Multi-Touch + Server-Side Offline Conversions (SQO Value Bidding), Marginal CAC, Geo-Lift / Incrementality | Self-Reported Attribution ("How did you hear about us?"), Pipeline-to-Capacity Ratio, Referral Yield, Diagnostic-to-Retainer `%` |
| **North-Star KPIs** | TAL Penetration, MQAs, Stage 2+ Pipeline (`$`), Multithreading Depth, Win Rate, Cycle Compression | Activation Rate, Time-to-Value (TTV), Free-to-Paid `%`, PQA Volume, Self-Serve + Expansion NRR | Speed-to-Lead (`<5 min`), Demo Show Rate, Cost Per SQO, Gross-Margin CAC Payback, Cohort Logo Churn | Delivery Utilization (`75%–82%`), Diagnostic-to-Retainer `%`, Gross Delivery Margin, Client Tenure, Inbound/Referral `%` |
| **Directional CAC Payback** | `14–28` months (requires `>115%` NRR) | `3–10` mo (Self-Serve) / `8–16` mo (Blended PLS) | `6–14` months (strictly churn-adjusted) | `1–4` months (often `<0` months when Paid Diagnostic covers sales cost) |
| **Directional LTV:CAC & Magic Number** | `3.5x–6x` LTV:CAC · `0.7–1.0` Magic Number | `5x–10x+` LTV:CAC · `1.0–1.5+` Magic Number | `3x–5x` Churn-Adjusted LTV:CAC · `0.8–1.2` Magic Number | `6x–12x+` LTV:CAC (low explicit CAC; constrained by partner time) |
| **Target Win Rate (Qualified Opp)** | `15%–28%` | `30%–45%` (PQA-sourced opps) | `22%–35%` | `35%–55%` (55%–75% post-Paid Diagnostic) |
| **Team Structure & Org Ratios** | Account Pods: `1 ABM Mgr : 6–10 AEs`; `1 SDR : 1–2 AEs`; `1 SE : 2–3 AEs` | Growth PM + Growth Eng + Lifecycle Marketer + Data/RevOps; PLS AEs layered only on PQAs (`1 PLS AE : 25–40 active PQAs/mo`) | Performance Marketer + SEO/CRO Lead + Marketing Ops; Full-Cycle SMB AEs (`1 SDR : 3–5 AEs` for recovery/outbound only) | Founder/Partners + Content Strategist/Ghostwriter + Part-Time Ops/CRM + Senior Delivery Pods (rarely need cold SDRs) |
| **Core Tech Stack** | CRM (SFDC), ABM/Intent (6sense/Demandbase/Common Room/Clay), LinkedIn Ads, Digital Sales Room (Dock/Aligned), Direct Mail (Sendoso) | Product Analytics (Amplitude/PostHog), CDP/Warehouse (Segment/Snowflake), Reverse ETL (Hightouch/Census), PQA Layer (Pocus/Koala/Endgame), Lifecycle (Customer.io) | CRM (HubSpot/SFDC), Instant Routing (Chili Piper/Default/RevenueHero), Enrichment (Clearbit/Clay), Interactive Demo (Navattic/Storylane), Google/LinkedIn/Meta CAPI | Lightweight CRM (HubSpot/Attio), Calendar (Cal.com/Calendly), Content Stack (Loom, Riverside, Substack/ConvertKit), Capacity/Billing (Harvest/Forecast/Stripe) |

---

## 3. Quantitative Motion Fit Scoring Rubric

If your team is debating which primary motion to commit to for the next 12–18 months, score your current business across these 5 dimensions (1–5 scale):

| Dimension | Score 1–2 (Points to PLG / SMB Velocity) | Score 3 (Hybrid Territory) | Score 4–5 (Points to Enterprise ABM / Advisory) |
| :--- | :--- | :--- | :--- |
| **1. Average Contract Value (ACV)** | `<$15k` ACV | `$15k–$60k` ACV | `>$60k` ACV (or `$100k+` custom advisory) |
| **2. Time-to-First-Value (TTV)** | `<15 minutes` self-serve without human help | `1–7 days` (lightweight setup / templates) | `2–12+ weeks` (integrations, data migration, security review, change management) |
| **3. Buyer Technical & Budget Autonomy** | End user can adopt & swipe corporate card independently | Manager can pilot; Director/VP signs invoice | C-suite, InfoSec, Legal & Procurement sign-off mandatory before usage |
| **4. Addressable Market Density (TAM)** | `>50,000` reachable ICP accounts | `5,000–50,000` ICP accounts | `<5,000` tightly defined ICP accounts |
| **5. Switching & Implementation Risk** | Low (standalone workflow, easy undo) | Moderate (connects to 1–2 systems of record) | High (mission-critical system, regulatory/downtime exposure) |

**Scoring Interpretation:**
- **5–10 Points:** Commit 80%+ of GTM resources to **PLG (Self-Serve)** or **High-Velocity SMB Inbound**. Do *not* hire Enterprise ABM managers or $300k OTE enterprise AEs yet.
- **11–16 Points:** Ideal **Hybrid Zone** — lead with **PLG + PLS** (if TTV <30 min) or **High-Velocity Inbound + Tiered Mid-Market Pods** (if human demo is needed).
- **17–25 Points:** Commit 80%+ of GTM resources to **Enterprise Sales-Led / ABM** (for software) or **Founder/Partner Authority + Paid Diagnostics** (for services). Attempting pure self-serve PLG here will produce an empty-state graveyard.

---

## 4. Hybrid Transition Playbooks (Scaling Beyond One Motion)

Almost every enduring B2B company past `$15M–$30M` ARR eventually runs a **two-motion hybrid** (one primary engine + one adjacent expansion engine). The graveyard of Series B–D startups is filled with companies that bolted on a second motion *too early* or *without structural separation*.

### Readiness Gate: When Are You Allowed to Add a Second Motion?
Do **not** launch a second motion until all three criteria are true:
1. Your **primary motion is repeatable and unit-economics positive** (consistent CAC payback within target band for ≥2 consecutive quarters).
2. You have **verified organic pull** from the target adjacent segment (e.g., Fortune 500 teams already swiping credit cards in your PLG product, or SMB leads consistently requesting enterprise security/governance).
3. You can fund a **dedicated owner/pod** for the new motion without cannibalizing >20% of the primary motion's budget or executive bandwidth.

---

### Playbook A: PLG → Enterprise ABM / PLS Hybrid (Moving Upmarket)
*Archetype: Figma, Slack, Notion, Linear, Miro, Loom, Vercel.*

| Phase | Trigger & Milestone | Core Execution Steps | Structural Guardrail |
| :--- | :--- | :--- | :--- |
| **Phase 1: Instrument Shadow IT (`$5M–$15M` ARR)** | ≥20 enterprise domains showing multi-workspace or ≥10 active free/Pro users | Deploy domain-level warehouse rollup + Reverse ETL to CRM; build PQA scoring; hire 2–3 consultative **PLS AEs** (not traditional cold-calling enterprise hunters) | Zero cold outbound to unactivated users; AEs work exclusively from PQA clustering triggers |
| **Phase 2: Enterprise Packaging & Governance (`$15M–$30M` ARR)** | Enterprise security/SSO requests blocking expansion | Ship SSO/SAML, SCIM, audit logs, admin console, SOC2 Type II; price Enterprise tier at 2x–3x Pro per seat with annual minimums (`$35k–$75k+`) | Never degrade the free/Pro tier to force upgrades; monetize *governance, security, and scale* |
| **Phase 3: Overlay Targeted ABX (`$30M+` ARR)** | PLS AEs have saturated warm bottom-up accounts and need executive access inside named F2000 logos | Launch Tier 1/2 ABX pods targeting CIOs/VPs at accounts with *existing bottom-up usage* ("Usage-Backed ABM"); run executive dinners & EBCs | Enforce **Comp Neutrality**: AEs receive credit for self-serve expansions in named accounts so they never sabotage self-serve checkout |

---

### Playbook B: High-Velocity SMB → Mid-Market / Enterprise ABM Hybrid
*Archetype: HubSpot, Monday.com, Gong, Rippling moving upmarket from `$10k` to `$100k+` ACV.*

- **The Trap:** Trying to use the exact same inbound SDRs, 30-minute one-call close AEs, and paid-search ads to sell `$100k` deals. SMB AEs fold under 6-month procurement cycles, and paid search yields small buyers.
- **Transition Sequence:**
  1. **Carve Hard Routing Floors First:** Draw an explicit employee-count / estimated-ACV line (e.g., `<200 employees` = SMB Inbound Velocity; `≥200 employees` = Mid-Market/Enterprise Pod). Never let SMB and Enterprise AEs fight over the same leads.
  2. **Build Dedicated Enterprise Proof Before Scaling Spend:** You cannot run Enterprise ABM with only 15-person startup logos on your website. Close 5–8 lighthouse mid-market/enterprise logos through founder-led selling first, document full P-H-I-O ROI case studies, and publish a public Trust Center.
  3. **Decouple Marketing KPIs by Segment:** Keep SMB Marketing accountable for **Monthly SQOs & <12-Month Payback**; measure Enterprise ABM strictly on **TAL Engagement, MQAs, and 2-Quarter Pipeline Creation ($)**. Blending them into one dashboard causes leadership to kill ABM at Day 60 for "looking too expensive."

---

### Playbook C: Enterprise Sales-Led → PLG / Try-Before-You-Buy Wedge
*Archetype: Snowflake, Datadog, Wiz, CrowdStrike, Salesforce adding interactive sandboxes, free developer tiers, or diagnostic tools.*

- **The Trap:** Attempting to rewrite a deeply complex enterprise platform into a `$49/mo` self-serve SaaS product overnight—consuming 18 months of engineering roadmap while enterprise bookings stall.
- **Transition Sequence (The "Wedge First" Approach):**
  1. **Stage 1 — Ungated Interactive Product Tours (Weeks 1–4):** Embed guided interactive tours (Navattic/Storylane) on core product and comparison pages so technical evaluators can click through real UI without waiting for an AE.
  2. **Stage 2 — Free Standalone Diagnostic / Sidecar Tool (Months 2–6):** Build a narrow, zero-setup free utility that solves a painful adjacent job-to-be-done (e.g., a free cloud misconfiguration scanner, SQL cost analyzer, or attribution grader). Use it as a high-trust PQL generator for your sales team.
  3. **Stage 3 — Time-Boxed Hosted Sandbox / Reverse Trial (Months 6–12):** Offer a pre-populated hosted sandbox with sample enterprise datasets so technical evaluators can validate architecture in 15 minutes before requesting an enterprise POV.

---

### Playbook D: B2B Services / Agency → Productized Service / SaaS Hybrid
*Archetype: Consultancies turning proprietary delivery frameworks, scripts, or benchmarks into recurring software or subscription products.*

- **The Trap:** Building software in secret for 12 months while neglecting client delivery, or funding a SaaS engineering team out of thin 50% service margins without validating standalone buyer willingness to pay (people who won't hire your agency).
- **Transition Sequence:**
  1. **Step 1 — Productize the Delivery Engine First:** Standardize one repeatable service wedge (e.g., fixed-scope `$12k` RevOps Audit or `$7.5k/mo` Creative Testing Sprint) with SOPs, templates, and internal automation scripts to lift gross margin from 50% → 65%+.
  2. **Step 2 — Bundle Software as an Internal Client Portal / Data Asset:** Give retainer clients login access to your proprietary benchmarking dashboard, monitoring tool, or workflow automator *included in their retainer*. Validate weekly active usage (do clients actually log in when you aren't on a call with them?).
  3. **Step 3 — Spin Out Standalone Self-Serve / Low-Touch Tier:** Once ≥15 non-agency customers pay for the software *without* buying consulting hours, separate the P&L, hire a dedicated Product/Growth lead, and use the Services firm's Founder Authority Engine as a zero-CAC launchpad for the SaaS product.

---

## 5. Multi-Motion Governance, Budget Allocation & Conflict Resolution

Running two motions simultaneously introduces territorial friction, budget cannibalization, and attribution turf wars. Codify these governance rules in your RevOps charter before launching a hybrid motion.

```mermaid
flowchart LR
    A["Total GTM Budget & Incoming Demand"] --> B["RevOps Rules of Engagement Engine"]
    B --> C{"Account Match Check"}
    C -- "Named Tier 1/2 Enterprise TAL" --> D["Motion 1: Enterprise ABM Pod (Comp Neutral on Self-Serve)"]
    C -- "Active Product Usage + ICP Fit (Non-TAL)" --> E["Motion 2: PLS Queue (PQA Threshold >=65)"]
    C -- "Inbound Demo Request (<Enterprise Floor)" --> F["Motion 3: High-Velocity SMB AE Instant Calendar"]
    C -- "Non-ICP / Sub-Floor ACV" --> G["Automated Self-Serve / Group Demo / Interactive Tour"]
```

### Multi-Motion Budget Allocation Formula (Incremental Efficiency Method)
Rather than splitting marketing budget politically ("50% to Enterprise, 50% to SMB"), allocate capital quarterly using **Weighted Pipeline Efficiency & Payback Ceilings**:

```text
1. Calculate Motion-Specific Fully-Loaded CAC Payback & S&M Magic Number:
   Motion_Magic_Number = (Net_New_ARR_Added_in_Motion_Q * 4) / Prior_Quarter_Motion_S&M_Spend

   Benchmarks:
   - Magic Number < 0.50: STOP scaling; fix positioning, win rate, or CAC leak before adding spend.
   - Magic Number 0.50 - 0.75: Hold budget flat; optimize conversion & cycle velocity.
   - Magic Number 0.75 - 1.00: Efficient growth; scale spend steadily (+15%-25% QoQ).
   - Magic Number > 1.00: Under-investing; aggressively shift incremental capital here.

2. Ring-Fence Exploratory Motion Budget ("70 / 20 / 10 Rule"):
   - 70% of GTM budget -> Core Proven Primary Motion (defend quarterly revenue target)
   - 20% of GTM budget -> Scaling Secondary Hybrid Motion (dedicated KPIs & longer payback runway)
   - 10% of GTM budget -> Experimental Bets (new channels, free sidecar tools, new geo/vertical)
```

### Four Non-Negotiable Conflict Resolution Rules
1. **Single CRM Source of Truth for Territory & Rules of Engagement (RoE):** Document explicit precedence rules (e.g., `Active Stage 2+ Enterprise Opp > Named Tier 1 TAL > Active PQA > Inbound Round-Robin`) enforced programmatically in CRM/routing software—never via Slack arguments.
2. **Separate Dashboards & Payback Horizons:** Never judge an Enterprise ABM pod on 30-day ROAS, and never let an SMB paid-search team hide behind "brand awareness" excuses when 60-day Cost-per-SQO spikes.
3. **Zero Channel-Conflict Compensation:** Whenever PLG and Sales-Led overlap on the same account, pay AEs on **total net new ARR booked on the account** (self-serve + invoice) above a defined threshold so reps act as trusted advisors rather than gatekeepers.
4. **Shared ICP & Messaging Spine:** Even with separate funnels, both motions must draw from the same core positioning and buyer narrative—if Enterprise ABM pitches "enterprise governance platform" while SMB ads pitch "cheap $19 quick-fix tool," buyers researching you across channels will experience brand whiplash.

---

## 6. Failure Modes & Anti-Patterns of Motion Transitions

| Failure Mode / Anti-Pattern | Diagnostic Symptom | Root Cause | Concrete Fix |
| :--- | :--- | :--- | :--- |
| **Premature Enterprise Pivot** | Company at `$3M` ARR hires 4 `$300k` OTE Enterprise AEs; 9 months later zero deals closed and runway is cut in half | Board pressure to "go upmarket" before product has SOC2, SSO, enterprise reference logos, or founder-validated enterprise repeatability | Founders must close the **first 5–8 enterprise logos personally** before hiring an enterprise sales pod or funding 1:1 ABM |
| **The "Frankenstein Funnel"** | Enterprise CFOs are pushed through a 14-day self-serve trial while `$6k` SMB leads get routed to 5-person ABM pods | Blending motions inside one undifferentiated website CTA and one shared CRM funnel | Segment cleanly at entry: offer distinct, clear conversion tracks (`Start Free` / `Interactive Tour` vs. `Talk to Enterprise Sales`) backed by real-time domain enrichment routing |
| **Enterprise AEs Starving PLG** | Product roadmap spends 80% of sprints on custom one-off enterprise features; self-serve activation & viral K-factor decay steadily | Big enterprise checks look louder in executive meetings than thousands of `$200/mo` self-serve upgrades | Ring-fence a dedicated **Product Growth Engineering Squad** (minimum 20%–30% of eng capacity) whose sole OKRs are Activation, TTV, and Self-Serve Loop Velocity |
| **Splitting Budget Across 3 Motions Too Early** | Mediocre results in PLG, SMB Inbound, *and* Enterprise ABM simultaneously | Lack of strategic focus; trying to copy Salesforce's multi-motion playbook with a 6-person marketing team | Under `$15M` ARR, run **one primary motion** (80%+ of resources) and at most **one adjacent wedge** (≤20%) |
| **Applying Primary-Motion Metrics to the New Motion** | New Enterprise ABM motion gets killed at Month 4 because "it hasn't produced Closed-Won ARR yet" | Judging a 180-day sales-cycle motion using a 30-day SMB inbound attribution window | Establish **Leading Milestone Gates** for new motions (Month 1–2: TAL & Signal Infra; Month 3–4: MQAs & Stage 2 Pipeline `$`; Month 6–9: Closed-Won & Win Rate) |

---

## Related Playbooks & Templates

- **GTM Motion Deep Dives:** [Enterprise & Mid-Market ABM](./01-enterprise-abm-sales-led.md) · [PLG & Product-Led Sales](./02-plg-and-product-led-sales.md) · [High-Velocity SMB Inbound](./03-high-velocity-smb-inbound.md) · [B2B Services & Advisory](./04-b2b-services-and-advisory.md)
- **Foundations:** [Demand Creation vs. Demand Capture](../01-foundations/01-demand-creation-vs-capture.md) · [ICP, Buying Committees & TAM Sizing](../01-foundations/02-icp-buying-committees-tam.md) · [Messaging & Category Design](../01-foundations/03-messaging-category-design.md) · [Unit Economics & Funnel Math](../01-foundations/04-unit-economics-funnel-math.md)
- **Core Methodologies:** [Dark Social & Zero-Click Demand](../03-core-methodologies/01-dark-social-and-zero-click.md) · [Signal-Based GTM & ABX](../03-core-methodologies/02-signal-based-gtm-and-abx.md) · [Paid Media Architecture](../03-core-methodologies/04-paid-media-architecture.md) · [CRO & Conversion Architecture](../03-core-methodologies/06-cro-and-conversion-architecture.md)
- **Measurement & SOPs:** [Hybrid Attribution Framework](../04-measurement-and-analytics/01-hybrid-attribution-framework.md) · [Incrementality & MMM](../04-measurement-and-analytics/02-incrementality-and-mmm.md) · [Pipeline Analytics & SLAs](../04-measurement-and-analytics/03-pipeline-analytics-and-slas.md) · [Experimentation & Growth Loops](../04-measurement-and-analytics/04-experimentation-and-growth-loops.md) · [Weekly Demand Operating Cadence](../05-sops/01-weekly-demand-operating-cadence.md)
- **Templates:** [Quarterly Demand Gen Plan](../06-templates/02-quarterly-demand-gen-plan.md) · [Marketing–Sales SLA Agreement](../06-templates/06-marketing-sales-sla-agreement.md) · [Demand Gen Audit Scorecard](../06-templates/07-demand-gen-audit-scorecard.md)
