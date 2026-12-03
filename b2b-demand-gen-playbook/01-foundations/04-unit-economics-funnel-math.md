# Unit Economics & Reverse Funnel Math

> **Applies to:** All B2B GTM Motions | **Primary Owner:** VP Marketing, CFO/FP&A & Head of RevOps | **Review Cadence:** Quarterly (monthly actuals vs. model tracking)

---

## 1. Demand Generation as Capital Allocation

World-class demand generation leaders speak the language of the CFO, not vanity marketing metrics. Every channel, campaign, and headcount request must tie back to **unit economics, payback period, pipeline coverage, and sales velocity**.

If your funnel math doesn't work in a spreadsheet before you launch, better ad creative will not save it.

---

## 2. Core B2B Unit Economics Formulas

### 2.1 Blended vs. Paid CAC
$$\text{Fully Loaded Blended CAC} = \frac{\text{Total S\&M Spend (Media + Tech + Agencies + S\&M Salaries/Benefits)}}{\text{New Logos Acquired in Period}}$$

$$\text{Paid Media CAC} = \frac{\text{Direct Paid Media + Agency Spend}}{\text{New Logos Attributed to Paid Media}}$$

> **Crucial Accounting Rule:** Always match spend to the acquisition cohort using your **average sales cycle lag**. If your sales cycle is 90 days, Q1 spend produces Q2 closed-won logos—dividing Q2 spend by Q2 logos during rapid scaling distorts CAC artificially.

### 2.2 CAC Payback Period (Months)
$$\text{CAC Payback (Months)} = \frac{\text{Fully Loaded CAC}}{\left(\frac{\text{ACV}}{12}\right) \times \text{Gross Margin \%}}$$

| B2B Segment | Best-in-Class Payback | Healthy Benchmark | Danger Zone |
| :--- | :--- | :--- | :--- |
| **SMB / Self-Serve (< \$15k ACV)** | < 6 months | 6–12 months | > 14 months |
| **Mid-Market (\$15k–\$75k ACV)** | < 12 months | 12–18 months | > 20 months |
| **Enterprise (\$75k–\$500k+ ACV)** | < 18 months | 18–24 months | > 30 months |
| **B2B Services / Agency** | < 3 months (often Month 1) | 3–6 months | > 9 months |

### 2.3 LTV and LTV:CAC Ratio
$$\text{LTV} = \frac{\text{ARPA (Annual)} \times \text{Gross Margin \%}}{\text{Annual Gross Revenue Churn Rate}}$$

*(For high-expansion SaaS with Net Revenue Retention > 100%, cap implied lifetime at 5–7 years in board modeling rather than dividing by negative net churn.)*

- **Target LTV:CAC:** `>= 3:1` (healthy), `4:1–5:1` (efficient growth). If LTV:CAC is `> 7:1` with fast payback, you are likely **under-investing in demand creation** and ceding market share.

### 2.4 SaaS Magic Number & GTM Efficiency Ratio
$$\text{Magic Number} = \frac{(\text{Current Quarter Net New ARR}) \times 4}{\text{Prior Quarter Total S\&M Spend}}$$

- `< 0.5`: Stop scaling spend immediately; fix product-market fit, ICP, or conversion leaks.
- `0.5 – 0.75`: Optimize funnel efficiency before adding major budget.
- `0.75 – 1.0`: Healthy; invest steadily in scalable channels.
- `> 1.0`: Strong unit economics; accelerate Demand Creation and capture capacity.

---

## 3. Reverse Funnel Engineering (Quota -> Activity)

Build every annual and quarterly demand plan **backwards from New ARR targets**, segmented explicitly by **Lead Source / Motion** (never use blended conversion rates across Inbound Demo, Content Leads, PLG, and Outbound—their conversion rates differ by 5–20×).

### Step-by-Step Reverse Funnel Formula

```mermaid
flowchart RL
    ARR["1. Net New ARR Target\n(e.g., $2,000,000 / Qtr)"] -->|"÷ Avg ACV ($50,000)"| CW["2. Closed-Won Deals\n(40 Deals)"]
    CW -->|"÷ Win Rate (25%)"| SQO["3. SQOs / Pipeline Needed\n(160 SQOs / $8.0M Pipe)"]
    SQO -->|"÷ SAL-to-SQO (55%)"| SAL["4. Qualified Meetings / SALs\n(291 SALs)"]
    SAL -->|"÷ Intent-to-SAL (75%)"| DI["5. Declared Intent Leads\n(388 Hand-Raisers)"]
```

### Segmented Channel Math Example (Quarterly Target: \$2.0M New ARR @ \$50k ACV)

| Acquisition Motion | Target New ARR | Win Rate | Required Pipeline | Pipeline Coverage | Avg ACV | SQOs Needed | Conversion to SQO | Top-of-Track Volume Needed | Max Allowable Cost / SQO (at 15-mo Payback) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Inbound Declared Intent** | \$900k | 28% | \$3.21M | 3.6× | \$45k | 71 | 45% (from Demo Req) | 158 Demo Requests | \$5,500 |
| **Signal-Based Outbound / ABX** | \$700k | 20% | \$3.50M | 5.0× | \$65k | 54 | 50% (from SAL) | 108 Qualified Meetings | \$6,200 |
| **PLG -> PLS Expansion** | \$250k | 32% | \$0.78M | 3.1× | \$35k | 22 | 30% (from PQA) | 74 Sales-Ready PQAs | \$3,800 |
| **Partner / Referral** | \$150k | 35% | \$0.43M | 2.9× | \$50k | 9 | 60% (from Intro) | 15 Partner Intros | \$2,500 |
| **Total Blended** | **\$2.00M** | **25.6%** | **\$7.92M** | **4.0×** | **\$51k** | **156** | — | — | — |

### Maximum Allowable Cost per SQO Formula
To set hard guardrails on paid acquisition and outbound budgets, compute your ceiling **Cost per SQO** directly from your target CAC Payback:

$$\text{Max Allowable CAC} = \left(\frac{\text{ACV}}{12}\right) \times \text{Gross Margin \%} \times \text{Target Payback Months}$$

$$\text{Max Marketing CAC} = \text{Max Allowable CAC} \times \text{Marketing Share of S\&M (typically 35–50\%)}$$

$$\text{Max Allowable Cost per SQO} = \text{Max Marketing CAC} \times \text{SQO-to-Closed-Won Win Rate}$$

**Example:** ACV = \$50,000, Gross Margin = 80%, Target Payback = 15 months, Marketing Share = 40%, Win Rate = 25%:
- `Max Allowable CAC` = `($50,000 / 12) × 0.80 × 15` = **\$50,000**
- `Max Marketing CAC` = `\$50,000 × 0.40` = **\$20,000**
- `Max Allowable Cost per SQO` = `\$20,000 × 0.25` = **\$5,000 per SQO**

Any capture campaign consistently producing SQOs above \$5,000 (after accounting for Creation halo lift and sales cycle lag) is eroding unit economics and must be optimized or cut.

---

## 4. The Pipeline Velocity Equation

Pipeline volume alone is an incomplete metric. Diagnose revenue growth levers using the **Pipeline Velocity Equation**:

$$\text{Pipeline Velocity (\$/day)} = \frac{\text{Qualified Opportunities (N)} \times \text{Average Deal Size (ACV)} \times \text{Win Rate (\%)}}{\text{Average Sales Cycle Length (Days)}}$$

### Why Velocity Changes Demand Strategy
Notice that demand generation influences **all four variables**, not just `N`:
1. **Increase `N` (Qualified Opps):** Demand capture, paid search, signal outbound, conversion rate optimization.
2. **Increase `ACV` (Deal Size):** Shifting ICP targeting up-market, multithreading buying committees, strategic narrative elevation.
3. **Increase `Win Rate`:** Demand creation (buyers arriving pre-educated via dark social/podcasts close at 1.5–2× higher win rates), competitive battlecards, social proof.
4. **Decrease `Sales Cycle Length`:** Transparent pricing, interactive product tours, champion enablement kits, proactive security/ROI proof before procurement.

> **Compounding Insight:** Improving each of the 4 levers by just **+10%** does not yield +10% or +40% velocity—it yields:
> `(1.10 × 1.10 × 1.10) / 0.90 = 1.48×` (**+48% Pipeline Velocity**).

---

## 5. Pipeline Coverage & Cohort Timing Math

A common boardroom mistake is demanding "3× pipeline coverage" on Day 1 of a quarter without checking **sales cycle alignment**:

- **Required Coverage Formula:** `1 / Win Rate` (plus a 15–25% slippage buffer). If your win rate is 20%, you need **5×–6×** coverage, not 3×.
- **Open-Pipe vs. In-Quarter Create-and-Close:**
  - If your median sales cycle is **120 days**, almost **0%** of pipeline created in Q2 will close in Q2. Q2 Demand Gen creates **Q3 and Q4 revenue**.
  - Track **Pipeline Coverage Entering Quarter** (`Open Pipe Closing This Quarter / Remaining Quota`) separately from **Pipeline Generation Attainment** (`New Qualified Pipe Created This Quarter / Pipe Gen Target`).

---

## 6. Marginal Economics & Diminishing Returns

Average CPA hides waste. Every paid channel exhibits a concave **diminishing returns curve**:
- The first \$10k/month on exact-match Google Search might yield \$1,500/SQO.
- Scaling from \$40k to \$50k/month might yield **\$11,000 marginal Cost/SQO**, even though the *blended average* still looks okay at \$4,200/SQO.

**Operating Rule:** Always evaluate incremental budget decisions on **Marginal Cost per SQO**, not Blended Average Cost per SQO. When a capture channel's marginal cost crosses your ceiling, reallocate the next dollar into Demand Creation, new creative formats, or a new channel.

---

## 7. Common Failure Modes & Anti-Patterns

- **Blended Funnel Averaging:** Modeling 1,000 webinar leads and 100 demo requests together at a blended 5% conversion rate hides the fact that demo requests convert at 45% and webinar leads convert at 0.5%.
- **Ignoring Sales Cycle Lag in Spend Models:** Cutting Q2 marketing spend because Q2 closed-won dipped, when Q2 spend was actually feeding Q3/Q4 pipeline—creating a self-inflicted revenue trough two quarters later.
- **Optimizing for CPL Instead of Cost per Pipeline Dollar:** Celebrating a \$40 CPL on LinkedIn lead-gen forms when 0% become pipeline, while starving a \$600 cost-per-demo channel that generates \$80k ACV deals at 30% win rate.

---

## Related Playbooks & Templates

- [Demand Creation vs. Demand Capture](01-demand-creation-vs-capture.md)
- [Motion Selection Matrix](../02-gtm-motions/05-motion-selection-matrix.md)
- [Incrementality Testing & MMM](../04-measurement-and-analytics/02-incrementality-and-mmm.md)
- [Split-Funnel Pipeline Analytics & SLAs](../04-measurement-and-analytics/03-pipeline-analytics-and-slas.md)
- [Quarterly Demand Generation Plan Template](../06-templates/02-quarterly-demand-gen-plan.md)
