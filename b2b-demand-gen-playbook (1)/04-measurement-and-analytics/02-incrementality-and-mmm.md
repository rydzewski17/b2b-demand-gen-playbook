# Incrementality Testing & Marketing Mix Modeling (MMM)

> **Applies to:** B2B Companies Spending >$30K/month in Paid Media or Multi-Channel Demand | **Primary Owner:** VP of Demand Generation & Marketing Analytics / RevOps | **Review Cadence:** Quarterly (Incrementality Test Calendar & MMM Calibration)

---

## 1. Attribution vs. Causality: The Core Economics Problem

Every attribution model—whether First-Touch, W-Shaped, or Self-Reported—measures **observed correlation**. It tells you who touched a channel before converting, not whether the conversion **would have happened anyway** had you spent $0 on that channel.

In paid digital advertising, ad platforms (Google, LinkedIn, Meta, programmatic DSPs) are algorithmically incentivized to exploit **selection bias**: their bidding algorithms actively hunt users who already exhibit high purchase propensity (existing website visitors, active pipeline accounts, buyers searching your brand name). Platform-reported ROAS therefore systematically over-credits capture/retargeting channels and under-credits cold demand-creation channels whose impact materializes weeks later without a click.

**Incrementality** measures the true counterfactual:

$$\text{Incremental Outcome} = \text{Outcome}(\text{Treatment: Spend On}) - \text{Outcome}(\text{Control: Spend Off})$$

### Core Incrementality Metrics & Formulas

| Metric | Formula | Operational Meaning |
| :--- | :--- | :--- |
| **Incremental Lift (%)** | $\frac{CR_{\text{treatment}} - CR_{\text{control}}}{CR_{\text{control}}}$ | Relative percentage gain caused strictly by the marketing intervention |
| **Incremental Conversions ($\Delta C$)** | $N_{\text{treatment}} \times (CR_{\text{treatment}} - CR_{\text{control}})$ | Net-new conversions that would *not* have existed without spend |
| **Incremental CPA ($\text{iCPA}$)** | $\frac{\Delta \text{Spend}}{\Delta C}$ | True acquisition cost per net-new conversion (replaces platform CPA) |
| **Incremental Pipeline Ratio ($\text{iPipe}$)** | $\frac{\Delta \text{SQO Pipeline (\$)}}{\Delta \text{Spend}}$ | True pipeline generated per incremental dollar spent |
| **Incrementality Factor ($\text{IF}$)** | $\frac{\Delta C}{\text{Platform-Attributed Conversions}}$ | Calibration multiplier applied to daily platform dashboards (`IF < 1.0` = platform over-claims; `IF > 1.0` = platform under-claims due to dark-funnel/view-through lift) |

**Example:** LinkedIn Retargeting reports 40 demo requests on $20,000 spend (Platform CPA = `$500`). A holdout test reveals that 30 of those 40 buyers would have booked a demo organically anyway ($\Delta C = 10$).
- $\text{Incrementality Factor (IF)} = 10 / 40 = 0.25$
- $\text{True iCPA} = \$20{,}000 / 10 = \$2{,}000$ (**4x more expensive** than the platform dashboard claimed).

---

## 2. The Measurement Triangulation Engine

No single causal method works for every B2B budget level or channel. High-performing GTM teams triangulate **Attribution (Daily/Weekly)**, **Incrementality Experiments (Quarterly Ground Truth)**, and **Lightweight MMM (Quarterly/Semi-Annual Budget Optimization)**.

```mermaid
flowchart LR
    subgraph DAILY["Daily / Weekly Signal"]
        MTA["Hybrid Attribution (SRA + Software MTA)"]
    end

    subgraph CAUSAL["Quarterly Ground Truth"]
        EXP1["Geo Holdout Tests (Paid Social / Display / Non-Brand)"]
        EXP2["Time-Based Pause Tests (Branded Search / Retargeting)"]
        EXP3["Platform Lift / Ghost Ads (High-Volume Proxy Events)"]
    end

    subgraph MODEL["Strategic Capital Model"]
        MMM["Lightweight B2B MMM (Adstock + Hill Saturation Curves)"]
    end

    EXP1 -->|"Calibrates IF Multipliers"| MTA
    EXP2 -->|"Calibrates IF Multipliers"| MTA
    EXP3 -->|"Calibrates IF Multipliers"| MTA

    EXP1 -->|"Bayesian Priors"| MMM
    EXP2 -->|"Bayesian Priors"| MMM

    MTA -->|"Calibrated Weekly iCPA"| OPT["Channel Bid & Creative Ops"]
    MMM -->|"Marginal CPA (mCPA) Curves"| ALLOC["Quarterly Budget Reallocation"]
```

---

## 3. Experimental Playbook 1: Geo-Based Holdout Tests (Matched Market Testing)

**Best For:** LinkedIn Ads, YouTube, Programmatic/ABM Display, Paid Non-Brand Search, Podcasts/OOH—any channel where buying-committee spillover breaks user-level randomization.

### Why Geo-Holdouts Beat User-Level Tests in B2B
In B2B, if you serve an ad to the VP of Sales (Treatment) and withhold it from the RevOps Manager at the *same company* (Control), the VP Slacks the RevOps Manager and contaminates the control group. Geographic (DMA, State, or Country) or **Account-Cluster Randomization** prevents buying-committee leakage.

### Execution Protocol (12-Week Cycle)
1. **Select Target Metric:** Choose the closest high-volume proxy to revenue that clears statistical power within 4–8 weeks:
   - Spend >$150K/mo: **Declared Intent ICP Leads** or **SQOs Created**.
   - Spend $30K–$150K/mo: **High-Intent ICP Website Sessions** (Pricing/Demo/Product page visits from verified ICP accounts) + Declared Intent Leads.
2. **Market Matching (Synthetic Control / GeoLift):**
   - Split US into 20–40 DMAs (or States/Regions), excluding extreme outliers (e.g., NYC/SF if HQ concentration creates massive variance, or pair them carefully via Synthetic Control).
   - Pull **8–12 weeks of historical weekly baseline data** per geo.
   - Use **GeoLift** (Meta open-source R package) or **CausalImpact** (Google Bayesian Structural Time-Series) to select treatment vs. control geo sets that minimize pre-period RMSE (`MAPE < 5%`) and achieve `>=80%` statistical power at your target MDE (typically `15%–25%` lift).
3. **Run the Test (4–6 Weeks) + Cooldown (2–4 Weeks):**
   - Increase spend by `+50% to +100%` in Treatment geos (or pause completely to `0` in Holdout geos for established channels).
   - **Mandatory B2B Cooldown Window:** Keep measuring for 2–4 weeks *after* turning spend back to normal to capture lagged B2B adstock (buyers who saw ads in Week 4 and converted in Week 6).
4. **Evaluate via Difference-in-Differences (DiD) / Synthetic Control:**

$$\hat{\tau}_{\text{DiD}} = (\bar{Y}_{\text{Treat, Post}} - \bar{Y}_{\text{Treat, Pre}}) - (\bar{Y}_{\text{Control, Post}} - \bar{Y}_{\text{Control, Pre}})$$

### BI / SQL Evaluation Spec (Matched-Market DiD)

```sql
-- Conceptual Warehouse Spec: geo_incrementality_did_eval
WITH weekly_geo_metrics AS (
    SELECT
        g.geo_id,
        g.experiment_group, -- 'treatment' or 'control'
        CASE
            WHEN d.week_start < DATE '2026-04-01' THEN 'pre'
            WHEN d.week_start BETWEEN DATE '2026-04-01' AND DATE '2026-05-15' THEN 'test_plus_cooldown'
        END AS period_flag,
        SUM(d.declared_intent_icp_leads) AS icp_di_leads,
        SUM(d.sqo_pipeline_usd) AS sqo_pipeline_usd,
        SUM(s.channel_media_spend_usd) AS media_spend_usd
    FROM fact_geo_demand_weekly d
    JOIN dim_experiment_geos g ON d.geo_id = g.geo_id
    LEFT JOIN fact_geo_media_spend_weekly s
      ON d.geo_id = s.geo_id AND d.week_start = s.week_start AND s.channel = 'linkedin_cold'
    WHERE d.week_start BETWEEN DATE '2026-01-15' AND DATE '2026-05-15'
    GROUP BY 1, 2, 3
),
group_totals AS (
    SELECT
        experiment_group,
        period_flag,
        SUM(icp_di_leads) AS leads,
        SUM(sqo_pipeline_usd) AS pipe_usd,
        SUM(media_spend_usd) AS spend_usd
    FROM weekly_geo_metrics
    WHERE period_flag IS NOT NULL
    GROUP BY 1, 2
)
SELECT
    -- Expected Treatment Leads if it had grown at Control's Pre->Post rate
    t_post.leads AS actual_treat_leads,
    t_pre.leads * (c_post.leads / NULLIF(c_pre.leads, 0)) AS counterfactual_treat_leads,
    t_post.leads - (t_pre.leads * (c_post.leads / NULLIF(c_pre.leads, 0))) AS incremental_leads,
    (t_post.spend_usd - t_pre.spend_usd * (c_post.spend_usd / NULLIF(c_pre.spend_usd, 0))) AS incremental_spend_usd,
    -- True Incremental CPA
    (t_post.spend_usd - c_post.spend_usd) /
        NULLIF(t_post.leads - (t_pre.leads * (c_post.leads / NULLIF(c_pre.leads, 0))), 0) AS icpa_usd
FROM group_totals t_post
JOIN group_totals t_pre  ON t_pre.experiment_group = 'treatment' AND t_pre.period_flag = 'pre'
JOIN group_totals c_post ON c_post.experiment_group = 'control'  AND c_post.period_flag = 'test_plus_cooldown'
JOIN group_totals c_pre  ON c_pre.experiment_group = 'control'   AND c_pre.period_flag = 'pre'
WHERE t_post.experiment_group = 'treatment' AND t_post.period_flag = 'test_plus_cooldown';
```

---

## 4. Experimental Playbook 2: Platform Conversion Lift, Ghost Ads & PSA Tests

**Best For:** High-velocity SMB / PLG motions (>300 conversions/month per platform) or upper-funnel engagement validation on Google, Meta, and LinkedIn.

### Comparing Randomized Ad-Server Holdout Architectures

| Method | How It Works | Pros | Cons / B2B Pitfalls |
| :--- | :--- | :--- | :--- |
| **Intent-to-Treat (ITT) Audience Holdout** | Randomly split target audience 80/20 before auction; 20% never targeted | Zero wasted media spend; simple to set up (e.g., ABM account list split in CRM) | Diluted signal if ad reach is <50% (many treatment users never actually see an ad, inflating required sample size) |
| **PSA (Public Service Announcement) Test** | Control group wins auctions and is served a charity/blank ad | Isolates auction-winning users cleanly | **Expensive** (you pay full CPMs for blank ads) and **biased** (PSA ads have different CTR/quality scores, altering auction pacing) |
| **Ghost Ads / Predicted Ghost Ads** | Ad server runs auction normally; when a Control user wins, platform suppresses the ad, logs a "ghost impression," and serves the runner-up advertiser | **Gold standard:** Zero wasted control spend, identical auction dynamics, minimal variance | Only available natively inside major platforms (Google Conversion Lift, Meta Lift, LinkedIn Brand/Conversion Lift) with minimum spend thresholds ($30K–$100K+) |

### B2B Account-Split Holdout (The DIY ABM Equivalent of Ghost Ads)
If you lack native platform lift minimums (common on LinkedIn under $50K/mo), execute an **Account-Level Matched Holdout**:
1. Take your Tier 1 & Tier 2 target account list (minimum 1,000 accounts, stratified by industry, employee band, and existing intent score).
2. Randomly assign **75% Treatment** (uploaded to LinkedIn Matched Audiences / 6sense / Demandbase) and **25% Pure Holdout** (explicitly added to **Exclusion Lists** across all paid campaigns).
3. Run for 90 days. Measure **Account-Level Declared Intent Rate**, **Outbound Reply Rate Lift** (testing the "air cover" hypothesis), and **SQO Creation Rate** across Treatment vs. Holdout accounts in your CRM.

---

## 5. Experimental Playbook 3: Time-Based On/Off Pause Tests (Branded Search & Retargeting)

**The Single Highest-ROI Incrementality Test in B2B:** Every B2B team spending >$5K/month on **Branded Paid Search** should run a Branded Search Pause Test within their first 60 days.

### Branded Search Incrementality Protocol
1. **Baseline (4 Weeks):** Track daily totals across `Paid Branded Clicks + Organic Branded Clicks` (via Google Search Console), `Total Branded-Session Declared Intent Leads`, and `Competitor Auction Insights` (Impression Share of competitors bidding on your brand).
2. **Test Design (Switchback or Geo Split):**
   - *Preferred:* Pause Branded Paid Search in 50% of matched geos for 4 weeks.
   - *Alternative (Low Traffic):* **2-Week Switchback** (2 wks ON -> 2 wks OFF -> 2 wks ON -> 2 wks OFF) to neutralize day-of-week and end-of-quarter seasonality.
3. **Calculate Organic Recapture Rate & True iCPA:**

$$\text{Organic Recapture Rate} = \frac{\text{Organic Branded Clicks}_{\text{OFF}} - \text{Organic Branded Clicks}_{\text{ON}}}{\text{Paid Branded Clicks}_{\text{ON}}}$$

$$\text{Incremental Clicks} = \text{Paid Branded Clicks}_{\text{ON}} \times (1 - \text{Organic Recapture Rate})$$

4. **Decision Rule:**
   - If Organic Recapture Rate is `85%–95%` (common when you rank #1 organically and no aggressive competitors are conquesting), your effective Branded iCPA is **6x–20x higher** than Google Ads reports. Cut Branded Search spend by 70–90% (keep only an exact-match defensive rule triggered via script *only* when competitor Impression Share exceeds 15%).
   - If competitors aggressively conquest your brand terms with comparison ads and Recapture Rate drops to `50%–65%`, retain Branded Search strictly on exact-match `[brand name]` + `[brand pricing]` with a strict Target Impression Share / max CPC ceiling.

### Directional Incrementality Factor (IF) Benchmarks by B2B Channel

Use these directional priors before running your own tests—then replace them with your own experimentally derived multipliers:

| Channel / Campaign Type | Typical Platform Attribution Bias | Directional Incrementality Factor (`IF`) | Key Driver of Variance |
| :--- | :--- | :--- | :--- |
| **Branded Search (No Competitor Bidding)** | Severe Over-Claim | `0.05 – 0.20` | Organic #1 link captures 80–95% of clicks for free |
| **Branded Search (Heavy Conquesting)** | Moderate Over-Claim | `0.25 – 0.45` | Competitor comparison ads siphon indecisive buyers |
| **Website Retargeting (Static Display/Social)** | Severe Over-Claim | `0.15 – 0.35` | Retargeting catches active evaluators already returning |
| **Non-Brand High-Intent Paid Search** | Slight Over-Claim | `0.65 – 0.90` | Depends on your organic SEO rank for those exact terms |
| **Review Sites (G2 / Capterra Paid Placement)** | Moderate Over-Claim | `0.40 – 0.70` | Organic profile vs. sponsored competitor displacement |
| **Cold Paid Social (LinkedIn Thought Leader / Video)** | **Severe Under-Claim** | `0.85 – 1.40+` | Click-based platforms miss dark-funnel view-through conversions (`IF > 1.0` is common!) |
| **Podcast Sponsorships / Newsletter Ads** | **Severe Under-Claim** | `0.90 – 1.50+` | Zero trackable clicks; lift shows up in Direct & Branded Search |

---

## 6. Lightweight B2B Marketing Mix Modeling (MMM)

Traditional CPG Marketing Mix Modeling requires millions in media spend, 3+ years of weekly retail scanner data, and massive consulting retainers. **Lightweight B2B MMM** adapts modern open-source Bayesian MMM (e.g., **PyMC-Marketing**, **Google Meridian**, or **Meta Robyn**) to B2B data realities.

### 4 Mandatory Adaptations for B2B MMM
1. **Model Qualified Pipeline (SQO $) or Declared Intent ICP Leads—NOT Closed-Won ARR:** Closed-won deal counts are too sparse and lagged (90–270 days) for weekly regression. Modeling `Declared Intent ICP Leads` (lag 0–4 weeks) or `SQO Count` (lag 2–8 weeks) increases signal density by 5x–10x.
2. **Minimum Data Threshold:** Require at least **52–104 weeks** of clean weekly spend data across 3–6 aggregated channel groups (do not model 25 micro-campaigns; aggregate into `Paid Search Non-Brand`, `Paid Social Cold`, `Paid Retargeting`, `Events/Field`, `Content/Podcast/Sponsor`).
3. **Include Non-Marketing Control Variables ($Z_t$):** B2B demand is heavily driven by non-ad factors. Always include: **Active AE/SDR Headcount**, **Outbound Touches/Emails Sent**, **Quarter-End Seasonality Dummies**, **Major Product Launches**, and **Pricing/Packaging Changes**.
4. **Anchor with Experimental Priors (Bayesian Calibration):** Feed your Geo-Holdout and Pause Test results directly as **Bayesian priors** on channel $\beta_c$ parameters so the MMM never hallucinates high ROI for Branded Search simply because Branded Search correlates with seasonal demand spikes.

### Exact Mathematical Specification

For week $t$, let $X_{c,t}$ be spend in channel $c$:

1. **Geometric Adstock Transformation (Carryover / Memory Effect):**
   $$A_{c,t} = X_{c,t} + \lambda_c \cdot A_{c, t-1}, \quad \lambda_c \in [0, 1)$$
   - *B2B Priors:* Paid Non-Brand Search $\lambda \approx 0.10\text{–}0.25$ (immediate decay); Cold LinkedIn / Podcasts / Brand Video $\lambda \approx 0.50\text{–}0.80$ (multi-week memory).

2. **Hill Saturation Function (Diminishing Returns Curve):**
   $$S_c(A_{c,t}) = \frac{A_{c,t}^{\alpha_c}}{A_{c,t}^{\alpha_c} + K_c^{\alpha_c}}$$
   - $\alpha_c > 0$ controls curve shape (S-curve vs. concave); $K_c > 0$ is the half-saturation point (spend level achieving 50% of maximum channel yield).

3. **Full Additive Model:**
   $$Y_t = \beta_0 + \sum_{c=1}^{C} \beta_c \cdot S_c(A_{c,t}) + \gamma^\top Z_t + f(\text{Trend}_t, \text{Seasonality}_t) + \epsilon_t$$

### Marginal CPA vs. Average CPA: The Capital Allocation Law

Most B2B teams misallocate budget because they compare **Average CPA** across channels instead of **Marginal CPA (mCPA)**.

$$\text{Average CPA}_c = \frac{X_c}{Y_c(X_c)} \qquad \text{vs.} \qquad \text{Marginal CPA}_c = \frac{1}{\frac{\partial Y_c}{\partial X_c}}$$

- **Why Average CPA Lies:** Paid Non-Brand Search might show an *Average CPA* of `$1,200` on `$50K/mo` spend—looking far cheaper than Cold LinkedIn at `$2,000` Average CPA. However, if Non-Brand Search already captures 90% of existing exact-match search demand, the *next* `$10K` spills into broad/irrelevant keywords where **Marginal CPA jumps to `$6,500`**. Meanwhile, Cold LinkedIn is far from saturation with a **Marginal CPA of `$2,200`**.
- **The Equilibrium Optimization Rule:** Reallocate marginal dollars from the highest-mCPA channel to the lowest-mCPA channel until marginal efficiency equalizes across all active channels:

$$\text{mCPA}_1 = \text{mCPA}_2 = \dots = \text{mCPA}_C \le \text{Target iCPA Ceiling}$$

---

## 7. Budget Reallocation Decision Framework

When experimental incrementality or MMM disagrees with platform-reported ROAS/CPA, follow this deterministic decision matrix instead of debating opinions:

| Scenario | Platform Dashboard Says | Incrementality / MMM Says | Root Cause | Mandatory Budget Action |
| :--- | :--- | :--- | :--- | :--- |
| **1. The Mirage** | High ROAS / Low CPA (`<$800`) | Low Incrementality (`IF < 0.30`, high `iCPA`) | Heavy selection bias / organic cannibalization (Branded Search, Retargeting) | **Cut spend 40%–75%** immediately. Cap frequency/exact-match defense. Reinvest freed capital into Scenario 2/3. |
| **2. The Hidden Engine** | Poor Click ROAS / High Platform CPA (`>$4,000`) | High Incrementality (`IF > 1.0`, `mCPA < Target`) | Zero-click dark funnel lift (LinkedIn Thought Leader Ads, Podcasts, YouTube) | **Increase spend 25%–50%** in staged increments. Shift creative KPIs to ICP reach, engagement rate, and SRA velocity. |
| **3. The Saturated Winner** | Good Average ROAS (`3x–5x`) | Low Average CPA, but **High Marginal CPA** (`mCPA > 1.5x Target`) | Channel has hit the flat top of its Hill saturation curve (e.g., maxing out niche search volume) | **Hold spend flat** (do NOT cut core spend, do NOT add incremental spend). Harvest efficiency; deploy new budget to unsaturated channels. |
| **4. The True Scaler** | Strong ROAS / Target CPA | High Incrementality (`IF >= 0.70`) & Low `mCPA` | Genuine under-penetrated in-market demand | **Scale aggressively (+20% every 2 weeks)** while monitoring marginal CPA slope and SQO quality weekly. |
| **5. The Money Pit** | Poor ROAS / High CPA | Zero or Negative Lift (`IF <= 0.20`) | Broken ICP targeting, weak offer/creative, or saturated audience | **Pause 100%**. Do not iterate creative without first validating ICP audience-message fit qualitatively. |
| **6. Inconclusive / Underpowered** | Moderate ROAS | Confidence Interval spans `0` (e.g., `-10% to +35%`) | Test sample too small or high seasonal noise | **Do NOT make permanent budget cuts.** Re-run with larger spend contrast, longer window, or validated upper-funnel ICP proxy. |

### Quarterly Calibration Loop (Operationalizing `IF` in Daily Dashboards)
Channel managers cannot wait 90 days between MMM runs to adjust bids. Bridge the gap by computing **Calibrated iCPA** in your weekly BI dashboard:

$$\text{Weekly Calibrated iCPA}_c = \frac{\text{Platform CPA}_c}{\text{Verified Incrementality Factor}_c}$$

Refresh `Verified Incrementality Factor_c` every 6 months (or whenever spend changes by >50%, creative strategy overhauls, or major competitive shifts occur).

---

## 8. Failure Modes & Anti-Patterns

1. **Running Incrementality Tests Without Power Calculations**
   - *Symptom:* Running a 2-week geo test on 40 monthly demos and declaring "LinkedIn doesn't work" because `p = 0.42`.
   - *Fix:* Run pre-test power analysis (`GeoLift` / MDE calc). If `n` is too low for SQOs, test against a validated upstream proxy (ICP High-Intent Sessions / Declared Intent) or use a bigger spend delta (100% holdout vs. +20% tweak).
2. **Omitting the B2B Cooldown Window**
   - *Symptom:* Pausing LinkedIn Ads for 2 weeks, seeing zero drop in demos, and concluding LinkedIn has zero lift.
   - *Fix:* B2B adstock ($\lambda = 0.5\text{–}0.8$) means buyers exposed in Weeks -4 to -1 continue converting during a 2-week pause. Cold channels require a **minimum 6–8 week test + 2–4 week cooldown**.
3. **Feeding Uncalibrated Data into Automated MMM**
   - *Symptom:* Off-the-shelf MMM tells you to put 80% of budget into Branded Search because Branded Search spend naturally rises during high-demand Q4 weeks.
   - *Fix:* Always constrain MMM channel coefficients with experimental incrementality priors and include seasonal/macro control variables.
4. **Testing Micro-Changes Instead of Material Budget Allocations**
   - *Symptom:* Testing a 10% spend reduction on a $5K/mo channel.
   - *Fix:* Only run formal incrementality tests on channels representing `>=15%` of paid budget (or >$15K/mo), and test meaningful contrasts (on/off or 2x scale-up).
5. **The "Shelfware Study" Anti-Pattern**
   - *Symptom:* RevOps proves Retargeting has `IF = 0.18`, presents a great deck, and Paid Media leaves budget unchanged because they're incentivized on platform CPA.
   - *Fix:* Align channel manager KPIs directly to **Calibrated iCPA** and pre-commit to the Budget Reallocation Decision Matrix *before* launching the test.

---

## Related Playbooks & Templates

- **Measurement & Analytics:** [Hybrid Attribution Framework](./01-hybrid-attribution-framework.md) | [Split-Funnel Pipeline Analytics & SLAs](./03-pipeline-analytics-and-slas.md) | [Growth Experimentation & Compounding Loops](./04-experimentation-and-growth-loops.md)
- **Foundations:** [Demand Creation vs. Demand Capture](../01-foundations/01-demand-creation-vs-capture.md) | [Unit Economics & Funnel Math](../01-foundations/04-unit-economics-funnel-math.md)
- **Core Methodologies:** [Paid Media Architecture](../03-core-methodologies/04-paid-media-architecture.md) | [Dark Social & Zero-Click Marketing](../03-core-methodologies/01-dark-social-and-zero-click.md)
- **SOPs & Templates:** [Quarterly Demand Gen Plan](../06-templates/02-quarterly-demand-gen-plan.md) | [Experiment Brief & Log](../06-templates/04-experiment-brief-and-log.md) | [Paid Creative Testing SOP](../05-sops/04-paid-creative-testing-sop.md)
