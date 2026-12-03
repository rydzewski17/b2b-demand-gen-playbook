# SOP 01: Weekly Demand Operating Cadence

| Metadata | Details |
| :--- | :--- |
| **Document ID** | `SOP-01` |
| **Primary Owner** | VP of Marketing / Head of Demand Generation |
| **Co-Owners** | RevOps Lead, Sales Development Manager, VP of Sales |
| **Cadence** | Weekly, Bi-Weekly, Monthly, and Quarterly |
| **Last Reviewed** | `YYYY-MM-DD` (Update Quarterly) |
| **Core Objective** | Maintain tight operational alignment between Marketing, RevOps, and Sales so pipeline gaps are detected within 7 days and resource reallocations happen before quarters are lost. |

---

## 1. Purpose & Operating Philosophy

High-performing B2B demand teams do not manage pipeline through end-of-quarter heroics; they run a predictable **operating cadence** where leading indicators (declared-intent inbound, qualified engagement, creative fatigue, SLA compliance) are inspected weekly and structural bets (budget shifts, ICP recalibration, channel mix) are decided monthly and quarterly.

Every meeting in this cadence follows three non-negotiable rules:
1. **No Live Data Pulling:** Pre-reads and dashboard snapshots must be posted in `#gtm-pipeline-council` at least **12 business hours** before the meeting.
2. **Decisions Over Updates:** Status updates are asynchronous (written in pre-read). Live time is strictly reserved for diagnosing variances, unblocking bottlenecks, and assigning owners.
3. **Closed-Loop Logging:** Every action item and strategic decision is logged with a single Directly Responsible Individual (DRI) and due date.

---

## 2. Operating Rhythm Overview

```mermaid
flowchart LR
    W1["Weekly: Monday\nDemand & RevOps Sync (30m)"] --> W2["Weekly: Tuesday\nPipeline Council (45m)"]
    W2 --> B1["Bi-Weekly: Wednesday\nCreative & ABX Sprint Review (45m)"]
    B1 --> M1["Monthly: First Thursday\nPipeline & Attribution Review (60m)"]
    M1 --> Q1["Quarterly: Week 11\nQBR & Next-Quarter Planning (120m)"]
    Q1 -. "Targets & Budget Reset" .-> W1
```

| Ritual | Frequency | Timing | Duration | Chair (DRI) | Core Output |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Demand & RevOps Ops Sync** | Weekly | Mon 9:30 AM | 30 min | Head of Demand Gen | Campaign QA clearances, routing/SLA fixes, experiment ship list |
| **GTM Pipeline Council** | Weekly | Tue 10:00 AM | 45 min | VP Marketing + VP Sales | Pipeline gap diagnosis, lead quality feedback, outbound/inbound rebalance |
| **Creative & ABX Sprint Review** | Bi-Weekly | Wed 1:00 PM | 45 min | Paid Media Lead + ABX Lead | Creative kills/scales, new test hooks, target account play adjustments |
| **Monthly Demand & Attribution Review** | Monthly | 1st Thu 10:00 AM | 60 min | VP Marketing + RevOps Lead | Hybrid attribution readout, CAC/payback pacing, channel budget reallocations |
| **Quarterly Business Review (QBR) & Planning** | Quarterly | Week 11 of Quarter | 120 min | CRO / VP Marketing | Next-quarter reverse funnel plan, ICP/SLA updates, top 5 strategic bets |

---

## 3. RACI Matrix Across Operating Rituals

*(R = Responsible, A = Accountable, C = Consulted, I = Informed)*

| Operating Activity | VP Marketing / Head of Demand | RevOps Lead | Paid Media / Growth Lead | Content / PMM Lead | VP Sales / Sales Director | SDR Manager | Finance / FP&A |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Pre-read dashboard & pacing snapshot | C | **R** | C | I | I | C | I |
| Weekly Demand & RevOps Sync | **A/R** | **R** | **R** | C | I | C | I |
| Weekly Pipeline Council | **A** | **R** | C | C | **A** | **R** | I |
| Bi-Weekly Creative & ABX Sprint | **A** | I | **R** | **R** | I | C | I |
| Monthly Budget Reallocation (>10% shift) | **A/R** | C | **R** | I | C | I | **C/A** |
| Quarterly Reverse Funnel & SLA Reset | **R** | **R** | C | C | **R** | C | **A** |

---

## 4. Detailed Meeting Agendas & Pre-Read Requirements

### 4.1 Weekly Demand & RevOps Ops Sync (Monday, 30 min)

**Attendees:** Head of Demand Gen (Chair), Paid Media Lead, Content/Lifecycle Lead, RevOps Lead, Web/CRO Owner.

**Pre-Read SLA:** Posted by **Monday 8:00 AM** in `#demand-gen-ops`.
- Live pacing vs. weekly target for Declared-Intent Leads (`Demo / Talk to Sales / Pricing`), PQLs (if PLG), and Paid Spend.
- Any active P1/P2 tracking, routing, or form-submission alerts from the prior 7 days.
- Campaign Launch Tracker status (upcoming launches in next 14 days).

**Time-Boxed Agenda:**
1. **00–05 min | Pacing & Anomalies:** Check spend pacing (±10% variance flag) and conversion-rate drops (>15% WoW drop on high-intent pages).
2. **05–15 min | Launch Pipeline & QA Gate:** Review upcoming launches against [SOP 02: Campaign Launch & QA](./02-campaign-launch-and-qa-sop.md). No campaign ships without RevOps tracking sign-off.
3. **15–23 min | Active Experiments & CRO:** Review running tests from [Template 04: Experiment Brief & Log](../06-templates/04-experiment-brief-and-log.md); decide ship/iterate/kill.
4. **23–30 min | RevOps Blockers & Tickets:** Prioritize CRM, enrichment, attribution, or routing tickets for the week.

---

### 4.2 Weekly GTM Pipeline Council (Tuesday, 45 min)

**Attendees:** VP Marketing (Co-Chair), VP Sales (Co-Chair), Head of Demand Gen, RevOps Lead, SDR Manager, Sales Enablement / PMM Lead.

**Pre-Read SLA:** Posted by **Monday 5:00 PM** in `#gtm-pipeline-council` using the standardized Pipeline Snapshot table below.

#### Mandatory Weekly Pre-Read Metrics Table

| Metric | QTD Actual | QTD Target | Pacing % | WoW Trend | Status |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **New Pipeline Created ($)** | `$___` | `$___` | `___%` | `+/-___%` | `G / Y / R` |
| **Inbound Declared-Intent SQOs (# / $)** | `___ / $___` | `___ / $___` | `___%` | `+/-___%` | `G / Y / R` |
| **Outbound / ABX SQOs (# / $)** | `___ / $___` | `___ / $___` | `___%` | `+/-___%` | `G / Y / R` |
| **PLG / PQL SQOs (# / $)** *(if applicable)* | `___ / $___` | `___ / $___` | `___%` | `+/-___%` | `G / Y / R` |
| **Declared-Intent -> SAL Accept Rate (%)** | `___%` | `>= 75%` | — | `+/-___%` | `G / Y / R` |
| **SAL -> SQO Conversion Rate (%)** | `___%` | `>= 35%` | — | `+/-___%` | `G / Y / R` |
| **Speed-to-Lead Median (Tier 1 Inbound)** | `___ min` | `< 5 min` | — | `+/-___ min` | `G / Y / R` |
| **SLA Compliance Rate (% Worked on Time)** | `___%` | `>= 95%` | — | `+/-___%` | `G / Y / R` |
| **Rolling 30-Day Pipeline Coverage Ratio** | `___x` | `>= 3.5x` | — | `+/-___x` | `G / Y / R` |

*(Status thresholds: **Green (G)** >= 95% of pacing target; **Yellow (Y)** 80–94%; **Red (R)** < 80%.)*

**Time-Boxed Agenda:**
1. **00–05 min | Silent Pre-Read Check & Red-Flag Callout:** Skip green metrics. Immediately isolate every Yellow/Red metric.
2. **05–15 min | Pipeline Coverage & Source Mix Diagnosis:** Identify gaps by segment (Enterprise / Mid-Market / SMB) and source (Declared-Intent Inbound, Signal-Based Outbound, Partner/PLG).
3. **15–25 min | Lead Quality & Speed-to-Lead Audit:**
   - Review top 3 Disqualified (DQ) reasons from the past 7 days.
   - Audit any SLA breaches (>5 min response on high-intent inbound or unworked SALs >24h).
   - Spot-check 2–3 real Gong/call recordings or Self-Reported Attribution (SRA) verbatims from new SQOs.
4. **25–35 min | Signal & ABX Coordination:** Review Tier-1 target account engagement surges (pricing visits, multi-threading, G2 intent) and confirm AE/SDR follow-up plays.
5. **35–45 min | Decisions, Corrective Actions & Owners:** Lock 1–3 high-leverage interventions for the next 7 days and record them in the Decision Log (Section 6).

---

### 4.3 Bi-Weekly Creative & ABX Sprint Review (Wednesday, 45 min)

**Attendees:** Head of Demand Gen, Paid Media Lead, Creative/Design Lead, PMM/Content Lead, ABX/SDR Lead.

**Pre-Read SLA:** Posted Tuesday 5:00 PM — creative performance matrix (last 14 days), Gong/SRA insight snippets, ABX account engagement scorecard.

**Time-Boxed Agenda:**
1. **00–10 min | Voice-of-Customer Mining:** Review 3–5 fresh buyer objections, trigger events, and exact phrasing from Gong calls and SRA submissions.
2. **10–25 min | Paid Creative Kill/Scale Decisions:** Apply thresholds from [SOP 04: Paid Creative Testing](./04-paid-creative-testing-sop.md). Pause fatigued assets; promote winners to Evergreen Scaling campaigns; approve next sprint's 4–6 modular variants.
3. **25–38 min | ABX & Signal Play Calibration:** Review reply rates and meeting conversion by signal type ([SOP 03: Signal-to-Outbound Workflow](./03-signal-to-outbound-workflow-sop.md)). Retire low-converting plays; double down on top triggers.
4. **38–45 min | Production Assignments:** Confirm asset due dates (Copy, Design, Landing Page, Outbound Sequence).

---

### 4.4 Monthly Demand & Attribution Review (1st Thursday, 60 min)

**Attendees:** VP Marketing, VP Sales, RevOps Lead, Head of Demand Gen, Content/PMM Lead, Finance Business Partner.

**Pre-Read SLA:** Posted 24 hours prior — full hybrid attribution deck (Software Multi-Touch + Self-Reported Attribution + Blended CAC/Pipeline Efficiency).

**Time-Boxed Agenda:**
1. **00–10 min | Blended Efficiency & Unit Economics:** Review Blended Marketing CAC, Pipeline-to-Spend Ratio, CAC Payback, and Creation vs. Capture spend split.
2. **10–25 min | Hybrid Attribution Readout:** Compare Software Attribution (First-Touch / W-Shaped) against Self-Reported Attribution (SRA) themes ([Hybrid Attribution Framework](../04-measurement-and-analytics/01-hybrid-attribution-framework.md)). Highlight "dark social" channels driving pipeline that software misses.
3. **25–40 min | Channel Portfolio & Incrementality Review:** Evaluate channel marginal cost per SQO; review active geo-holdout or lift tests.
4. **40–52 min | Budget Reallocation Decisions:** Reallocate up to 15–20% of monthly variable media spend toward outperforming channels/campaigns or under-invested segments.
5. **52–60 min | Next-Month Priority Lock:** Confirm top 3 operational focus areas and resource dependencies.

---

### 4.5 Quarterly Business Review (QBR) & Planning (Week 11, 120 min)

**Attendees:** CRO, VP Marketing, VP Sales, VP Product/PLG (if applicable), RevOps Lead, Finance Lead, Demand Gen & PMM Leads.

**Pre-Read SLA:** Completed draft of [Template 02: Quarterly Demand Gen Plan](../06-templates/02-quarterly-demand-gen-plan.md) circulated 48 hours prior.

**Time-Boxed Agenda:**
1. **00–25 min | Quarter-in-Review Post-Mortem:** Actuals vs. plan across bookings, pipeline, SQOs, win rates, ACV, and sales cycle length. Honest teardown of missed bets.
2. **25–50 min | ICP, Messaging & Motion Calibration:** Review Win/Loss data and segment conversion rates; decide if ICP tiers or anti-ICP rules require updating ([Template 01: ICP & Buying Committee Canvas](../06-templates/01-icp-and-buying-committee-canvas.md)).
3. **50–80 min | Next-Quarter Reverse Funnel & Budget Lock:** Finalize pipeline targets by source, Creation vs. Capture budget split, and channel allocation.
4. **80–105 min | Top 5 Strategic Bets & SLA Recalibration:** Lock 5 quarterly bets with owners and kill criteria; re-sign or adjust [Template 06: Marketing-Sales SLA Agreement](../06-templates/06-marketing-sales-sla-agreement.md).
5. **105–120 min | Risks, Headcount & Tooling Sign-Off:** Finalize Finance/Exec approvals on tooling, agencies, or hires.

---

## 5. Escalation Paths & Variance Triggers

Do **not** wait for the next Monthly or Quarterly review if a severe operational breach occurs. Trigger immediate escalation according to the matrix below:

| Trigger Condition | Severity | Escalation Owner | Response SLA | Required Immediate Action |
| :--- | :---: | :--- | :---: | :--- |
| Lead capture form broken, routing stalled, or CAPI/pixel outage | **P0 (Critical)** | RevOps Lead + Web Owner | **< 1 hour** | Pause paid capture spend if >2h outage; route leads manually via Slack backup; deploy hotfix. |
| Tier-1 Declared-Intent Speed-to-Lead > 15 min for 2 consecutive days | **P1 (High)** | SDR Manager + VP Sales | **< 4 hours** | Audit rep availability/routing queues; enable auto-reassignment per [SOP 05](./05-lead-routing-and-speed-to-lead-sop.md). |
| Rolling 2-week SQO pacing < 75% of target | **P1 (High)** | VP Marketing + VP Sales | **< 24 hours** | Convene ad-hoc Pipeline War Room; shift flexible capture budget & launch high-intent signal blitz. |
| Declared-Intent -> SAL Accept Rate drops < 60% in a week | **P2 (Medium)** | Head of Demand Gen + SDR Mgr | **< 48 hours** | Pull 20 rejected leads; diagnose targeting drift vs. form friction vs. rep cherry-picking. |
| Monthly Paid Spend pacing > 110% or < 85% at mid-month | **P2 (Medium)** | Paid Media Lead | **< 48 hours** | Re-pace daily caps; notify Finance if forecasted variance exceeds ±5%. |

---

## 6. Operational Checklists & Decision Log

### Weekly Pre-Pipeline Council Checklist (RevOps & Demand Gen)

- [ ] CRM pipeline & attribution dashboards refreshed and verified against billing/ERP data (no duplicate opps).
- [ ] All High-Intent Inbound leads from prior 7 days audited for SLA response time and disposition accuracy.
- [ ] Self-Reported Attribution (SRA) free-text entries normalized into standard buckets ([Template 05](../06-templates/05-utm-and-campaign-taxonomy.md)).
- [ ] Paid spend pulled across all ad platforms and reconciled with CRM Campaign costs.
- [ ] Pre-read snapshot posted in `#gtm-pipeline-council` by Monday 5:00 PM with explicit Yellow/Red callouts.
- [ ] Prior week's Decision Log action items updated with `Done / In Progress / Blocked` status.

### Standard Decision & Action Log Format

Maintain a persistent rolling log (Notion, Confluence, or Git markdown) using this schema:

| Date | Forum | Decision / Action Item | Metric / Hypothesis Impacted | DRI | Due Date | Status | Outcome / Notes |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `YYYY-MM-DD` | Pipeline Council | Shift `$15K/mo` from LinkedIn Lead Gen Forms to Website Demo Retargeting | Improve SAL accept rate from 58% to 78% | Paid Media Lead | `YYYY-MM-DD` | `Open` | Monitor 14-day SAL & SQO rate |
| `YYYY-MM-DD` | Demand Sync | Add firmographic routing filter to exclude `<25` employee companies from AE calendars | Protect AE calendar capacity; lift SQO rate | RevOps Lead | `YYYY-MM-DD` | `Done` | Routed SMB self-serve to PLG flow |

---

## Related Playbooks

- [Unit Economics & Funnel Math](../01-foundations/04-unit-economics-funnel-math.md)
- [Hybrid Attribution Framework](../04-measurement-and-analytics/01-hybrid-attribution-framework.md)
- [Pipeline Analytics & SLAs](../04-measurement-and-analytics/03-pipeline-analytics-and-slas.md)
- [SOP 02: Campaign Launch & QA](./02-campaign-launch-and-qa-sop.md)
- [SOP 04: Paid Creative Testing](./04-paid-creative-testing-sop.md)
- [SOP 05: Lead Routing & Speed-to-Lead](./05-lead-routing-and-speed-to-lead-sop.md)
- [Template 02: Quarterly Demand Gen Plan](../06-templates/02-quarterly-demand-gen-plan.md)
- [Template 06: Marketing-Sales SLA Agreement](../06-templates/06-marketing-sales-sla-agreement.md)
