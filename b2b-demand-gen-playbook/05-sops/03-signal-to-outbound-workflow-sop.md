# SOP 03: Signal-to-Outbound Workflow

| Metadata | Details |
| :--- | :--- |
| **Document ID** | `SOP-03` |
| **Primary Owner** | GTM Engineer / RevOps Lead |
| **Co-Owners** | ABX Lead, SDR Manager, Head of Demand Gen |
| **Operating SLA** | Tier-1 Signals routed & enrolled within **< 2 hours** (automated) / **< 24 hours** (human-curated 1:1) |
| **Last Reviewed** | `YYYY-MM-DD` (Update Quarterly) |
| **Core Objective** | Systematically convert high-intent first-, second-, and third-party buying signals into enriched, suppression-checked, hyper-relevant multi-channel outbound and ABX plays without spamming buyers. |

---

## 1. Purpose & Core Principle

Spray-and-pray outbound destroys domain reputation and brand equity. Signal-based GTM flips outbound from volume-driven to **timing- and relevance-driven**: we only initiate outbound when an ICP account exhibits a verifiable buying trigger, and every touch references the underlying business context without sounding creepy ("I saw you visited our pricing page at 2:14 PM").

---

## 2. Signal-to-Outbound System Architecture

```mermaid
flowchart LR
    subgraph SIG["1. Signal Ingestion"]
        S1["1P Web & Product\n(Pricing, Docs, PQL)"]
        S2["2P Ecosystem\n(G2, LinkedIn Eng, Events)"]
        S3["3P Account Triggers\n(Hiring, Job Change, Funding)"]
    end

    SIG --> FILT["2. ICP Fit &\nSuppression Gate"]
    FILT -- "Suppressed / Non-ICP" --> DROP["Archive & Log\n(No Outbound)"]
    FILT -- "Eligible ICP" --> ENR["3. Waterfall Enrichment\n& Committee Mapping"]
    ENR --> TIER{"4. Signal Tier &\nConfidence Score"}

    TIER -- "Tier 1: High-Intent\n(1:1 Human + AI)" --> T1["AE/SDR Custom Play\n(< 2h Slack Alert + ABX)"]
    TIER -- "Tier 2: Medium-Intent\n(1:Few Modular)" --> T2["QA-Checked Signal Sequence\n(Email + LinkedIn + Paid)"]
    TIER -- "Tier 3: Weak / Single\n(Nurture Only)" --> T3["Paid Retargeting Pool\n(No Cold Outbound)"]

    T1 --> FB["5. Attribution &\nWeekly Feedback Loop"]
    T2 --> FB
    T3 --> FB
```

---

## 3. Signal Taxonomy, Priority & Action Matrix

| Signal Tier | Signal Source | Specific Trigger Event | Required Signal Stacking | Play Type | Response SLA |
| :---: | :--- | :--- | :--- | :--- | :---: |
| **Tier 1 (Hot)** | **1P Product (PLG)** | Workspace hits paywall, adds 5+ users, or enables SSO/Admin trial | ICP Account match only | AE + SDR 1:1 Consultative Outreach | **< 2 hours** |
| **Tier 1 (Hot)** | **1P High-Intent Web** | Known ICP account views Pricing + Security/Integration pages (2+ visits in 7d) | Must match ICP Tier 1–2 | Account-level Executive/SDR Multi-Thread + Paid Air Cover | **< 4 hours** |
| **Tier 1 (Hot)** | **Champion Job Change** | Former power user / champion joins a new ICP target account | Verified title >= Manager | Warm 1:1 Alumni Play (AE/Exec + Gift/Note) | **< 24 hours** |
| **Tier 2 (Warm)** | **3P Intent / Review** | G2 category comparison + competitor evaluation surge | Stack with ICP Fit + 1 other signal (or Tier-1 TAL) | 1:Few Comparison / Proof-Point Play + LinkedIn Retargeting | **< 24 hours** |
| **Tier 2 (Warm)** | **Hiring / Tech Change** | Account hires target leadership role (e.g., VP RevOps) OR installs/drops key integration tech | ICP Tier 1–2 + relevant persona verified | Modular 1:Few Role-Transition Play (30/60/90 value asset) | **< 48 hours** |
| **Tier 2 (Warm)** | **2P Dark Social** | Target persona comments on exec LinkedIn post or attends live webinar | Verified ICP title | Social-first DM -> Soft Value Asset -> Email | **< 24 hours** |
| **Tier 3 (Early)** | **Single Weak Signal** | Anonymous single blog visit, single ad click, or generic funding press release | Standalone | **Do NOT enroll in outbound.** Add to Paid Demand Creation / Retargeting audience only. | Automated |

---

## 4. Mandatory Suppression & Governance Rules

Before **any** contact is enriched or enrolled in a sequence, the workflow engine (Clay / RevOps automation / CRM) MUST pass all 8 suppression gates:

- [ ] **Active Customer Suppression:** Account `Type != Customer` (unless explicitly routed to Expansion/CS play).
- [ ] **Open Opportunity Suppression:** Account has **zero** open opportunities in Stage 1+ (route signal directly to the owning AE via Slack instead of SDR outbound).
- [ ] **Closed-Lost Cooldown:** Account was not marked `Closed-Lost` within the last **90 days** (unless the trigger is a new Economic Buyer or Champion Job Change).
- [ ] **Active Sequence Lock:** Contact is not currently enrolled in another outbound sequence (max 1 active sequence per contact).
- [ ] **Account Concurrency Cap:** Maximum **3 contacts per account** actively sequenced simultaneously (prevents carpeting an org with identical emails).
- [ ] **Recent Contact Cooldown:** Contact has not completed a sequence or replied `Not Interested` within the last **60 days**.
- [ ] **Global Opt-Out & Compliance:** Contact is not on Do-Not-Contact (DNC), unsubscribed, or bounced; GDPR/region rules applied for EU/UK domains.
- [ ] **Anti-ICP & Competitor Blocklist:** Domain does not match competitor list, agencies/students, or disqualifying firmographics ([Template 01](../06-templates/01-icp-and-buying-committee-canvas.md)).

---

## 5. Step-by-Step Operational Execution

### Step 1: Signal Ingestion & Normalization (`T+0`)
**Owner:** GTM Engineer / RevOps

1. Ingest signals via webhooks/API into the orchestration layer (e.g., Clay, Cargo, or CRM Data Warehouse).
2. Normalize every event to a canonical `Account Domain` and stamp: `signal_type`, `signal_source`, `signal_timestamp`, `signal_metadata` (e.g., job posting title, G2 category, pages visited), and `signal_expiry` (most signals decay after 14–30 days).
3. Deduplicate repeated signals from the same account within a 7-day rolling window to prevent alert fatigue.

### Step 2: Account Matching, ICP Scoring & Suppression (`T+5 min`)
**Owner:** Automated Workflow (Audited Weekly by RevOps)

1. Match `Account Domain` against CRM Accounts (Lead-to-Account matching).
2. Run ICP Fit check (Employee band, Industry, Geography, Technographics, Target Account List tier).
3. Run all 8 Suppression Gates (Section 4). Log suppressed records with exact `suppression_reason` for weekly audit.

### Step 3: Buying Committee Selection & Enrichment Waterfall (`T+15 min`)
**Owner:** Automated Waterfall (Clay / Apollo / ZoomInfo / Prospeo / LinkedIn)

1. Identify **2–3 relevant personas** per triggered account (never just one contact):
   - 1 **Champion / Functional Lead** (feels the operational pain daily).
   - 1 **Technical Evaluator or Economic Buyer** (owns budget or architecture).
2. Run **Waterfall Contact Enrichment** (minimum 3 providers) for work email + direct dial + LinkedIn URL.
3. **Mandatory Email Verification Gate:** Run ZeroBounce / NeverBounce / MillionVerifier. Only `Valid` (non-catch-all, or catch-all verified via bounce-safe verifier) emails may enter email sequences. Invalid/risky emails are routed to **LinkedIn + Phone only**.

### Step 4: Context Synthesis & AI Personalization QA Gate (`T+30 min` to `T+4h`)
**Owner:** GTM Engineer (Prompt Architecture) + SDR / ABX Lead (Human QA)

When using LLMs to draft signal-aware opening lines or account research snippets:
1. **Never Reference Surveillance Directly:**
   - *Bad:* "I saw someone from Acme visited our pricing page 3 times yesterday."
   - *Good:* "Teams scaling their SOC 2 prep ahead of enterprise deals usually hit a wall when pricing out automated evidence collection vs. manual audits..."
2. **Enforce Strict AI QA Guardrails:**
   - Reject outputs containing banned AI clichés (`"I hope this finds you well"`, `"In today's fast-paced world"`, `"delve"`, `"game-changer"`, `"synergy"`).
   - Verify factual grounding: every referenced company fact (job posting, tech tool, news) must come directly from a verified enrichment field, never LLM hallucination.
   - **Human-in-the-Loop Spot Check:** For any new signal play, SDR Manager + ABX Lead must manually review and approve **100% of the first 25 generated drafts** before switching to automated enrollment (and audit a 10% random sample weekly thereafter).

### Step 5: Multi-Channel Orchestration & Routing (`T+1h` to `T+24h`)
**Owner:** SDR / AE + Paid Media Lead

1. **CRM & Slack Dispatch:**
   - Route to existing Account Owner (if Named/ABM) or Territory SDR per [SOP 05](./05-lead-routing-and-speed-to-lead-sop.md).
   - Post Tier-1 signals in `#abx-account-signals` with: Account Name, Signal Context, Buying Committee Contacts, Suggested Angle, and CRM Link.
2. **Synchronized Paid Air Cover:** Automatically push triggered accounts into a dynamic `Active-Signal-Retargeting` audience on LinkedIn/Meta/Programmatic for 30 days so buyers see social proof while SDRs reach out.
3. **Multi-Channel Cadence Blueprint (14-Day Sprint):**
   - **Day 1:** Value-first Email #1 (problem + peer proof, <90 words, soft CTA) + LinkedIn Profile View.
   - **Day 2:** Cold Call #1 + LinkedIn Connection Request (blank or ultra-short peer note).
   - **Day 4:** Email #2 (reply-thread with 1 relevant asset, benchmark, or short Loom/case study).
   - **Day 7:** Cold Call #2 + LinkedIn Voice Note / DM (if connected).
   - **Day 10:** Email #3 (different angle / micro-case study addressing a secondary objection).
   - **Day 14:** Clean breakup email leaving a useful resource (zero passive-aggressive guilt trips).

---

## 6. Deliverability Guardrails & Kill Switches

| Guardrail Metric | Healthy Target | Warning Threshold | Immediate Kill Switch Action |
| :--- | :---: | :---: | :--- |
| **Hard Bounce Rate** | `< 1.5%` | `2.0% – 3.0%` | **> 3.0%:** Immediately pause sequence; audit email verification step. |
| **Spam Complaint Rate** | `< 0.08%` | `0.10%` | **> 0.15%:** Halt domain sending; audit suppression & copy relevance. |
| **Positive Reply Rate (Signal Play)** | `>= 3.0%` | `1.5% – 2.9%` | **< 1.0% after 200 contacts:** Kill or rewrite play; signal lacks true intent. |
| **Daily Sends per Inbox** | `25 – 40/day` | `50/day` | Never exceed 50 cold emails/inbox/day; isolate outbound on secondary domains. |

---

## 7. Weekly Feedback Loop & Play Optimization

Every Wednesday during the Bi-Weekly Creative & ABX Sprint (and weekly SDR huddle):

- [ ] Review performance **by Signal Type** (Emails Sent, Positive Reply Rate, Meetings Booked, SQOs Created, Pipeline $).
- [ ] Tag every reply in CRM/SEP with structured disposition: `Positive / Meeting`, `Referral`, `Timing / Not Now`, `Wrong Persona`, `Already Solved / Competitor`, `Unsubscribe`.
- [ ] Feed top 3 buyer objections back to Paid Media and PMM to update ad hooks and landing page copy.
- [ ] Retire any signal play that fails to produce >= 1.5% meeting conversion after 250 enriched accounts (unless Tier-1 Enterprise ACV > `$150K`, evaluated on engagement/pipeline).
- [ ] Audit 10 suppressed leads and 10 enrolled leads to confirm zero false-positive enrollments of customers or open opportunities.

---

## Related Playbooks

- [Signal-Based GTM & ABX](../03-core-methodologies/02-signal-based-gtm-and-abx.md)
- [AI-Native Outbound & RevOps](../03-core-methodologies/05-ai-native-outbound-and-revops.md)
- [Enterprise ABM & Sales-Led Motion](../02-gtm-motions/01-enterprise-abm-sales-led.md)
- [PLG & Product-Led Sales](../02-gtm-motions/02-plg-and-product-led-sales.md)
- [SOP 05: Lead Routing & Speed-to-Lead](./05-lead-routing-and-speed-to-lead-sop.md)
- [Template 03: ABX Account Play Brief](../06-templates/03-abx-account-play-brief.md)
- [Template 01: ICP & Buying Committee Canvas](../06-templates/01-icp-and-buying-committee-canvas.md)
