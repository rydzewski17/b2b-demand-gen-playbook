# Split-Funnel Pipeline Analytics & RevOps SLAs

> **Applies to:** All Sales-Led, Hybrid PLG, and ABM B2B Revenue Organizations | **Primary Owner:** Head of Revenue Operations, VP of Demand Generation & VP of Sales | **Review Cadence:** Weekly (Pipeline & SLA Hygiene) & Monthly (Cohort Conversion Audit)

---

## 1. Why the Legacy Single-Funnel MQL Model Destroys GTM Efficiency

The traditional B2B SiriusDecisions-era single-funnel waterfall lumps every marketing interaction—a VP of Engineering clicking **"Book a Live Demo"** and an intern downloading a gated **"2026 Industry Trends PDF"**—into a single aggregated bucket called **MQL (Marketing Qualified Lead)**.

Averaging radically different buyer intent cohorts into one funnel causes three catastrophic distortions:
1. **Signal Dilution:** Mixing 100 high-intent demo requests (`35%` MQL-to-SQO rate = 35 SQOs) with 1,900 gated content downloads (`0.5%` MQL-to-SQO rate = 9 SQOs) produces a blended `2.2%` MQL-to-SQO rate. Sales concludes "Marketing leads are garbage" and stops following up promptly—**which then tanks the conversion rate of the 100 high-intent demo requests.**
2. **Misallocated SDR Capacity:** SDRs spend 80% of their day chasing non-buying ebook downloaders instead of responding in `<5 minutes` to Declared Intent hand-raisers or working high-fit outbound accounts.
3. **Vanity Quota Gaming:** When Marketing is compensated on blended MQL count, teams inevitably buy cheap content syndication or lower lead-scoring thresholds at quarter-end to "hit the number" while qualified pipeline stagnates.

**The Solution:** Replace the blended MQL waterfall with **Split-Funnel Architecture**, where every demand motion flows through its own dedicated track with distinct conversion benchmarks, routing rules, and SLAs—converging only at **Sales Qualified Opportunity (SQO / Stage 1 Pipeline)**.

---

## 2. Split-Funnel Architecture

Segment all pipeline origination into **four mutually exclusive funnel tracks** from initial capture through Closed-Won:

```mermaid
flowchart TD
    subgraph T1["Track 1: Declared Intent (Hand-Raisers)"]
        A1["Demo / Pricing / Contact Sales Form"] -->|"Instant Enrichment + <5 min SLA"| S1["Direct to AE Calendar (or Instant SDR Router)"]
    end

    subgraph T2["Track 2: Product-Qualified (PQL / PQA)"]
        A2["Usage Threshold / Enterprise Feature / Team Expansion"] -->|"Automated Product Signal (<2 hr SLA)"| S2["PLG AE / Assist Desk"]
    end

    subgraph T3["Track 3: Marketing Engaged (MQA / Signals)"]
        A3["Webinar / Content / Intent Surge / Site De-Anon"] -->|"NEVER Force to AE Calendar"| N3["Automated Nurture OR Signal-Triggered Outbound Play"]
    end

    subgraph T4["Track 4: Outbound Sourced (Cold / Account-First)"]
        A4["ICP Target List + Buying Triggers"] -->|"Multi-Channel Sequence"| S4["SDR / Full-Cycle AE"]
    end

    S1 --> SAL["SAL (Stage 0: Qualified Discovery Meeting Held)"]
    S2 --> SAL
    N3 -->|"Buyer Converts to Hand-Raiser or Replies to Signal Play"| SAL
    S4 --> SAL

    SAL -->|"Passes BANT / MEDDPICC / SPICED Criteria"| SQO["SQO (Stage 1: Verified Qualified Pipeline $)"]
    SQO --> CW["Closed-Won Net-New ARR"]
```

### Split-Funnel Operating Matrix & Directional Benchmarks

| Funnel Track | Entry Trigger | Target Routing Path | Speed-to-Lead SLA | Directional Lead/Signal -> SQO Rate | Primary Owner |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Track 1: Declared Intent (DI)** | Explicit sales hand-raise (Demo, Pricing, Custom Quote, Interactive Trial Request) from ICP account | Instant scheduler (Chili Piper / Default / Calendly Routing) direct to AE; fallback to BDR alert | **< 5 minutes** (business hours) | `25% – 45%` (Mid-Market/Ent)<br/>`15% – 30%` (SMB) | Demand Gen (Volume & Fit) + Sales (Conversion) |
| **Track 2: PQL / PQA** | Self-serve workspace hits activation + expansion/security trigger (e.g., SSO click, >5 active users, billing page) | PQA alert to PLG AE with live product usage telemetry | **< 2 hours** (business hours) | `15% – 30%` | Product Growth + PLG Sales |
| **Track 3: Marketing Engaged (MQA)** | Content engagement, webinar, event booth scan, G2/intent surge (NO sales request) | Stay in Marketing nurture *unless* account hits multi-signal MQA threshold -> trigger Signal-Based Outbound Play | **24–48 hours** (Signal Play only; 0 SLA for single downloads) | `1% – 4%` (Account-level MQA -> SQO) | Demand Gen + Signal-Based SDRs |
| **Track 4: Outbound Sourced** | Cold or trigger-based outreach to unengaged Tier 1/2 ICP accounts | SDR / Full-Cycle AE multi-channel sequence | N/A (Proactive cadence) | `1.5% – 4%` (Account Worked -> SQO) | Outbound Sales / BDR Org |

---

## 3. Canonical Funnel Stage Definitions & Exit Criteria

Ambiguous stage definitions corrupt every conversion rate and velocity metric in the business. Enforce strict, timestamped exit criteria inside the CRM (Salesforce / HubSpot):

| Stage | Canonical Name | Strict Entry Criteria (Must Be True) | Required CRM Fields / Timestamps | Who Can Advance |
| :--- | :--- | :--- | :--- | :--- |
| **Stage -1** | **Lead / Engaged Contact** | Known contact record exists in CRM; enriched with firmographics (`employee_count`, `industry`, `icp_tier`). | `created_at`, `icp_tier`, `funnel_track` | Marketing Ops / Automated |
| **Stage 0a** | **Declared Intent (DI) / PQL** | Contact explicitly requested sales conversation (Track 1) OR triggered validated product-qualified event (Track 2) AND passes ICP Tier 1–3 filter (excludes students, competitors, existing customers, spam). | `di_timestamp` (immutable), `sra_raw_text`, `utm_source/medium/campaign` | Automated Form / Product Routing |
| **Stage 0b** | **Sales Accepted Lead (SAL)** | **Discovery meeting is HELD** (not just booked!) with a qualified stakeholder from an ICP account; AE/SDR verifies account fit and legitimate business problem within 5 business days of assignment. | `sal_timestamp`, `discovery_held_date`, `sal_status` (`Accepted` / `Rejected` + `rejection_reason`) | AE / SDR (Audited by RevOps) |
| **Stage 1** | **Sales Qualified Opportunity (SQO)** | **Verified Pipeline Creation:** AE & Sales Manager confirm standardized qualification framework (e.g., **SPICED** or **MEDDPICC-Lite**: Verified Pain, ICP Champion/Authority engaged, Active Initiative/Timeline within 12 months, realistic ACV estimate, Mutually Agreed Next Step on calendar). | `sqo_timestamp`, `sqo_arr_amount`, `funnel_track_locked`, `champion_contact_id`, `expected_close_date` | AE + **Manager / RevOps Gate** |
| **Stage 2–4** | **Active Deal Progression** | Technical Validation / Proof of Value (Stage 2) -> Proposal & Commercial Negotiation (Stage 3) -> Legal/Security/Procurement (Stage 4). | Stage-specific entry timestamps (`stage_2_at`, `stage_3_at`, `stage_4_at`) | AE |
| **Stage 5** | **Closed-Won / Closed-Lost** | Countersigned order form / active billing subscription (Won) OR explicit loss / 60+ days stalled post-close-date (Lost). | `close_date`, `closed_arr`, `loss_reason_primary`, `competitor_won` | Finance / Deal Desk (Won) |

> **Governance Rule:** **Never pay Marketing or SDRs on "Meetings Booked" or "Stage 0 SAL" alone** without an SQO conversion floor. Paying solely on meetings booked incentivizes SDRs to drag unqualified prospects onto AE calendars, driving SAL-to-SQO rates below 30% and burning AE selling hours.

### Mandatory Cohort Conversion Math (Why In-Period Ratios Lie)

Most CRM dashboards calculate monthly conversion rate using **In-Period Ratios**:
$$\text{In-Period Ratio (BROKEN)} = \frac{\text{SQOs Created in May}}{\text{Declared Intent Leads Created in May}}$$

**Why this breaks:** If your average DI-to-SQO lag is 21 days and you launch a major campaign on May 20 that doubles lead volume, May's In-Period conversion rate collapses artificially because those new leads won't convert to SQO until June!

**Always compute True Cohort Conversion Rates** anchored to the **Entry Cohort Month** with a **Maturity Window** (e.g., 30-day or 60-day conversion maturity):

```sql
-- Conceptual Warehouse Spec: mart_split_funnel_cohorts (True Cohort Waterfall)
WITH lead_cohorts AS (
    SELECT
        l.lead_or_account_id,
        l.funnel_track, -- 'declared_intent', 'pql', 'mqa_signal', 'outbound'
        l.icp_tier,     -- 'Tier 1', 'Tier 2', 'Tier 3', 'Non-ICP'
        DATE_TRUNC('month', l.track_entry_timestamp) AS cohort_month,
        l.track_entry_timestamp,
        l.sal_timestamp,
        l.sqo_timestamp,
        l.closed_won_timestamp,
        l.sqo_arr_usd,
        l.closed_won_arr_usd,
        -- Stage lag calculations (in days)
        DATEDIFF(day, l.track_entry_timestamp, l.sal_timestamp) AS days_entry_to_sal,
        DATEDIFF(day, l.sal_timestamp, l.sqo_timestamp) AS days_sal_to_sqo,
        DATEDIFF(day, l.sqo_timestamp, l.closed_won_timestamp) AS days_sqo_to_won
    FROM fact_funnel_lifecycle l
    WHERE l.icp_tier IN ('Tier 1', 'Tier 2', 'Tier 3')
)
SELECT
    cohort_month,
    funnel_track,
    COUNT(*) AS cohort_entries,
    -- Maturity-Bounded 30d Conversion (safe for recent cohorts >= 30 days old)
    COUNT(CASE WHEN days_entry_to_sal <= 30 THEN 1 END) AS sal_within_30d,
    COUNT(CASE WHEN DATEDIFF(day, track_entry_timestamp, sqo_timestamp) <= 45 THEN 1 END) AS sqo_within_45d,
    -- Full Eventual Conversion (for mature cohorts)
    COUNT(sal_timestamp) AS sal_total,
    COUNT(sqo_timestamp) AS sqo_total,
    COUNT(closed_won_timestamp) AS won_total,
    ROUND(100.0 * COUNT(sal_timestamp) / NULLIF(COUNT(*), 0), 1) AS entry_to_sal_pct,
    ROUND(100.0 * COUNT(sqo_timestamp) / NULLIF(COUNT(sal_timestamp), 0), 1) AS sal_to_sqo_pct,
    ROUND(100.0 * COUNT(sqo_timestamp) / NULLIF(COUNT(*), 0), 1) AS entry_to_sqo_pct,
    ROUND(100.0 * COUNT(closed_won_timestamp) / NULLIF(COUNT(sqo_timestamp), 0), 1) AS sqo_to_win_pct,
    SUM(COALESCE(sqo_arr_usd, 0)) AS cohort_sqo_pipeline_usd,
    SUM(COALESCE(closed_won_arr_usd, 0)) AS cohort_won_arr_usd,
    PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY days_sqo_to_won) AS median_sales_cycle_days
FROM lead_cohorts
GROUP BY 1, 2
ORDER BY 1 DESC, 2;
```

---

## 4. The Pipeline Velocity Equation & Diagnostic Playbook

Revenue generation is a physical throughput system governed by the **Pipeline Velocity Equation**:

$$\text{Pipeline Velocity (\$/Day)} = \frac{N_{\text{SQO}} \times \text{ACV} \times \text{Win Rate}}{\text{Sales Cycle Length (Days)}}$$

Where:
- $N_{\text{SQO}}$ = Count of active/monthly Sales Qualified Opportunities created
- $\text{ACV}$ = Average Contract Value (New Business ARR per Closed-Won deal)
- $\text{Win Rate}$ = Cohort SQO-to-Closed-Won conversion rate
- $\text{Sales Cycle Length}$ = Median (or Mean, outlier-capped) days from **SQO Creation (`Stage 1`)** to **Closed-Won**

### Compounding Leverage Sensitivity Analysis

Most demand teams obsess exclusively over $N_{\text{SQO}}$ (top-of-funnel volume), ignoring the other three levers. Because the equation is multiplicative, **small simultaneous improvements compound dramatically**:

| Lever Scenario | $N_{\text{SQO}}$ / Qtr | ACV | Win Rate | Sales Cycle (Days) | Quarterly Pipeline Velocity ($) | % Gain vs. Baseline |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Baseline** | `100` | `$40,000` | `25.0%` | `90` | `$1,000,000` (`$11,111/day`) | `0.0%` |
| **+10% SQO Volume Only** | `110` | `$40,000` | `25.0%` | `90` | `$1,100,000` (`$12,222/day`) | `+10.0%` |
| **+10% Win Rate Only** | `100` | `$40,000` | `27.5%` | `90` | `$1,100,000` (`$12,222/day`) | `+10.0%` |
| **-10% Sales Cycle Only** | `100` | `$40,000` | `25.0%` | `81` | `$1,111,111` (`$12,346/day`) | `+11.1%` |
| **+10% Across All 4 Levers** | `110` | `$44,000` | `27.5%` | `81` | **`$1,478,889` (`$16,432/day`)** | **`+47.9%`** |

### Directional Funnel Benchmarks by B2B Segment

| Metric | High-Velocity SMB (<$15K ACV) | Mid-Market ($15K–$75K ACV) | Enterprise (>$75K ACV) |
| :--- | :---: | :---: | :---: |
| **Declared Intent -> SAL (Meeting Held)** | `55% – 70%` | `65% – 80%` | `70% – 85%` |
| **SAL -> SQO (Pipeline Created)** | `40% – 55%` | `45% – 60%` | `50% – 65%` |
| **Declared Intent -> SQO (End-to-End)** | `22% – 38%` | `30% – 45%` | `35% – 50%` |
| **Outbound Account Worked -> SQO** | `1.5% – 3.0%` | `2.0% – 4.0%` | `3.0% – 6.0%` |
| **SQO -> Closed-Won (Win Rate)** | `20% – 30%` | `22% – 30%` | `18% – 26%` |
| **Median Sales Cycle (SQO -> Won)** | `14 – 35 days` | `45 – 90 days` | `120 – 270+ days` |
| **Pipeline Coverage Ratio (Start of Qtr)** | `2.5x – 3.0x` | `3.0x – 4.0x` | `3.5x – 5.0x` |

### Funnel Bottleneck Diagnostic Matrix

| Observed Symptom | Likely Bottleneck | Root Cause Hypotheses | Immediate Diagnostic & Fix |
| :--- | :--- | :--- | :--- |
| **DI -> SAL < 55%** | Speed-to-Lead, Routing Friction, or Non-ICP Traffic | No instant booking on thank-you page; slow response (>1 hr); Paid Search broad match pulling students/SMBs | Audit median Speed-to-Lead & instant-scheduler completion rate; segment DI->SAL by `icp_tier` and `utm_campaign`. |
| **SAL -> SQO < 40%** | Qualification Mismatch or Weak Discovery | Misaligned landing page promise (e.g., offering a "free audit" to non-buyers); AEs failing to uncover pain; inconsistent Stage 1 definition | Listen to 10 random `SAL Rejected` Gong calls; audit rejection reason distribution (`No Budget/Timing` vs. `Bad Fit`). |
| **SQO -> Win < 18% (on Track 1)** | Late-Stage Competitive Loss or Premature SQO Creation | AEs inflating pipeline with unqualified Stage 1 deals ("happy ears"); missing competitive battlecards or security/SOC2 friction | Compare Win Rate by AE and by `funnel_track`; tighten RevOps Stage 1 entry audit; build targeted bottom-of-funnel enablement. |
| **Sales Cycle Lengthening (+20% QoQ)** | Multi-Threading Deficit or Procurement Stall | Single-threaded deals relying on one mid-level champion; CFO/Security brought in too late | Track average `contacts_engaged_per_sqo`; trigger ABM air-cover ads + executive outreach on active Stage 2+ accounts. |

---

## 5. Marketing–Sales SLA Architecture (Bidirectional Operating Contract)

A Service Level Agreement (SLA) fails when it is a one-way policing document from Marketing to Sales. A high-functioning RevOps SLA is a **bidirectional contract** with automated enforcement, escalation paths, and weekly executive visibility.

### Bidirectional SLA Commitments

| Dimension | Marketing / Demand Gen Commitments | Sales / BDR Commitments |
| :--- | :--- | :--- |
| **Volume & Mix** | Deliver quarterly **SQO Pipeline ($)** target split explicitly by Track 1 (DI) and Track 2 (PQL)—never substitute Track 3 downloads for Track 1 shortfalls. | Maintain full AE/SDR routing coverage during business hours with out-of-office (OOO) auto-skip active in routing tool. |
| **Quality / Fit Floor** | Maintain `>= 80%` ICP Fit Rate (Tier 1/2/3) on all routed Declared Intent leads; auto-suppress personal emails/competitors/existing customers from AE calendars. | Accept/disposition **100% of assigned leads** with structured reason codes (`SAL Accepted` or `Rejected - [Reason]`) within **5 business days**. |
| **Context & Enrichment** | Populate `company_size`, `industry`, `sra_raw_text`, `last_3_pages_viewed`, and `account_intent_signals` in CRM **within 60 seconds** of form fill prior to routing alert. | Review SRA text and context card *before* first touch; never send generic "Thanks for your interest" templates to buyers who already stated their use case. |
| **Speed & Persistence** | Guarantee `< 60 sec` form-to-CRM webhook latency and instant calendar rendering for Tier 1–3 ICP form fills. | **Track 1 (Unbooked DI):** First human touch (call + personalized email) in **< 5 minutes** (business hours) / **< 60 minutes** (next business morning for off-hours). Execute minimum **6 multi-channel touches over 10 business days** before marking `Unresponsive`. |

### Automated Speed-to-Lead & Escalation Workflow

```mermaid
sequenceDiagram
    autonumber
    participant Buyer as "ICP Buyer (Track 1 Form)"
    participant Router as "Enrichment & Routing Engine"
    participant Owner as "Assigned AE / SDR"
    participant Mgr as "Sales / BDR Manager"
    participant RevOps as "RevOps SLA Monitor"

    Buyer->>Router: Submits Demo Form (t = 0s)
    Router->>Router: Enriches Firmographics + ICP Check + Checks Existing Account Owner (t = 10s)
    alt Instant Calendar Booked
        Buyer->>Owner: Selects Time Slot Directly -> Calendar Invite + Context Card Sent (t = 45s)
    else Form Submitted Without Booking Time
        Router->>Owner: High-Priority Slack Alert + CRM Task Assigned (t = 30s)
        Note over Owner: 5-Minute Speed-to-Lead SLA Clock Starts
        alt No Logged Call/Email at t = 15 min (Business Hours)
            Router->>Owner: Automated Reassignment Warning
            Router->>Owner: Reassigns Lead to Next Available Round-Robin Rep (t = 15m)
            Router->>Mgr: Posts SLA Breach Alert to #sla-escalations Channel
        end
    end
    RevOps->>RevOps: Logs Business-Hours Adjusted Speed-to-Lead & Weekly Compliance %
```

### BI / SQL Specification: Business-Hours Speed-to-Lead & SLA Compliance

```sql
-- Conceptual Warehouse Spec: fact_sla_compliance (Track 1 Declared Intent)
WITH lead_response AS (
    SELECT
        l.lead_id,
        l.assigned_rep_id,
        l.rep_team,
        l.di_timestamp_utc,
        l.instant_meeting_booked_flag,
        MIN(a.activity_timestamp_utc) AS first_human_touch_utc,
        -- Use a calendar spine / UDF to exclude nights & weekends (08:00-18:00 local)
        business_minutes_between(l.di_timestamp_utc, MIN(a.activity_timestamp_utc)) AS biz_min_to_first_touch,
        COUNT(CASE WHEN a.activity_timestamp_utc <= DATEADD(day, 14, l.di_timestamp_utc) THEN 1 END) AS touches_14d,
        l.sal_disposition_timestamp_utc,
        business_days_between(l.di_timestamp_utc, l.sal_disposition_timestamp_utc) AS biz_days_to_disposition
    FROM fact_declared_intent_leads l
    LEFT JOIN fact_sales_activities a
      ON l.lead_id = a.lead_id
     AND a.activity_type IN ('Outbound Call', 'Manual Email', 'LinkedIn DM')
     AND a.is_automated_sequence = FALSE
     AND a.activity_timestamp_utc >= l.di_timestamp_utc
    WHERE l.icp_tier IN ('Tier 1', 'Tier 2', 'Tier 3')
    GROUP BY 1, 2, 3, 4, 5, 9, 10
)
SELECT
    DATE_TRUNC('week', di_timestamp_utc) AS week_start,
    rep_team,
    COUNT(*) AS total_icp_di_leads,
    -- Speed-to-Lead SLA: Instant Booked OR Human Touch <= 5 biz mins (or <= 15m tolerance)
    ROUND(100.0 * COUNT(CASE WHEN instant_meeting_booked_flag OR biz_min_to_first_touch <= 5 THEN 1 END) / COUNT(*), 1) AS sla_5min_compliance_pct,
    PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY biz_min_to_first_touch) AS median_stl_biz_mins,
    PERCENTILE_CONT(0.9) WITHIN GROUP (ORDER BY biz_min_to_first_touch) AS p90_stl_biz_mins,
    -- Disposition SLA: Accepted/Rejected within 5 business days
    ROUND(100.0 * COUNT(CASE WHEN biz_days_to_disposition <= 5 THEN 1 END) / COUNT(*), 1) AS disposition_sla_pct,
    -- Persistence SLA: >= 6 touches if not yet booked/rejected
    ROUND(100.0 * COUNT(CASE WHEN instant_meeting_booked_flag OR sal_disposition_timestamp_utc IS NOT NULL OR touches_14d >= 6 THEN 1 END) / COUNT(*), 1) AS persistence_sla_pct
FROM lead_response
GROUP BY 1, 2
ORDER BY 1 DESC, 2;
```

---

## 6. Executive & Operational Dashboard Blueprint

Avoid building a 40-chart mega-dashboard nobody reads. Deploy **three focused, role-specific views** powered by the same canonical warehouse models:

| Dashboard Tier | Primary Audience | Cadence | Mandatory Modules & KPIs | Red / Yellow / Green Alert Triggers |
| :--- | :--- | :--- | :--- | :--- |
| **Layer 1: Board & Exec Revenue View** | CEO, CFO, CRO, CMO | Monthly / Quarterly | 1. SQO Pipeline Created ($) vs. Plan by Split-Funnel Track<br/>2. Pipeline Velocity ($/day) & 4-Lever Trend<br/>3. Blended CAC, Payback Months, Pipeline MER<br/>4. Cohort Win Rate & Sales Cycle by Segment | **Red:** Quarterly SQO Pacing `<85%`; Pipeline Coverage `<3.0x`; Blended Payback `>18 mo` (Mid-Market) |
| **Layer 2: Weekly Demand & Pipeline Operating View** | VP Demand Gen, VP Sales, RevOps | Weekly (Monday 9 AM) | 1. Track 1 DI Volume & ICP Fit % (WoW & 4-wk rolling)<br/>2. True Cohort Conversion Funnel (`DI->SAL->SQO`)<br/>3. Channel Calibrated iCPA vs. Target (`./02-incrementality-and-mmm.md`)<br/>4. Top SRA Catalysts & Branded Demand Trend | **Red:** DI ICP Fit `<75%`; Cohort DI->SQO drops `>20%` vs. 90-day baseline; Unbooked DI `>35%` |
| **Layer 3: Daily RevOps & SLA Hygiene View** | BDR/AE Managers, RevOps | Daily (Slack Digest) | 1. Unworked Track 1 Leads `>15 min` old<br/>2. Median & P90 Speed-to-Lead by Rep<br/>3. Stale SALs `>5 biz days` without Disposition<br/>4. Zombie SQOs (`close_date < TODAY` or `0` activity in 21 days) | **Red:** Any Track 1 Lead untouched `>15 min`; Rep SLA Compliance `<85%`; Zombie Pipeline `>15%` of total |

---

## 7. Failure Modes & Anti-Patterns

1. **The "Gate-Everything" MQL Inflation Loop**
   - *Symptom:* Marketing gates blog posts, webinars, and calculators to hit a 1,500 MQL/month quota; SDRs ignore alerts; Sales and Marketing blame each other.
   - *Fix:* Retire blended MQL quotas permanently. Make **Track 1 Declared Intent SQO $** and **Total Marketing-Originated SQO $** the primary marketing goals.
2. **In-Period Ratio Blindness**
   - *Symptom:* Leadership panics when monthly conversion rate swings wildly from 18% to 39% month-to-month.
   - *Fix:* Enforce cohort-anchored reporting with explicit 30/45/90-day maturity flags in BI.
3. **Zombie Pipeline & "Happy Ears" SQOs**
   - *Symptom:* Pipeline coverage looks healthy at `4.5x`, yet the company misses its ARR target by 35%.
   - *Fix:* Enforce automated Stage 1 Manager/RevOps entry gating and auto-flag any SQO with `>21 days` of zero buyer two-way activity or `>=2` close-date pushbacks.
4. **Speed-to-Lead Without Reassignment Teeth**
   - *Symptom:* The SLA says "5 minutes," everyone agrees in Q1 kickoff, and by Q2 median response time drifts back to 6 hours.
   - *Fix:* Automate a **15-minute round-robin clawback** in your routing engine (Chili Piper / LeanData / Default) and post weekly rep-level SLA scorecards in the shared GTM leadership channel.
5. **Treating Track 3 (MQA) Leads Like Track 1 Hand-Raisers**
   - *Symptom:* SDR calls someone 3 minutes after they downloaded a whitepaper asking *"Ready to see a demo?"*—burning brand trust and generating <1% conversion.
   - *Fix:* Never route single content downloads to AE calendars. Only graduate accounts from Track 3 to Outbound when multiple ICP signals cluster (see `../03-core-methodologies/02-signal-based-gtm-and-abx.md`).
6. **Unstandardized Rejection Codes**
   - *Symptom:* 70% of rejected leads are marked `"Other"` or `"Unqualified"` with no detail, preventing Demand Gen from fixing targeting.
   - *Fix:* Restrict CRM rejection picklists to 6 mutually exclusive codes (`Non-ICP Firmographics`, `Wrong Persona / No Authority`, `Competitor / Student / Vendor`, `No-Show / Unresponsive after 6 Touches`, `Timing > 12 Months`, `Duplicate / Existing Customer`).

---

## Related Playbooks & Templates

- **Templates & Agreements:** [Marketing-Sales SLA Agreement](../06-templates/06-marketing-sales-sla-agreement.md) | [Demand Gen Audit Scorecard](../06-templates/07-demand-gen-audit-scorecard.md) | [Quarterly Demand Gen Plan](../06-templates/02-quarterly-demand-gen-plan.md)
- **SOPs:** [Lead Routing & Speed-to-Lead SOP](../05-sops/05-lead-routing-and-speed-to-lead-sop.md) | [Weekly Demand Operating Cadence](../05-sops/01-weekly-demand-operating-cadence.md) | [Signal-to-Outbound Workflow SOP](../05-sops/03-signal-to-outbound-workflow-sop.md)
- **Measurement & Analytics:** [Hybrid Attribution Framework](./01-hybrid-attribution-framework.md) | [Incrementality Testing & MMM](./02-incrementality-and-mmm.md)
- **Foundations & Motions:** [Unit Economics & Funnel Math](../01-foundations/04-unit-economics-funnel-math.md) | [PLG & Product-Led Sales](../02-gtm-motions/02-plg-and-product-led-sales.md) | [High-Velocity SMB Inbound](../02-gtm-motions/03-high-velocity-smb-inbound.md)
