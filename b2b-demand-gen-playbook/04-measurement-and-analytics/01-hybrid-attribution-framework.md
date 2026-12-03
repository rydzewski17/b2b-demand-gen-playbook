# Hybrid Attribution Framework

> **Applies to:** All B2B GTM Motions (SMB, Mid-Market, Enterprise, PLG/Hybrid) | **Primary Owner:** VP of Demand Generation & Head of Revenue Operations | **Review Cadence:** Monthly (Channel Calibration) & Quarterly (Board/CFO Reconciliation)

---

## 1. Executive Thesis: Measurement Is for Capital Allocation, Not Credit Attribution

Most B2B marketing attribution systems fail not because the software is misconfigured, but because leadership asks attribution to answer the wrong question. Attribution is routinely weaponized to justify headcount and claim credit ("Did Marketing or Sales source this deal?") rather than to answer the only question that compounds enterprise value: **"Where should we allocate the next marginal dollar of GTM capital to maximize qualified pipeline and net-new ARR?"**

In modern B2B—characterized by 6–10 buying committee stakeholders, 90–270+ day sales cycles, privacy-enforced cookie decay, and zero-click research across dark social—**no single attribution methodology can observe the full buyer journey**. Relying exclusively on software tracking systematically starves demand creation (podcasts, executive brand, communities, word-of-mouth, cold thought-leadership ads) and over-funds bottom-of-funnel demand capture (branded search, retargeting, direct traffic).

This playbook establishes the **3-Pillar Hybrid Attribution Framework**, combining:
1. **Self-Reported Attribution (SRA)** — captures *buyer-declared demand origination* and the dark funnel.
2. **Software Multi-Touch Attribution (MTA)** — captures *observable digital capture mechanics* and engagement paths.
3. **Dark Funnel & Blended Financial Efficiency** — enforces *P&L reality* so fractional credit never obscures unit economics.

---

## 2. Why Single-Touch & Black-Box Software MTA Fail in Modern B2B

Digital attribution software was architected in the early 2010s for single-player, cookie-persistent, click-driven journeys. Four structural shifts have broken click-only software attribution in B2B:

1. **Cookie Decay vs. B2B Sales Cycles:** Safari ITP, Firefox ETP, Brave, and mobile in-app browsers cap first-party JavaScript cookies at 1–7 days. If an ICP Director of Engineering reads a technical teardown on Day 1, discusses it internally for 45 days, and books a demo on Day 60, software attribution sees a brand-new `Direct` or `Organic Branded Search` session.
2. **The Multi-Threaded Buying Committee Blind Spot:** In mid-market and enterprise deals, the person who discovers your product (e.g., a staff engineer on Reddit or a VP on LinkedIn) is rarely the only person who converts. Often a junior analyst or procurement lead submits the demo form after searching your brand name on Google. Contact-level UTM tracking disconnects the catalyst from the converter.
3. **Zero-Click & Dark Funnel Consumption:** High-trust B2B buying happens where UTM parameters cannot survive: native LinkedIn feed posts, podcasts, private Slack/Discord communities (e.g., Pavilion, WizOps, RevGenius), peer text messages, analyst briefings, live events, and AI answer engines (ChatGPT, Perplexity, Claude) that synthesize recommendations without passing referrer strings.
4. **Selection & Click Bias:** Algorithmic and last-touch MTA models systematically over-credit high-intent capture channels (`Branded Paid Search`, `Direct`, `Retargeting`) because buyers already convinced to evaluate your product inevitably touch those channels on their way to the form.

### Comparison of Attribution Methodologies

| Methodology | What It Measures | Structural Blind Spots | Primary Failure Mode | Best Operational Use |
| :--- | :--- | :--- | :--- | :--- |
| **First-Touch (Software)** | First tracked anonymous/known digital session | Misses dark funnel; over-credits gated ebook traps & top-of-funnel blog traffic with 0% intent | Over-funding low-intent content syndication and gated PDFs | Directional view of *digital* net-new discovery (with SRA overlay) |
| **Last-Touch (Software)** | Final tracked touchpoint before form submission | Completely blind to demand creation; attributes 50%+ of pipeline to Direct / Branded Search | Cutting brand/awareness spend until branded search volume collapses 2 quarters later | Optimizing capture-stage landing pages & conversion UX |
| **Rule-Based MTA (U/W-Shaped)** | Fixed weights across key funnel milestones | Arbitrary weights; still limited to trackable clicks and logged CRM campaigns | Treating fractional "influenced pipeline" as incremental revenue | Auditing multi-touch engagement across complex ABM accounts |
| **Algorithmic / Black-Box MTA** | Markov chains / Shapley values over click paths | Garbage-in, garbage-out: models only what is logged; breaks below ~500 opps/quarter | False precision—execs trust decimal outputs that ignore 60% of dark-funnel touches | Channel-mix diagnostics *only* in high-velocity SMB/PLG (>1,000 opps/yr) |
| **3-Pillar Hybrid Attribution** | SRA (Why) + Software MTA (How) + Blended Finance (Truth) | Requires operational rigor in SRA normalization and cross-functional governance | Analysis paralysis if reporting tiers (Board vs. Channel) are not separated | **Universal B2B operating standard for budget allocation** |

---

## 3. The 3-Pillar Hybrid Attribution Architecture

The Hybrid Framework treats attribution as **triangulation**, not a single dashboard column. Each pillar answers a distinct operational question and compensates for the blind spots of the other two.

```mermaid
flowchart TD
    subgraph DF["Demand Creation (Dark Funnel)"]
        A1["Exec Brand & Organic Social"]
        A2["Podcasts & Communities"]
        A3["Peer Referrals & AI Search"]
        A4["Zero-Click Paid Thought Leadership"]
    end

    subgraph DC["Demand Capture (Trackable Digital)"]
        B1["Branded & Non-Brand Search"]
        B2["Review Sites (G2 / Gartner)"]
        B3["Website & Comparison Pages"]
        B4["High-Intent Demo / Pricing Forms"]
    end

    subgraph PILLARS["3-Pillar Measurement Layer"]
        P1["Pillar 1: Self-Reported Attribution (SRA) — Captures the 'Why' & Origination Catalyst"]
        P2["Pillar 2: Software MTA (UTM + CRM) — Captures the 'How' & Capture Path"]
        P3["Pillar 3: Blended Efficiency & Dark Funnel — Enforces P&L Reality (MER, Blended CAC)"]
    end

    DF -->|"Builds Mental Availability"| DC
    DF -->|"Buyer Declares Catalyst"| P1
    DC -->|"First/Last UTM + Campaign History"| P2
    B4 --> P1
    B4 --> P2

    P1 --> REC["Reconciliation & Conflict Engine"]
    P2 --> REC
    P3 --> REC

    REC --> DEC1["Channel-Level Optimization (Paid Search, CRO, Retargeting Caps)"]
    REC --> DEC2["Executive Capital Allocation (Creation vs. Capture Budget Split)"]
```

### Pillar 1: Self-Reported Attribution (SRA) — The "Why"
SRA captures the buyer's unprompted narrative of what triggered their evaluation. When implemented as a required free-text field on high-intent forms, buyers routinely disclose exact catalysts invisible to software: *"Listened to your CTO on Lenny's Podcast," "Former colleague at Stripe recommended you,"* or *"Saw Jane's LinkedIn post about SOC2 automation."*

### Pillar 2: Software Multi-Touch Attribution (MTA) — The "How"
Software MTA tracks every click, UTM parameter, pageview, CRM campaign member, and account-level engagement across the buying committee. It answers: *"Once a buyer entered the market, which digital touchpoints captured, educated, and converted them?"*

#### Standard Rule-Based MTA Weighting Formulas
When deploying rule-based MTA inside your BI warehouse (rather than paying $60K+/yr for opaque SaaS black boxes), standardize on **Position-Based (W-Shaped)** for sales-led B2B or **Full-Path** for enterprise ABM:

1. **U-Shaped (Lead-Gen Focus — SMB/Mid-Market):**
   $$W_{\text{FT}} = 0.40, \quad W_{\text{LC}} = 0.40, \quad W_{\text{intermediate}, i} = \frac{0.20}{k}$$
   Where $FT$ = First Touch, $LC$ = Lead Creation (Declared Intent), and $k$ = count of touches between $FT$ and $LC$. (If $k=0$, $W_{\text{FT}} = 0.50, W_{\text{LC}} = 0.50$.)

2. **W-Shaped (Pipeline Creation Focus — Recommended B2B Standard):**
   $$W_{\text{FT}} = 0.30, \quad W_{\text{LC}} = 0.30, \quad W_{\text{OC}} = 0.30, \quad W_{\text{intermediate}, i} = \frac{0.10}{k}$$
   Where $OC$ = Opportunity Creation (SQO touchpoint—e.g., pricing page visit, case study, G2 review, or webinar attended by any buying committee member prior to Stage 1 SQO).

3. **Full-Path (Enterprise ABM / Closed-Won Influence):**
   $$W_{\text{FT}} = 0.225, \quad W_{\text{LC}} = 0.225, \quad W_{\text{OC}} = 0.225, \quad W_{\text{CW}} = 0.225, \quad W_{\text{intermediate}, i} = \frac{0.10}{k}$$

4. **Time-Decay (High-Velocity / Short Cycle <30 Days):**
   $$w_i = 2^{-\frac{t_{\text{conv}} - t_i}{h}}, \quad W_i = \frac{w_i}{\sum_{j=1}^{n} w_j}$$
   Where $t_{\text{conv}} - t_i$ is days prior to conversion and $h$ is the half-life (typically 7 days for SMB, 14–21 days for Mid-Market).

5. **Algorithmic / Markov Removal Effect (For >1,000 Opps/Year Only):**
   $$\text{Removal Effect}_c = 1 - \frac{P(\text{Conversion} \mid \text{Channel } c \text{ removed})}{P(\text{Conversion}_{\text{baseline}})}$$
   Normalize removal effects so $\sum_c W_c = 1.0$. *Warning:* Never apply Markov attribution to datasets with fewer than 500–1,000 closed opportunities per year; transition matrices become sparse and unstable.

### Pillar 3: Dark Funnel Proxies & Blended Financial Efficiency — The "Truth"
Pillar 3 prevents attribution theater. Even if every channel claims 4x ROAS via overlapping influenced-pipeline math, the CFO only cares whether total GTM spend produces efficient net-new ARR.

Track five mandatory Pillar 3 metrics monthly:
- **Blended Marketing Efficiency Ratio (Pipeline MER):** $\frac{\text{Total Qualified Pipeline Created (\$)}}{\text{Total Marketing Spend (Media + Tech + Agency + Headcount)}}$
- **Direct / Branded Declared Intent Velocity:** Monthly count of ICP-qualified hand-raisers arriving via `Direct` or `Organic/Paid Branded Search` (the #1 leading indicator of Dark Funnel demand creation).
- **Branded Search Impression & Query Volume:** Monthly exact-match search volume for `[Brand Name]` + `[Brand Name pricing/demo/reviews]` via Google Search Console & Google Ads.
- **Blended CAC & Payback Period:** $\text{Blended CAC} = \frac{\text{Total S\&M Spend}_{t - \text{lag}}}{\text{New Logos Acquired}_t}$ (see `../01-foundations/04-unit-economics-funnel-math.md`).
- **Organic Share of Pipeline:** Percentage of total SQO dollars originating from non-paid sources (SRA Organic/Peer/Dark Social + Organic Search).

---

## 4. Exact SRA Form Implementation & Normalization Taxonomy

### Form UX & Engineering Specifications
Implementing SRA incorrectly destroys data quality. Follow these strict rules:

1. **Field Label:** `"How did you hear about us?"` (Simple, conversational, unambiguous).
2. **Input Type:** **Single-line free-text input** (`<input type="text">`), **NEVER a dropdown**. Dropdowns suffer from severe primacy bias (top 2 options capture 40–60% of clicks regardless of reality) and force nuanced answers like *"Watched your VP of Eng on YouTube"* into useless buckets like *"Online Search."*
3. **Requirement Rule:**
   - **High-Intent Sales Forms** (Book a Demo, Contact Sales, Pricing Request, Custom Quote): **Required** (`minlength="2"`). Empirically, making a single-line SRA field required on high-intent B2B forms causes `<0.5%` conversion rate impact while increasing attribution signal quality dramatically.
   - **PLG Self-Serve Signups:** Optional on Step 1, or required inside the 2-step post-signup onboarding survey (paired with role/use-case questions).
   - **Low-Intent Forms** (Newsletter, Webinar): Optional or omitted to minimize friction.
4. **Placeholder Text:** Use neutral, non-leading placeholder copy: `"e.g., colleague, LinkedIn, podcast, Google..."` — rotate or keep balanced so you don't bias buyers toward a single channel.
5. **CRM Field Architecture (Immutable + Normalized):**
   - `sra_raw_text` (Text, 255 chars — **write-once / immutable** on first Declared Intent submission; never overwrite on subsequent form fills).
   - `sra_channel_group` (Picklist — standardized Tier-1 bucket).
   - `sra_sub_source` (Text — specific podcast, exec name, community, or event).
   - `sra_classification_confidence` (Float 0–1 — populated by automated classification).

### Canonical SRA Normalization Taxonomy

Normalize `sra_raw_text` nightly via a deterministic Regex layer first (covers ~70% of entries cleanly) followed by a structured LLM classification batch job (low-temperature prompt constrained to the enum below) for ambiguous text, with a 15-minute weekly RevOps QA audit on `Unclassified` or low-confidence entries.

| `sra_channel_group` | `sra_sub_source` Examples | Raw Buyer Input Examples | Classification Priority / Edge-Case Rule |
| :--- | :--- | :--- | :--- |
| **Organic Social / Exec Brand** | `LinkedIn - CEO`, `LinkedIn - Organic`, `X/Twitter`, `YouTube` | *"Saw Sarah's post on LinkedIn"*, *"Follow you guys on LI"*, *"YouTube teardown"* | If buyer mentions an ad explicitly (*"LinkedIn ad"*), route to `Paid Social`. Otherwise default to Organic Social. |
| **Peer Referral / Word of Mouth** | `Colleague`, `Former Coworker`, `Investor/VC`, `Agency/Consultant` | *"Our VP Ops used you at Datadog"*, *"Friend recommended"*, *"Slack group peer"* | Highest-converting bucket. Tag `Champion Job Change` if former user of the product. |
| **Community / Dark Social** | `Pavilion`, `RevGenius`, `Reddit`, `WizOps`, `Private Slack` | *"Mentioned in Rands Slack"*, *"r/devops thread"*, *"Substack newsletter"* | Distinguish named communities from generic 1:1 referrals for community ROI tracking. |
| **Podcast / Audio** | `[Podcast Name]`, `Own Podcast` | *"Heard your founder on SaaStr"*, *"20VC episode"* | Extract exact show name into `sra_sub_source` to measure sponsor vs. guest ROI. |
| **Organic Search** | `Google`, `Bing`, `Technical Blog` | *"Googled SOC2 automation"*, *"Found your comparison blog"* | Cross-check against UTM `gclid` in reconciliation; buyers often call Paid Search "Google." |
| **AI Search / LLM** | `ChatGPT`, `Perplexity`, `Claude`, `Gemini` | *"Asked ChatGPT for best ETL tools"*, *"Perplexity recommended you"* | Track as a standalone category—fastest-growing discovery surface in B2B. |
| **Paid Social** | `LinkedIn Ads`, `Meta Ads`, `Reddit Ads` | *"Saw an ad on LinkedIn"*, *"Sponsored post in my feed"* | Only use when buyer explicitly signals paid/ad exposure. |
| **Review Sites & Analysts** | `G2`, `Gartner`, `Forrester`, `TrustRadius` | *"Top rated on G2"*, *"Gartner Magic Quadrant"* | High bottom-of-funnel signal; pair with G2 buyer intent logs. |
| **Events & Field** | `Conference`, `Exec Dinner`, `Webinar` | *"Met at AWS re:Invent booth"*, *"Joined your webinar last month"* | Map exact event name for field marketing pipeline ROI. |
| **Outbound / Sales** | `Cold Email`, `Cold Call`, `LinkedIn DM` | *"Alex emailed me"*, *"SDR reached out last week"* | Critical anti-double-counting bucket; prevents Marketing from claiming Outbound-sourced inbound hand-raisers. |
| **Existing / Brand Familiarity** | `Used Previously`, `Existing Customer`, `Partner` | *"Used you at my last company"*, *"Our Salesforce partner"* | Route `Used Previously` to `Champion Job Change` sub-source. |
| **Unusable / Blank** | `Null`, `Junk` | *"asdf"*, *"internet"*, *"don't remember"* | Monitor rate; if >12% of submissions are junk, audit bot traffic or form UX. |

### BI / Warehouse Metric Specification (`mart_hybrid_attribution`)

Implement the unified attribution table at the **Opportunity (Account-Level)** grain so buying-committee touches roll up properly instead of breaking when Contact A clicks and Contact B books the demo.

```sql
-- Conceptual Warehouse Spec: mart_hybrid_attribution (Grain: opportunity_id)
WITH opp_base AS (
    SELECT
        o.opportunity_id,
        o.account_id,
        o.created_date,
        o.sqo_date,
        o.close_date,
        o.stage_name,
        o.is_sqo,
        o.is_won,
        o.arr_amount,
        o.primary_contact_id
    FROM crm_opportunities o
    WHERE o.opportunity_type = 'New Business'
),

-- Pillar 1: Pull first immutable SRA from Primary Contact OR earliest Declared Intent contact on Account within 180d prior to SQO
account_sra AS (
    SELECT
        c.account_id,
        c.sra_raw_text,
        c.sra_channel_group,
        c.sra_sub_source,
        c.declared_intent_at,
        ROW_NUMBER() OVER (
            PARTITION BY c.account_id
            ORDER BY CASE WHEN c.contact_id = o.primary_contact_id THEN 0 ELSE 1 END,
                     c.declared_intent_at ASC
        ) AS rn
    FROM crm_contacts c
    JOIN opp_base o ON c.account_id = o.account_id
    WHERE c.sra_raw_text IS NOT NULL
      AND c.declared_intent_at BETWEEN DATEADD(day, -180, o.sqo_date) AND o.sqo_date
),

-- Pillar 2: Account-Level Software Touchpoints (UTM sessions + CRM Campaign Members) within 180-day lookback
account_touches AS (
    SELECT
        o.opportunity_id,
        t.touch_id,
        t.touch_timestamp,
        t.utm_channel_group,
        t.utm_campaign,
        t.touch_type, -- 'first_touch', 'lead_creation', 'intermediate', 'opp_creation'
        COUNT(*) OVER (PARTITION BY o.opportunity_id) AS total_touches,
        ROW_NUMBER() OVER (PARTITION BY o.opportunity_id ORDER BY t.touch_timestamp ASC) AS touch_asc,
        ROW_NUMBER() OVER (PARTITION BY o.opportunity_id ORDER BY t.touch_timestamp DESC) AS touch_desc
    FROM opp_base o
    JOIN unified_touchpoints t
      ON t.account_id = o.account_id
     AND t.touch_timestamp BETWEEN DATEADD(day, -180, o.sqo_date) AND o.sqo_date
    WHERE t.is_meaningful_touch = TRUE -- Excludes automated email opens, bot clicks, internal staff
),

-- Compute Software Last-Touch & W-Shaped Weights
software_summary AS (
    SELECT
        opportunity_id,
        MAX(CASE WHEN touch_asc = 1 THEN utm_channel_group END) AS sw_first_touch_channel,
        MAX(CASE WHEN touch_desc = 1 THEN utm_channel_group END) AS sw_last_touch_channel,
        COUNT(DISTINCT touch_id) AS account_touch_count
    FROM account_touches
    GROUP BY 1
)

SELECT
    o.opportunity_id,
    o.account_id,
    o.sqo_date,
    o.arr_amount,
    o.is_won,
    COALESCE(s.sra_channel_group, 'Missing / No SRA') AS sra_channel_group,
    s.sra_sub_source,
    s.sra_raw_text,
    COALESCE(sw.sw_first_touch_channel, 'Untracked / Direct') AS sw_first_touch_channel,
    COALESCE(sw.sw_last_touch_channel, 'Untracked / Direct') AS sw_last_touch_channel,
    sw.account_touch_count,
    -- Hybrid Reconciliation Classification
    CASE
        WHEN s.sra_channel_group = 'Outbound / Sales' THEN 'Outbound-Assisted Inbound'
        WHEN s.sra_channel_group IN ('Organic Social / Exec Brand', 'Podcast / Audio', 'Community / Dark Social', 'Peer Referral / Word of Mouth', 'AI Search / LLM')
             AND sw.sw_last_touch_channel IN ('Direct', 'Organic Branded Search', 'Paid Branded Search')
             THEN 'Dark Funnel Created -> Branded Captured'
        WHEN s.sra_channel_group = 'Organic Search' AND sw.sw_last_touch_channel = 'Paid Non-Brand Search'
             THEN 'Paid Capture (Buyer Perceived Organic)'
        WHEN s.sra_channel_group = sw.sw_last_touch_channel
             THEN 'Direct Alignment'
        ELSE 'Multi-Signal / Review'
    END AS hybrid_reconciliation_state
FROM opp_base o
LEFT JOIN account_sra s ON o.account_id = s.account_id AND s.rn = 1
LEFT JOIN software_summary sw ON o.opportunity_id = sw.opportunity_id;
```

---

## 5. Reconciling Conflicts Between SRA and Software UTM/MTA

In mature B2B demand programs, **SRA and Software Last-Touch disagree 45%–70% of the time.** This disagreement is not a bug—it is the exact signal that reveals how demand creation feeds demand capture.

### How a 120-Day Multi-Stakeholder Buyer Journey Splits Across Pillars

```mermaid
sequenceDiagram
    autonumber
    participant VP as "VP Engineering (Buyer 1)"
    participant DF as "Dark Funnel (Podcast / LinkedIn / Slack)"
    participant Eng as "Staff Engineer (Buyer 2)"
    participant Cap as "Capture Layer (Google / Website / CRM)"

    VP->>DF: Day 1: Hears CTO on Podcast (Zero UTM)
    VP->>DF: Day 24: Reads 3 LinkedIn posts (Zero-Click, mobile app)
    VP->>Eng: Day 52: Slacks internally "Check out Acme for our pipeline"
    Eng->>Cap: Day 55: Googles "Acme pricing" -> Clicks Paid Branded Ad (gclid logged)
    Eng->>Cap: Day 56: Submits Demo Form -> SRA: "My VP heard you on a podcast & follows you on LI"
    Note over Cap: Software Last-Touch credits: Paid Branded Search ($100%)
    Note over Cap: SRA credits: Podcast + Organic Social (Demand Creation)
    Note over Cap: Hybrid Verdict: Creation = Dark Funnel; Capture = Branded Search (Do NOT scale branded bids as "demand gen")
```

### The Attribution Conflict Decision Matrix

Use this matrix during monthly budget reviews whenever SRA and Software Attribution disagree:

| SRA Input (Buyer Declared) | Software Last-Touch / UTM | Diagnosis | Attribution Rule & Capital Action |
| :--- | :--- | :--- | :--- |
| **Podcast / LinkedIn / Peer / Community** | **Direct / Organic Branded / Paid Branded** | Classic Creation-to-Capture handoff. Dark funnel created the intent; branded search/website simply caught it. | Credit **Demand Creation** (SRA) for origination. Hold Branded Search to strict defensive Impression Share / CPC caps—never treat its ROAS as scalable growth. |
| **"Google Search" / "Online Search"** | **Paid Non-Brand Search (`gclid`)** | Buyers rarely distinguish paid ads from organic results on SERPs. Software is more accurate here. | Credit **Paid Non-Brand Search** (Software). Scale keyword groups until marginal CPA hits target (validate via incrementality). |
| **Peer Referral / Existing Customer** | **Paid Social Retargeting (`utm_medium=paid_social`)** | Retargeting intercepted an already-sold buyer browsing LinkedIn. View/click was incidental. | Credit **Word of Mouth / Customer Advocacy** (SRA). Audit retargeting frequency caps; run a retargeting holdout test (`./02-incrementality-and-mmm.md`). |
| **Outbound / Cold Email / SDR** | **Direct / Organic Website Demo Form** | Prospect received an outbound email, researched privately, and converted inbound instead of replying. | Classify as **Outbound-Assisted Inbound**. Credit Outbound for sourcing to prevent Marketing from over-claiming and to keep SDR incentives aligned. |
| **LinkedIn Ad / Paid Social** | **Direct / Organic Branded (Weeks Later)** | View-through dark funnel effect: buyer saw a zero-click LinkedIn Thought Leader Ad, didn't click, and searched later. | Credit **Paid Social** (SRA). This proves zero-click paid social works *despite* poor platform click-through CPA. |
| **AI Search (ChatGPT / Perplexity)** | **Direct / Referral (`chatgpt.com`)** | Buyer asked an LLM for category recommendations and navigated directly to your site. | Credit **AI Search / AEO (Answer Engine Optimization)**. Double down on category-defining documentation, G2 reviews, and structured comparison pages. |
| **"Don't remember" / Blank / Junk** | **Paid Lead Gen Form (Native LI / Content Syndication)** | Low brand salience; buyer impulsively clicked a frictionless form with weak buying intent. | Audit **Lead-to-SQO conversion rate**. If <5%, cut budget regardless of low CPL. |

---

## 6. Board-Level vs. Channel-Level Reporting Views (Two-Tier Governance)

The fastest way to destroy marketing credibility with a CFO or Board is to present fractional multi-touch attribution numbers that don't tie to the P&L. Separate reporting cleanly into two tiers:

| Dimension | Tier 1: Executive & Board View | Tier 2: Channel & Growth Ops View |
| :--- | :--- | :--- |
| **Audience** | CEO, CFO, CRO, Board of Directors | CMO, VP Demand Gen, Paid Media, Content, RevOps |
| **Primary Question** | *"Is total GTM spend producing efficient, predictable ARR?"* | *"Which specific campaigns, creatives, and keywords should we scale or cut this week?"* |
| **Primary Attribution Lens** | **Blended Efficiency (Pillar 3) + Split-Funnel Sourced (SRA-Reconciled)** | **Software MTA (Pillar 2) + Raw SRA Patterns + Incrementality Multipliers** |
| **Core Metrics Shown** | Total SQO Pipeline ($), Net-New ARR, Blended CAC & Payback, Pipeline MER, CAC Ratio (Magic Number), Split-Funnel Conversion Rates (Declared Intent vs. Outbound vs. PLG) | Channel-level Calibrated iCPA, W-Shaped Pipeline Influence, Keyword/Ad-Set SQO Rate, SRA Sub-Source Velocity, Branded Search Demand Index |
| **Reporting Cadence** | Monthly & Quarterly | Weekly (Operating Cadence) & Monthly (Deep Dive) |
| **Explicitly Prohibited** | Showing "Marketing Influenced Pipeline = 180% of total pipeline"; presenting uncalibrated platform ROAS; celebrating MQL volume | Optimizing Google Ads bids off Blended MER; turning off zero-click LinkedIn ads solely because click-through CPL is high |

### Directional Benchmarks (Hybrid Attribution Health)

| Metric | Healthy Target Range | Warning Threshold | Diagnostic Meaning |
| :--- | :--- | :--- | :--- |
| **SRA Capture Rate (High-Intent Forms)** | `95% – 100%` | `< 85%` | Field is optional, hidden, or broken on a key conversion path |
| **SRA Meaningful Signal Rate** (Excl. "idk/asdf") | `82% – 92%` | `< 75%` | Bot spam, low-intent leads, or confusing form placeholder copy |
| **SRA vs. Software Discrepancy Rate** | `45% – 70%` | `< 20%` (unless 100% Paid Search) | `<20%` often signals you have zero brand/dark-funnel demand creation |
| **Dark Funnel Share of Declared Intent Pipeline** | `30% – 60%` (Mature Category) | `< 15%` | Over-reliance on expensive in-market paid capture; rising CAC risk |
| **Blended Marketing Pipeline-to-Spend (Pipeline MER)** | `4x – 8x` (Mid-Market/Ent); `3x – 5x` (SMB) | `< 3x` sustained over 2 quarters | Spend efficiency deteriorating or sales qualification broken |

---

## 7. Failure Modes & Anti-Patterns

1. **The "Dropdown SRA" Trap**
   - *Symptom:* 55% of demo requests report "Google Search" or "Other" as their source.
   - *Root Cause:* Using a dropdown menu forces buyers to pick the fastest/first plausible option instead of telling their actual story.
   - *Fix:* Replace with a required single-line free-text field and normalize downstream in the warehouse.
2. **The "Influenced Pipeline" Inflation Game**
   - *Symptom:* Marketing reports $40M in "Marketing-Influenced Pipeline" when total company pipeline is $18M.
   - *Root Cause:* Counting automated email opens, 1-second website visits, or post-SQO sales collateral downloads as "influence."
   - *Fix:* Enforce a strict `is_meaningful_touch = TRUE` filter, cap attribution at 100% fractional sum (never double-count total pipeline in Board decks), and shift primary accountability to **Split-Funnel Declared Intent SQO $** (`./03-pipeline-analytics-and-slas.md`).
3. **Contact-Only Attribution in Multi-Stakeholder Deals**
   - *Symptom:* Enterprise ABM ads look like they have 0% ROI because the VP who engaged with ads never filled out the form.
   - *Root Cause:* Joining UTMs strictly on `primary_contact_id` instead of rolling up to `account_id`.
   - *Fix:* Build all software MTA models at the **Account grain** within a 180-day pre-SQO lookback window.
4. **Over-Crediting Branded Search & Retargeting**
   - *Symptom:* Paid search looks like a 15x ROAS machine, so leadership doubles paid search spend and cuts content/podcasts; 6 months later total pipeline crashes.
   - *Root Cause:* Conflating capture with creation.
   - *Fix:* Separate Branded vs. Non-Brand Search in every report and calibrate both using incrementality pause/holdout tests (`./02-incrementality-and-mmm.md`).
5. **Treating SRA as Infallible Ground Truth**
   - *Symptom:* Cutting Paid Non-Brand Search because buyers type "Google" instead of "Google Ad."
   - *Root Cause:* Forgetting human memory limits (buyers don't remember ad formats or click paths from 3 months ago).
   - *Fix:* Always pair SRA with Software UTM data via the Conflict Decision Matrix.
6. **Overwriting First-Touch SRA on Repeat Conversions**
   - *Symptom:* Historical pipeline attribution mutates month-over-month as leads submit secondary forms.
   - *Root Cause:* Mapping form SRA directly to a mutable CRM field.
   - *Fix:* Make `sra_raw_text` write-once on first capture, and log subsequent submissions to an append-only `form_submission_events` table.

---

## Related Playbooks & Templates

- **Foundations:** [Demand Creation vs. Demand Capture](../01-foundations/01-demand-creation-vs-capture.md) | [ICP, Buying Committees & TAM](../01-foundations/02-icp-buying-committees-tam.md) | [Unit Economics & Funnel Math](../01-foundations/04-unit-economics-funnel-math.md)
- **Measurement & Analytics:** [Incrementality Testing & MMM](./02-incrementality-and-mmm.md) | [Split-Funnel Pipeline Analytics & SLAs](./03-pipeline-analytics-and-slas.md)
- **Core Methodologies:** [Dark Social & Zero-Click Marketing](../03-core-methodologies/01-dark-social-and-zero-click.md) | [Paid Media Architecture](../03-core-methodologies/04-paid-media-architecture.md) | [CRO & Conversion Architecture](../03-core-methodologies/06-cro-and-conversion-architecture.md)
- **SOPs & Templates:** [UTM & Campaign Taxonomy](../06-templates/05-utm-and-campaign-taxonomy.md) | [Weekly Demand Operating Cadence](../05-sops/01-weekly-demand-operating-cadence.md) | [Demand Gen Audit Scorecard](../06-templates/07-demand-gen-audit-scorecard.md)
