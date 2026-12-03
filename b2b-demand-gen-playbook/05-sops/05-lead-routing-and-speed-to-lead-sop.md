# SOP 05: Lead Routing & Speed-to-Lead Enforcement

| Metadata | Details |
| :--- | :--- |
| **Document ID** | `SOP-05` |
| **Primary Owner** | RevOps Lead |
| **Co-Owners** | SDR Manager, VP of Sales, Head of Demand Gen |
| **Core SLA** | **< 5 minutes** for Tier-1 Declared-Intent Inbound (business hours) / **< 2 hours** for Tier-2 PQL & Warm Signals |
| **Last Reviewed** | `YYYY-MM-DD` (Update Quarterly) |
| **Core Objective** | Ensure 100% of high-intent buyers are enriched, accurately matched to existing accounts, routed to the exact right rep in seconds, and engaged within strict SLAs with automated re-assignment on breach. |

---

## 1. Purpose & Revenue Impact

Speed-to-lead is the single highest-ROI operational lever in B2B demand capture. Responding to a declared-intent demo request in **< 5 minutes** versus > 30 minutes routinely yields a **2×–4× lift in meeting hold rates and SQO conversion**. Conversely, slow routing, orphaned leads, and rep cherry-picking quietly burn 20–40% of paid capture spend.

---

## 2. End-to-End Lead Intake & Routing Waterfall

```mermaid
flowchart TD
    IN["1. Lead Intake\n(Demo Form, Pricing, Chat, PQL, Event)"] --> VAL["2. Validation & Hygiene\n(Bot Filter, Personal Email Check, Dedup)"]
    VAL --> ENR["3. Real-Time Enrichment Waterfall\n(Clearbit/Clay -> Apollo -> ZoomInfo)"]
    ENR --> L2A["4. Lead-to-Account (L2A) Matching\n(Domain -> Parent/Subsidiary -> Fuzzy Name)"]
    L2A --> CLASS{"5. Intent & ICP\nClassification"}

    CLASS -- "Declared-Intent + ICP\n(Demo / Talk to Sales)" --> INST{"Instant Scheduler\nBooked?"}
    INST -- "Yes" --> CONF["Route to Booked AE/SDR\n+ Instant Slack Alert"]
    INST -- "No (Unbooked)" --> WF["6. Routing Waterfall"]

    WF --> R1{"Existing Customer\nor Open Opp?"}
    R1 -- "Yes" --> OWN1["Route to Account Owner / CSM\n(Zero SDR Interference)"]
    R1 -- "No" --> R2{"Named / ABM\nTarget Account?"}
    R2 -- "Yes" --> OWN2["Route to Assigned ABM AE + SDR"]
    R2 -- "No" --> R3{"Matches Territory\n(Geo / Segment)?"}
    R3 -- "Yes" --> RR["Weighted Round-Robin\nwithin Territory Pool"]
    R3 -- "No" --> FALL["Fallback Catch-All Queue\n+ RevOps Alert"]

    OWN2 --> SLA["7. Speed-to-Lead Timer\n(5-Min SLA Enforcement)"]
    RR --> SLA
    SLA -- "No Action @ T+15m" --> REAS["Auto-Reassign to Next\nAvailable Rep + Manager Ping"]

    CLASS -- "Non-ICP / Low-Intent\n(Content / Student / <25 Emp)" --> NURT["Automated Nurture /\nPLG Self-Serve Track"]
```

---

## 3. Step-by-Step Operational Rules

### Step 1: Intake, Normalization & Spam Filtering (`T+0s` to `T+10s`)
**Owner:** Automated (Marketing Automation / Form Router — Chili Piper, Default, LeanData, or HubSpot/SFDC Flow)

1. **Instant Capture & Scheduler Priority:** All high-intent forms (`Book a Demo`, `Contact Sales`, `Pricing Inquiry`) must display an **instant calendar booking modal** upon submission for qualified ICP leads (using real-time enrichment from work email domain so forms stay <= 4 fields).
2. **Spam & Bot Quarantine:** Block disposable domains (`mailinator.com`, etc.), reCAPTCHA/honeypot failures, and known test strings; route to `Quarantine Queue` (never pollute SDR queues).
3. **Personal Email Handling (`gmail.com`, `yahoo.com`, etc.):**
   - Do **not** hard-block on form submit if it hurts conversion for PLG/SMB; instead, flag `is_freemail = true`.
   - For Enterprise/Mid-Market demo forms, prompt softly: *"Please enter your work email for instant scheduling"* (override allowed if user persists, routed to SDR verification queue).
4. **Deduplication Order:** Check CRM in exact priority: `(1) Existing Contact Email` -> `(2) Existing Lead Email` -> `(3) Create New Record`. Never overwrite original `First-Touch UTM` or `Original Lead Source` fields; write new submissions to `Most Recent Conversion` fields and append to CRM Campaign.

---

### Step 2: Real-Time Enrichment Waterfall (`T+10s` to `T+30s`)
**Owner:** RevOps Automation

Execute synchronous (sub-3-second for instant scheduling) + asynchronous (sub-30-second for full CRM record) enrichment:

| Priority | Provider Layer | Fields Populated | Fallback Behavior |
| :---: | :--- | :--- | :--- |
| **1** | **Primary Firmographic API** (e.g., Clearbit / ZoomInfo / 6sense) | Employee Count, Revenue, Industry, HQ Country/State, Parent Domain, Tech Stack | If null on Employee Count or Geo, fire Provider 2 |
| **2** | **Secondary Waterfall** (e.g., Clay / Apollo / People Data Labs) | Verified Title, Seniority, Department, LinkedIn URL, Direct Dial | If still null, flag `Enrichment_Status = Manual_Review` |
| **3** | **Internal ICP Scoring Logic** | `ICP_Tier` (`Tier 1`, `Tier 2`, `Tier 3`, `Non-ICP`) and `Segment` (`ENT`, `MM`, `SMB`) | Default un-enriched valid business domains to Mid-Market SDR review (never silently drop!) |

---

### Step 3: Lead-to-Account (L2A) Matching Hierarchy (`T+30s` to `T+45s`)
**Owner:** RevOps Automation (LeanData / Default / HubSpot / SFDC Matching)

Match incoming Leads to existing Accounts using this strict hierarchy to prevent duplicate accounts and territory conflicts:
1. **Exact Website Domain Match** (`acme.com` == `acme.com`), ignoring `www.` and subdomains where appropriate.
2. **Domain Alias / Subsidiary Mapping** (e.g., `subsidiary.com` mapped via Parent Account / DUNS / Clearbit Parent Domain).
3. **Normalized Company Name + Country Match** (strip legal suffixes: `Inc`, `LLC`, `Ltd`, `GmbH`, punctuation) — require >= 90% fuzzy confidence + Geo match.
4. **No Match Found:** Auto-create Account (or hold as unmatched Lead depending on CRM architecture) and pass to Territory Routing.

---

### Step 4: Routing Waterfall Priority (`T+45s` to `T+60s`)
**Owner:** RevOps Lead (Rules Audited Bi-Weekly)

Evaluate routing rules strictly top-to-bottom. First match wins:

| Priority | Routing Rule | Destination | Notification Channel |
| :---: | :--- | :--- | :--- |
| **1** | **Existing Customer (`Type = Customer`)** | Assigned **CSM + Account Manager** (Expansion/Support) | `#cs-customer-inbound` + CRM Task |
| **2** | **Active Open Opportunity (`Stage >= 1`)** | Assigned **Opportunity Owner (AE)** directly | Direct Slack DM + `#inbound-hot-leads` |
| **3** | **Named / ABM Target Account (`Tier 1 TAL`)** | Assigned **ABM AE + Paired SDR** | `#abx-account-signals` + Instant Slack DM |
| **4** | **Recently Worked Account (`Active SDR < 30d`)** | Existing **Active SDR** (preserves relationship continuity) | Direct Slack DM |
| **5** | **Segment & Geo Territory (`ENT / MM / SMB` × `NA / EMEA / APAC`)** | **Weighted Round-Robin** among active, in-office reps in that pool | `#inbound-hot-leads` + CRM Instant Alert |
| **6** | **Non-ICP / Self-Serve (`< Min Employee Threshold` or `Student`)** | **PLG / Self-Serve Automated Email** (link to sandbox/docs/pricing) — **do not route to AE calendars** | Automated Nurture Only |
| **7** | **Fallback / Unmatched Catch-All** | **SDR Manager / RevOps Catch-All Queue** (guarantees zero orphaned leads) | `#revops-routing-alerts` (Immediate ping) |

*Out-of-Office (OOO) Governance:* Reps must toggle OOO status in the routing tool (or sync Google Calendar OOO events) before PTO. Reps marked OOO are automatically paused in Round-Robin pools.

---

### Step 5: Speed-to-Lead SLAs & Automated Breach Re-Assignment
**Owner:** SDR Manager (Enforcement) + RevOps Lead (Automation)

#### Response Time & Activity SLAs by Lead Tier

| Lead Tier | Examples | First Touch SLA (Business Hours) | Off-Hours SLA | Minimum Touch Cadence (First 10 Business Days) |
| :--- | :--- | :---: | :---: | :--- |
| **Tier 1: Declared-Intent Inbound** | Demo Request, Talk to Sales, Pricing Request, High-Intent Chat | **< 5 minutes** *(Unbooked)*<br/>**Instant** *(Calendar Booked)* | First 30 min of next business day (local buyer TZ) | 8 touches across Phone + Email + LinkedIn (first call within 5 min; 2nd call same day) |
| **Tier 2: High-Intent PQL / Tier-1 Signal** | Product paywall trigger, Champion Job Change, Pricing page surge | **< 2 hours** | Next business day by 10:00 AM | 6 touches across Email + Phone + LinkedIn |
| **Tier 3: Warm Engagement** | Live Webinar Attendee, Interactive Benchmark, Booth Scan | **< 24 hours** | Next business day EOD | 4 touches (value-led, non-pushy; nurture if no engagement) |

#### Automated SLA Breach Escalation Ladder (Tier-1 Unbooked Leads)

1. **`T+0 min`:** Lead assigned -> Slack DM + `#inbound-hot-leads` post with 1-click `Claim / Call` button.
2. **`T+5 min` (SLA Warning):** If no logged call, email, or status update (`Working`), automated Slack reminder pings assigned rep.
3. **`T+15 min` (SLA Breach — Auto-Reassignment):** System automatically **re-assigns the lead** to the next available rep in the Round-Robin pool, stamps `SLA_Breached = True`, logs `Original_Assigned_Rep`, and notifies the **SDR Manager** in `#sdr-sla-alerts`.
4. **`T+30 min` (Double Breach — Manager Escalation):** If second rep also misses, lead routes to **SDR Manager / On-Call Lead** for immediate personal intervention.
5. **Consequence Governance:** Reps with `< 90%` weekly Speed-to-Lead compliance are temporarily weighted down (`0.5×`) or paused from the Tier-1 Inbound Round-Robin pool until coached by the SDR Manager.

---

## 4. Standardized Disqualification & Recycle Taxonomy

Reps may **never** leave a lead in `Open` indefinitely or reject it with blank notes. Every worked lead must move within **10 business days** to either `SAL / SQO`, `Recycled`, or `Disqualified` using a **mandatory structured dropdown**:

### Recycle Reasons (Return to Marketing Nurture + Re-Trigger on Future Signal)
- `REC-01: Timing / Not This Quarter` *(Must set follow-up date 60–180 days out)*
- `REC-02: Locked in Competitor Contract` *(Must capture `Competitor_Name` and `Renewal_Month`)*
- `REC-03: No Response After Full Cadence` *(Completed 8+ touches with zero reply)*
- `REC-04: Early Research / Evaluating Education Only` *(Not ready for commercial eval)*

### Disqualification Reasons (Suppress from Sales Follow-Up)
- `DQ-01: Below ICP Size / Revenue Threshold` *(Route to PLG/Self-Serve if available)*
- `DQ-02: Missing Required Tech / Incompatible Architecture`
- `DQ-03: Student / Job Seeker / Agency / Non-Buyer`
- `DQ-04: Competitor / Partner Inquiry` *(Route Partner inquiries to Partnerships)*
- `DQ-05: Spam / Invalid Contact Info / Fake Submission`
- `DQ-06: Out of Supported Geography / Regulatory Exclusion`

---

## 5. Weekly RevOps Routing & SLA Audit Checklist

- [ ] Verify **0 orphaned leads** in Fallback/Unassigned queue older than 2 hours.
- [ ] Audit median & P90 Speed-to-Lead for Tier-1 Declared-Intent leads (Target: Median `< 5 min`, P90 `< 12 min`).
- [ ] Review all `SLA_Breached = True` records with SDR Manager; verify OOO schedules are synced for upcoming week.
- [ ] Spot-check 15 randomly sampled `Disqualified` and `Recycled` leads to confirm no premature rejections or cherry-picking (per [Template 06: Marketing-Sales SLA Agreement](../06-templates/06-marketing-sales-sla-agreement.md)).
- [ ] Confirm enrichment match rate >= 88% on business domains; investigate any API quota or webhook failures.
- [ ] Verify Lead-to-Account match accuracy >= 95% (merge any duplicate accounts created during the week).

---

## Related Playbooks

- [Pipeline Analytics & SLAs](../04-measurement-and-analytics/03-pipeline-analytics-and-slas.md)
- [CRO & Conversion Architecture](../03-core-methodologies/06-cro-and-conversion-architecture.md)
- [High-Velocity SMB Inbound Motion](../02-gtm-motions/03-high-velocity-smb-inbound.md)
- [SOP 01: Weekly Demand Operating Cadence](./01-weekly-demand-operating-cadence.md)
- [SOP 02: Campaign Launch & QA](./02-campaign-launch-and-qa-sop.md)
- [SOP 03: Signal-to-Outbound Workflow](./03-signal-to-outbound-workflow-sop.md)
- [Template 06: Marketing-Sales SLA Agreement](../06-templates/06-marketing-sales-sla-agreement.md)
