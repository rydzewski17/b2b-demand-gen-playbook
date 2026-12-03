# Growth Experimentation & Compounding Loops

> **Applies to:** B2B Demand Gen, Growth Marketing, Lifecycle/PLG & CRO Teams | **Primary Owner:** Head of Growth / VP of Demand Generation | **Review Cadence:** Weekly (Experiment Review) & Quarterly (Learning Repo Synthesis & Loop Health Audit)

---

## 1. The B2B Experimentation Paradox

Most growth experimentation playbooks were written at high-traffic consumer internet companies (Booking.com, Airbnb, Netflix, Uber) with millions of weekly active users and tens of thousands of daily transactions. When B2B demand gen teams blindly import consumer A/B testing doctrine ("test everything to `p < 0.05`"), experimentation grinds to a halt—or worse, teams run massively underpowered tests, peek early, and make decisions on random noise.

A mid-market B2B SaaS company generating **50–150 demo requests per month** cannot A/B test button colors, micro-copy tweaks, or 5% conversion lifts. To win in B2B, growth teams must master two complementary disciplines:
1. **Low-Sample-Size Experimentation Rigor:** Matching statistical methodology (Big Swings, Bayesian/Sequential Testing, Upstream Proxies, Qualitative-First Validation) to actual monthly conversion volume.
2. **Compounding Growth Loops:** Moving beyond linear, rented-attention paid funnels into self-reinforcing loops (Content, Community, Partner, Product) that permanently lower blended CAC over time.

---

## 2. B2B Low-Sample-Size Experimentation Realities

### The Mathematics of Why Consumer A/B Testing Breaks at 50 Demos/Month

For a standard two-tailed, two-proportion frequentist A/B test (Control vs. Variant), the required sample size **per variant** ($n$) is:

$$n = \frac{\left(Z_{1-\alpha/2} + Z_{1-\beta}\right)^2 \cdot \left[p_1(1 - p_1) + p_2(1 - p_2)\right]}{(p_2 - p_1)^2}$$

Using standard consumer thresholds ($\alpha = 0.05 \Rightarrow Z_{0.975} = 1.96$; Power $1 - \beta = 0.80 \Rightarrow Z_{0.80} = 0.84$), $(1.96 + 0.84)^2 \approx 7.84$, giving the practitioner rule of thumb per variant:

$$n_{\text{per variant}} \approx \frac{16 \cdot \bar{p}(1 - \bar{p})}{\Delta_{\text{abs}}^2} \qquad \text{(Total Traffic} = 2n\text{)}$$

Where $p_1$ is baseline conversion rate, $p_2 = p_1(1 + \text{MDE}_{\text{rel}})$, and $\Delta_{\text{abs}} = p_2 - p_1$.

### The B2B Sample Size & Duration Reality Table

Assume a B2B demo landing page with a **`2.0%` baseline conversion rate** (`p_1 = 0.02`):

| Relative MDE ($\text{MDE}_{\text{rel}}$) | New CVR ($p_2$) | Total Visitors Needed ($2n$, 95% Conf / 80% Power) | Duration at **50 Demos/Mo** (2,500 visits/mo) | Duration at **200 Demos/Mo** (10,000 visits/mo) | Duration at **1,000 Demos/Mo** (50,000 visits/mo) |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **+5% lift** | `2.10%` | `~640,000` | **21.3 years** (Impossible) | **5.3 years** (Impossible) | **12.8 months** (Unviable) |
| **+10% lift** | `2.20%` | `~164,000` | **5.5 years** (Impossible) | **16.4 months** (Unviable) | **3.3 months** (Slow) |
| **+20% lift** | `2.40%` | `~42,700` | **17.1 months** (Unviable) | **4.3 months** (Borderline) | **26 days** (Viable) |
| **+35% lift** | `2.70%` | `~14,600` | **5.8 months** (Unviable) | **44 days** (Viable) | **9 days** (Fast) |
| **+50% lift (Big Swing)** | `3.00%` | `~7,500` | **3.0 months** (Borderline) | **22 days** (Fast) | **5 days** (Fast) |

**The Non-Negotiable Takeaway:** At 50–150 demos/month, testing small incremental changes (`<25%` MDE) is mathematically futile. Either **redesign radically** (testing completely different value propositions, interactive product tours vs. static forms, pricing transparency vs. gated quotes) or **switch testing methodology**.

---

## 3. Prioritization Scoring Frameworks (ICE, PIE & Expected Pipeline Value)

Low testing velocity means every test slot is precious—you only get 6–12 true funnel experiments per year per surface. Never let the HiPPO (Highest Paid Person's Opinion) pick experiments.

### Comparing Prioritization Models

| Framework | Formula | Best Use Case | Primary Weakness |
| :--- | :--- | :--- | :--- |
| **ICE** | $\text{Impact} \times \text{Confidence} \times \text{Ease}$ (each 1–10) | Early-stage brainstorming & fast backlog triage | Subjective scoring; teams inflate Impact/Confidence on pet ideas |
| **PIE** | $\frac{\text{Potential} + \text{Importance} + \text{Ease}}{3}$ | CRO page selection (deciding *which* URL to optimize) | Additive scale under-penalizes low-confidence guesses |
| **B2B Expected Pipeline Value (EPV)** | $\frac{(\text{Vol}_{\text{mo}} \times \Delta_{\text{expected}} \times \text{SQO Rate} \times \text{ACV}) \times \text{Conf}}{\text{Effort (Person-Days)}}$ | **Recommended B2B Operating Standard** for final sprint selection | Requires clean split-funnel baseline metrics (`./03-pipeline-analytics-and-slas.md`) |

### Anchored Evidence Ladder (Preventing Confidence Score Inflation)

To eliminate opinion-based scoring, anchor every `Confidence` score strictly to empirical evidence:

| Confidence Score | Required Evidence Tier | Example |
| :---: | :--- | :--- |
| **1 – 2** | **Intuition / Competitor Copy** | *"Competitor X put a dark-mode hero on their homepage."* |
| **3 – 4** | **General Best Practice / Industry Benchmark** | *"Removing 3 form fields usually improves conversion."* |
| **5 – 6** | **Qualitative ICP Evidence** | *"6 of 8 ICP buyers in Gong/Wynter tests said they didn't understand our pricing model."* |
| **7 – 8** | **Quantitative Behavioral Data** | *"Heatmap + funnel analytics show 68% drop-off at Step 2 (phone number field)."* |
| **9 – 10** | **Prior Internal Experiment / Holdout** | *"Same interactive product tour lifted conversion +34% on our Enterprise landing page."* |

---

## 4. Hypothesis Rigor, MDE & Statistical Power Tradeoffs

Every experiment requires a written pre-registration brief (`../06-templates/04-experiment-brief-and-log.md`) *before* a single line of code or ad spend ships.

### Standard Hypothesis Specification
> **If we** `[specific, bold intervention]` **for** `[exact ICP segment / traffic source]`, **then** `[primary metric]` **will increase by at least** `[MDE %]` **within** `[fixed duration / sample size]` **because** `[evidence-backed behavioral mechanism]`, **without degrading** `[hard downstream guardrail metric]`.

**Strong B2B Example:**
> *"If we replace our 9-field gated 'Request Pricing' form with a transparent 3-tier pricing matrix + embedded interactive ROI calculator + 4-field instant demo scheduler for Paid Non-Brand Search traffic, then Declared Intent Demo Rate will increase by >=35% within 6 weeks because 7/10 lost discovery prospects cited pricing opacity as their #1 hesitation, without degrading Declared-Intent-to-SQO rate below 30%."*

### Managing Statistical Tradeoffs in Low-Volume B2B

In medicine or high-stakes billing code, a **Type I Error ($\alpha$, false positive)** is catastrophic. In reversible B2B marketing (e.g., landing page messaging, ad creative, email copy), the cost of a Type I error (shipping a neutral variant that performs identically to control) is near zero—whereas a **Type II Error ($\beta$, false negative: killing a genuine +25% winner because `p = 0.09`)** is enormously expensive.

Adjust statistical rigor explicitly by **Reversibility & Downside Risk**:

| Test Risk Profile | Statistical Framework | Thresholds | Required Sample Reduction |
| :--- | :--- | :--- | :--- |
| **High Risk / Hard to Reverse** (Pricing change, core PLG paywall, brand overhaul) | Frequentist Two-Tailed | $\alpha = 0.05$, Power = `80%`, Guardrail SQO check mandatory | Baseline (`1.0x`) |
| **Medium Risk / Reversible** (Landing page redesign, lead routing UX, major offer test) | **Bayesian Posterior + Expected Loss** OR One-Tailed Frequentist ($\alpha = 0.10$) | `P(Variant > Control) >= 85%` AND `Expected Loss < 1%` | `~35% – 45%` less sample needed |
| **Low Risk / High Velocity** (Paid creative angle, outbound email sequence, webinar hook) | Directional / Sequential Bandits ($\alpha = 0.15\text{–}0.20$) | `P(Variant > Control) >= 80%` + qualitative sales feedback | `~55% – 65%` less sample needed |

### Method Selection Decision Table by Monthly Conversion Volume

| Monthly Conversions on Target Surface | Primary Methodology | What to Test | What NOT to Do |
| :--- | :--- | :--- | :--- |
| **< 50 / month** | **Qualitative-First + Pre/Post Cohort Tracking** | Bold positioning overhauls, ICP message tests (Wynter), interactive demos, offer architecture | Never run 50/50 Frequentist A/B splits—you will wait years or chase noise |
| **50 – 300 / month** | **Big-Swing Bayesian A/B (MDE >= 35%) + Upstream Proxies** | Radical page redesigns, pricing transparency, gated vs. ungated flows, form-to-calendar instant routing | Never test micro-copy, button colors, or multi-variant (A/B/C/D) splits |
| **300 – 1,000 / month** | **Frequentist / Sequential A/B (MDE >= 20%)** | Multi-step onboarding flows, segment-specific landing pages, PLG activation triggers | Never peek daily without sequential alpha-spending boundaries (e.g., O'Brien-Fleming / mSPRT) |
| **> 1,000 / month** | **Classical Frequentist A/B + Holdout Guardrails** | Granular CRO, checkout/self-serve billing optimization, automated lifecycle triggers | Never optimize conversion rate without checking downstream SQO / Retention guardrails |

### BI / SQL Spec: Experiment Integrity, SRM & Downstream SQO Guardrail

Never trust an A/B testing tool's built-in dashboard alone—client-side tools cannot see **downstream CRM SQO quality** and often miss **Sample Ratio Mismatch (SRM)**. Evaluate every experiment in your warehouse:

```sql
-- Conceptual Warehouse Spec: exp_evaluation_with_srm_and_guardrail
WITH exposure AS (
    SELECT
        e.experiment_id,
        e.variant_name, -- 'control' or 'treatment'
        e.anonymous_or_user_id,
        MIN(e.exposed_at) AS first_exposed_at
    FROM fact_experiment_exposures e
    WHERE e.experiment_id = 'EXP-2026-Q2-04'
      AND e.is_bot = FALSE
    GROUP BY 1, 2, 3
),
outcomes AS (
    SELECT
        ex.variant_name,
        COUNT(DISTINCT ex.anonymous_or_user_id) AS n_exposed,
        -- Primary Metric: Declared Intent ICP Form Submit within 14d
        COUNT(DISTINCT CASE
            WHEN l.di_timestamp BETWEEN ex.first_exposed_at AND DATEADD(day, 14, ex.first_exposed_at)
             AND l.icp_tier IN ('Tier 1', 'Tier 2', 'Tier 3')
            THEN ex.anonymous_or_user_id
        END) AS icp_di_conversions,
        -- Hard Downstream Guardrail: Verified SQO Created within 45d
        COUNT(DISTINCT CASE
            WHEN l.sqo_timestamp BETWEEN ex.first_exposed_at AND DATEADD(day, 45, ex.first_exposed_at)
            THEN l.opportunity_id
        END) AS sqo_conversions,
        SUM(COALESCE(l.sqo_arr_usd, 0)) AS sqo_pipeline_usd
    FROM exposure ex
    LEFT JOIN fact_funnel_lifecycle l
      ON ex.anonymous_or_user_id = l.anonymous_id
    GROUP BY 1
),
srm_check AS (
    -- Chi-Square Goodness-of-Fit for 50/50 split: Chi2 > 6.635 (p < 0.01) indicates BROKEN randomization (SRM!)
    SELECT
        SUM(n_exposed) AS total_n,
        SUM(POWER(n_exposed - (SUM(n_exposed) OVER () * 0.5), 2) / (SUM(n_exposed) OVER () * 0.5)) AS srm_chi_square
    FROM outcomes
)
SELECT
    o.variant_name,
    o.n_exposed,
    o.icp_di_conversions,
    ROUND(100.0 * o.icp_di_conversions / NULLIF(o.n_exposed, 0), 2) AS di_cvr_pct,
    o.sqo_conversions,
    -- Guardrail: Ensure higher CVR didn't tank downstream qualification quality!
    ROUND(100.0 * o.sqo_conversions / NULLIF(o.icp_di_conversions, 0), 1) AS guardrail_di_to_sqo_pct,
    ROUND(o.sqo_pipeline_usd / NULLIF(o.n_exposed, 0), 2) AS pipeline_per_visitor_usd,
    CASE WHEN s.srm_chi_square > 6.635 THEN 'FAIL: SRM DETECTED (INVALID TEST)' ELSE 'PASS' END AS srm_status
FROM outcomes o
CROSS JOIN srm_check s;
```

---

## 5. Sequential & Qualitative-First Testing for Low-Volume Funnels

When conversion volume is `<150/month`, invert the standard workflow: **de-risk qualitatively first, ship boldly, then verify via sequential cohort monitoring.**

### The 4-Step Qualitative-First Validation Protocol
1. **Message & Clarity Testing (Days 1–5, Cost: $1K–$3K):** Recruit 10–15 verified ICP buyers (via Wynter, UserInterviews, or target-account customer advisory panels) to review your challenger landing page or messaging deck. Measure comprehension, differentiation, perceived value, and top friction points *before* writing code.
2. **Behavioral & Friction Forensics (Days 5–7):** Watch 25 session recordings (FullStory / PostHog / Hotjar) of ICP visitors dropping off on your pricing/demo pages + audit 10 recent Gong discovery calls to harvest exact buyer objections.
3. **Validated Upstream Proxy Test (Weeks 2–4, Optional):** If testing top-of-page engagement (e.g., Hero positioning or interactive demo click-through), test against a **higher-volume upstream proxy** (`Pricing Page Click Rate` or `Form Start Rate`, which often has 5x–10x the volume of completed demos). *Strict Rule:* Only trust a proxy metric if historical data confirms `Form Start -> SQO` conversion stays stable—never optimize clickbait that degrades downstream SQO quality.
4. **Ship & Monitor Cohort Control (Weeks 4–10):** Ship the qualitatively validated winner to 100% of traffic, while tracking cohort `DI -> SQO` rate and `Pipeline per ICP Visitor` against a synthetic pre-period baseline (adjusted for paid media mix changes and seasonality).

---

## 6. Designing Compounding B2B Growth Loops

Linear acquisition funnels (e.g., Paid Search, Cold Outbound, Event Sponsorships) follow a treadmill physics: **the moment you stop spending incremental cash or headcount, output drops to zero.** Furthermore, auction inflation causes linear channel CAC to rise 15%–30% every year.

**Compounding Growth Loops** are closed systems where the **output of one cycle is systematically reinvested into the input of the next cycle**, driving down blended CAC over time and creating durable competitive moats.

```mermaid
flowchart LR
    subgraph L1["1. Content & Proprietary Data Loop"]
        C1["Original Benchmark Data / Customer Insights"] --> C2["Zero-Click Distribution & SEO Pillars"]
        C2 --> C3["Inbound ICP Traffic, Backlinks & Survey Participation"]
        C3 -->|"Richer Dataset & Authority"| C1
    end

    subgraph L2["2. Community & Dark Social Loop"]
        M1["ICP Practitioners Join Community / Live Teardowns"] --> M2["Peer Templates & Playbooks Shared"]
        M2 --> M3["Word-of-Mouth Invites & Organic Brand Mentions"]
        M3 -->|"Higher Density & Talent"| M1
    end

    subgraph L3["3. Partner & Ecosystem Loop"]
        P1["Tech / Agency Partner Co-Delivery"] --> P2["Joint Customer Wins & Public Case Studies"]
        P2 --> P3["Marketplace Ranking & Co-Marketing Distribution"]
        P3 -->|"More Partners Apply"| P1
    end

    subgraph L4["4. Product / Shareable Artifact Loop"]
        U1["User Creates Report / Workspace / External Link"] --> U2["External Stakeholder Views Branded Output"]
        U2 --> U3["Stakeholder Signs Up or Requests Demo"]
        U3 -->|"New Active Users"| U1
    end
```

### B2B Growth Loop Architecture & Diagnostics Matrix

| Loop Type | Core Input -> Action -> Output -> Reinvestment | Primary Loop Friction (Bottleneck to Optimize) | Typical Cycle Time | Core Quantitative KPI |
| :--- | :--- | :--- | :---: | :--- |
| **Content & Proprietary Data Loop** | Anonymized platform/survey data -> Annual benchmark report & programmatic SEO pages -> Inbound ICP leads & links -> Larger dataset + higher domain authority | Low distribution velocity; publishing generic AI fluff that earns zero backlinks or citations | `3 – 6 months` | Organic Non-Brand SQO Growth QoQ; Referring Domains per Asset; AI Search Citation Share |
| **Community & Dark Social Loop** | Curated ICP members -> Peer problem-solving, exec AMAs, open-source templates -> Dark social mentions & peer invites -> Stronger community gravity | High signal-to-noise degradation (allowing sales pitches inside community kills trust instantly) | `1 – 3 months` | Weekly Active ICP Contributors; SRA Community/Peer Share of Pipeline (`%`) |
| **Partner & Ecosystem Loop** | Integration / SI agency partner -> Joint implementation & certified playbook -> Shared ROI case study -> Co-sell referrals & marketplace traffic | Unclear partner economics (lack of services margin or bilateral lead sharing) | `3 – 9 months` | Partner-Originated & Co-Sold SQO $; Active Revenue-Producing Partners (`%`) |
| **Product / Artifact Viral Loop** | Active user -> Exports/shares benchmark, status page, audit report, or guest workspace -> External exec/vendor views branded artifact -> Self-serve signup / demo | Stripping branding too early or requiring a forced login wall before delivering value to the viewer | `1 – 14 days` | Loop Coefficient $K = i \times c$ (invites/shares per user $\times$ viewer conversion rate); Viral-Assisted Signups `%` |

> **Operating Law of Loops:** Never try to build all four loops simultaneously. Pick **one primary loop** that natively fits your GTM motion (e.g., Product Loop for PLG; Partner + Proprietary Data Loop for Enterprise; Community + Exec Brand Loop for Category Creation), assign a single DRI (Directly Responsible Individual), and instrument its bottleneck metric weekly.

---

## 7. Quarterly Learning Repository & Experiment Governance

An organization that runs 40 experiments per year without a searchable Learning Repository has **zero institutional memory**: new hires re-run failed tests 9 months later, and winning insights never transfer across channels.

### Experiment Governance Lifecycle

```mermaid
flowchart TD
    B["Idea Backlog (Sales, CS, Marketing, Product)"] --> P["EPV Prioritization & Evidence Ladder Check"]
    P --> Q["Pre-Registration Brief (Hypothesis, MDE, Power, Guardrails)"]
    Q --> L["Live Experiment (No Peeking; Fixed Window)"]
    L --> A["Warehouse Audit (SRM Check + Primary + SQO Guardrail)"]
    A --> D{"Decision Gate"}
    D -->|"Win + Guardrail Pass"| S["Scale to 100% + Replicate Across Adjacent Channels"]
    D -->|"Inconclusive / Near Miss"| I["Iterate Hypothesis (Bigger Swing) OR Kill"]
    D -->|"Loss OR Guardrail Fail"| K["Kill Immediately & Document Mechanism"]
    S --> R["Index in Quarterly Learning Repository"]
    I --> R
    K --> R
```

### Mandatory Learning Repository Schema

Maintain a central, searchable index (Notion / Git / Confluence) synced to `../06-templates/04-experiment-brief-and-log.md` with these exact columns:

| Field | Format / Enum | Purpose |
| :--- | :--- | :--- |
| `experiment_id` | `EXP-YYYY-Q#-##` | Immutable link across CRM, BI warehouse, and ad platforms |
| `funnel_track_and_surface` | e.g., `Track 1 / Pricing Page` | Allows filtering historical lessons by exact funnel lever |
| `hypothesis_summary` | 1-sentence `If -> Then -> Because` | Preserves behavioral mechanism, not just UI change |
| `methodology` | `Frequentist` / `Bayesian` / `Geo-Holdout` / `Qual-First` | Prevents misinterpreting directional tests as p<0.05 proof |
| `primary_result_and_ci` | e.g., `+28% DI CVR (P(B>A)=92%)` | Records effect size AND uncertainty range |
| `guardrail_result` | e.g., `DI->SQO 34% vs. 33% (PASS)` | Verifies pipeline quality wasn't sacrificed |
| `verdict` | `Ship & Scale` / `Iterate` / `Kill` / `Invalid (SRM)` | Explicit binary outcome |
| `transferable_insight` | 2–3 bullet takeaway | **Most valuable field:** *"Enterprise buyers convert 2x higher when security/SOC2 proof sits above the demo form fold."* |

### Experimentation Program Health Benchmarks

| Program Metric | Healthy B2B Benchmark | Diagnostic Warning Sign |
| :--- | :---: | :--- |
| **Experiment Velocity** | `2 – 4` rigorous experiments / month (Mid-Market/Growth) | `< 1/month` (over-engineered approvals) or `> 15/month` on low traffic (unpowered theater) |
| **Experiment Win Rate** | `25% – 35%` | **`> 60%` Win Rate is a RED FLAG:** indicates p-hacking, peeking early, or only testing timid/obvious ideas instead of bold hypotheses |
| **SRM / Invalid Test Rate** | `< 5%` | `> 10%` indicates broken tracking, bot contamination, or caching bugs in split-testing setup |
| **Quarterly Transfer Rate** | `>= 3` winning insights applied to *another* channel/team | Learnings stay siloed inside Paid Media or CRO without informing Sales messaging or Content |

---

## 8. Failure Modes & Anti-Patterns

1. **The Peeking / Early-Stopping Fallacy**
   - *Symptom:* Checking the A/B tool daily and calling the test on Day 4 the moment `p = 0.04` flashes green.
   - *Root Cause:* Repeatedly peeking at a fixed-horizon frequentist test inflates the true false-positive rate from `5%` to **`30%–50%`**.
   - *Fix:* Lock sample size/duration upfront, or use a valid **Sequential Testing engine** (mSPRT / Always-Valid p-values) or **Bayesian Expected Loss** with a mandatory minimum 2-week business-cycle floor.
2. **Proxy Metric Drift (Winning Clicks, Losing Pipeline)**
   - *Symptom:* Paid social ad variant doubles CTR and cuts CPL in half, so team scales it—while SQOs drop 25% two months later.
   - *Root Cause:* Optimizing clickbait hooks that attract curious non-buyers rather than in-market ICP decision-makers.
   - *Fix:* Attach a mandatory **Downstream SQO Rate / ICP Fit Guardrail** to every top-of-funnel experiment.
3. **Button-Color & Local Maxima Theater**
   - *Symptom:* Team spends Q2 testing green vs. blue CTAs and "Get Started" vs. "Book Demo" while ignoring that their value proposition is indistinguishable from 5 competitors.
   - *Fix:* Enforce the EPV Prioritization Score and require `MDE >= 25%` on low-volume surfaces.
4. **Ignoring Sample Ratio Mismatch (SRM)**
   - *Symptom:* Variant B shows a `+40%` lift, but received 5,400 visitors while Control received 4,600 on a 50/50 split.
   - *Root Cause:* Variant B had a JavaScript flicker/redirect error that dropped impatient users before tracking fired, biasing the remaining cohort toward high-intent buyers.
   - *Fix:* Automate the Chi-Square SRM check (`chi2 > 6.635` = automatic invalidation) in your warehouse evaluation query.
5. **Treating Growth Loops Like One-Off Campaigns**
   - *Symptom:* Marketing publishes one "State of the Industry" report, promotes it for 2 weeks, gets a spike, and forgets about it.
   - *Fix:* Design the **reinvestment step** explicitly before launch (how does Reader 1's interaction automatically create distribution, data, or social proof for Reader 2?).
6. **Zero-Documentation "Tribal Knowledge" Testing**
   - *Symptom:* *"Didn't we test ungating pricing two years ago? I think it didn't work?"*
   - *Fix:* Make a completed Learning Repository entry a hard prerequisite to closing any experiment ticket during the Weekly Growth Review.

---

## Related Playbooks & Templates

- **Templates & SOPs:** [Experiment Brief & Log](../06-templates/04-experiment-brief-and-log.md) | [Paid Creative Testing SOP](../05-sops/04-paid-creative-testing-sop.md) | [Weekly Demand Operating Cadence](../05-sops/01-weekly-demand-operating-cadence.md) | [Campaign Launch & QA SOP](../05-sops/02-campaign-launch-and-qa-sop.md)
- **Measurement & Analytics:** [Hybrid Attribution Framework](./01-hybrid-attribution-framework.md) | [Incrementality Testing & MMM](./02-incrementality-and-mmm.md) | [Split-Funnel Pipeline Analytics & SLAs](./03-pipeline-analytics-and-slas.md)
- **Core Methodologies:** [CRO & Conversion Architecture](../03-core-methodologies/06-cro-and-conversion-architecture.md) | [Content Engines & Executive Brand](../03-core-methodologies/03-content-engines-and-exec-brand.md) | [Dark Social & Zero-Click Marketing](../03-core-methodologies/01-dark-social-and-zero-click.md)
- **GTM Motions:** [PLG & Product-Led Sales](../02-gtm-motions/02-plg-and-product-led-sales.md) | [High-Velocity SMB Inbound](../02-gtm-motions/03-high-velocity-smb-inbound.md)
