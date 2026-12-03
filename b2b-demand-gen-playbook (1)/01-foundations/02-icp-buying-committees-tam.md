# ICP, Buying Committees & TAM Architecture

> **Applies to:** All B2B GTM Motions | **Primary Owner:** VP Marketing, VP Sales & Head of RevOps | **Review Cadence:** Bi-Annually (or after major product/segment shifts)

---

## 1. Why Most ICPs Are Useless

"Mid-market B2B SaaS companies with 100–1,000 employees in North America" is **not an ICP**—it is a demographic filter. It tells marketing nothing about *who feels acute pain*, *what triggers a buying cycle*, *who kills deals in procurement*, or *which accounts churn in month 9*.

An operational ICP must be built from **closed-won + high-NRR cohort analysis** (not executive wishlists) and decomposed into four actionable layers:
1. **Tiered Account Qualification (Firmographic + Technographic + Operational)**
2. **Anti-ICP (Explicit Exclusion Criteria)**
3. **Buying Committee Architecture**
4. **TAM / SAM / Targetable Account Universe Sizing**

---

## 2. Empirical ICP Discovery Protocol

Before updating ICP documentation, run a quantitative + qualitative audit across the last **12–18 months of CRM & CS data**:

1. **Segment Closed-Won Cohorts by Retention & Expansion:**
   - Do not optimize ICP purely for *easiest to close*. Optimize for **high Win Rate × fast Sales Cycle × high ACV × Net Revenue Retention (NRR > 110%) × low support burden**.
2. **Calculate Cohort Efficiency Ratios:**
   - Compare segments on: `Win Rate`, `Median Sales Cycle`, `Average ACV`, `12-Month Gross Retention`, `LTV:CAC`, and `Implementation Time-to-Value`.
3. **Run 15–20 Structured Win/Loss & Champion Interviews:**
   - Ask: *"What happened in the 30 days before you started looking?"*, *"Who first raised the issue internally?"*, *"Who pushed back during evaluation?"*, *"What nearly killed the deal?"*
4. **Identify Leading Operational Proxies:**
   - Find observable external signals that correlate with your best cohorts (e.g., "hiring RevOps analysts," "migrating from Salesforce Classic," "operating >3 regional warehouses," "SOC 2 Type II certified," "running Snowflake + dbt").

---

## 3. Tiered ICP Model

Never allocate equal paid media, SDR time, or executive attention across your entire addressable market. Stratify accounts into explicit tiers:

| Tier | Definition | % of TAM | Win Rate / NRR Profile | Demand & Sales Treatment |
| :--- | :--- | :--- | :--- | :--- |
| **Tier 1 (Bullseye / Strategic)** | Hits 100% of firmographic, technographic, and pain-proxy criteria; highest ACV & expansion potential | Top 5–15% | 2–3× avg win rate; NRR > 120% | 1:1 / 1:Few ABX, dedicated AE+SDR pods, custom research, direct mail, exec dinners, matched-audience ads |
| **Tier 2 (Core ICP)** | Strong fit on core criteria; standard ACV and repeatable use case | Next 25–40% | At or above benchmark win rate; NRR 100–115% | 1:Many programmatic ABX, signal-triggered outbound, paid social/search, webinars, automated nurture |
| **Tier 3 (Opportunistic / Self-Serve)** | Lower ACV or partial fit; profitable only if CAC is low | Remaining 45–70% | Lower ACV or higher churn if sales-assisted | Self-serve / PLG, organic content, automated inbound; **zero outbound SDR spend** |
| **Anti-ICP (Disqualified)** | Structurally unable to succeed, toxic churn, or excessive custom dev/support cost | Excluded | High churn / negative margin | Hard-excluded from paid targeting, auto-routed to polite self-serve or disqualification |

### Defining the Anti-ICP (Mandatory)
Every high-performing demand team documents an explicit **Anti-ICP** and encodes it as **negative targeting lists** in LinkedIn/Meta/Google and **suppression rules** in enrichment/outbound tools. Examples:
- Missing required prerequisite tech stack (e.g., no cloud data warehouse for a warehouse-native product).
- Regulatory/compliance blockers you cannot meet within 12 months (e.g., FedRAMP High, HIPAA BAA).
- Structural unit-economics mismatch (e.g., agency resellers on single-seat pricing, sub-threshold transaction volume).

---

## 4. Buying Committee Architecture

In B2B deals above \$25k ACV, you rarely sell to a single buyer—Gartner and Forrester consistently observe **6 to 11+ stakeholders** involved in enterprise evaluations. Marketing to only the End User generates enthusiasm without budget; marketing only to the C-Suite generates ignored messages without internal pull.

```mermaid
flowchart TD
    EB["Economic Buyer\n(CRO / CFO / VP)\nOwns budget & ROI sign-off"]
    CH["Internal Champion\n(Director / Sr. Manager)\nFeels acute pain & drives deal"]
    TE["Technical Evaluator\n(Architect / RevOps / SecOps)\nValidates integration & risk"]
    EU["End Users\n(Practitioners / ICs)\nCare about daily workflow UX"]
    BL["Blocker / Skeptic\n(Procurement / Legal / Legacy Owner)\nProtects status quo or margin"]

    CH -->|"Builds business case for"| EB
    EU -->|"Creates bottom-up pull for"| CH
    TE -->|"Can veto or approve for"| EB
    BL -->|"Delays or kills unless preempted"| EB
```

### Role-Specific Demand Strategy

| Committee Role | Primary Motivation | Primary Fear / Objection | High-Converting Content & Proof | Optimal Channels |
| :--- | :--- | :--- | :--- | :--- |
| **Internal Champion** | Career upside, solving daily operational bottleneck, looking smart internally | Betting reputation on a vendor that fails to deploy | Playbooks, ROI/business-case templates they can forward internally, peer case studies | Organic social, communities, podcasts, webinars, newsletters, BOFU SEO |
| **Economic Buyer** | Revenue growth, cost consolidation, risk mitigation, predictable payback | Shelfware, hidden implementation costs, missed quarterly targets | Executive benchmarks, CFO-grade TCO/payback models, short customer outcome briefs | Thought Leader Ads, executive dinners/briefings, analyst reports, peer referrals |
| **Technical Evaluator** | Clean architecture, security compliance, low maintenance overhead | Brittle APIs, data leaks, messy migrations, angry internal tickets | Architecture diagrams, open API docs, interactive sandboxes, Trust Center / SOC 2 | Documentation/SEO, GitHub/developer communities, technical teardowns |
| **End Users** | Faster workflows, less manual drudgery, skill elevation | Steep learning curve, micromanagement, tool sprawl | Interactive product tours, templates, short workflow videos, free tools | YouTube, LinkedIn/X feeds, free PLG tier, practitioner Slack/Discord groups |
| **Blocker / Procurement** | Compliance, contract protection, vendor consolidation, price discipline | Unbudgeted spend, security liability, auto-renewal traps | Transparent security posture, consolidation math, mutual action plans | Sales enablement one-pagers delivered via Champion |

---

## 5. TAM / SAM / Targetable Universe Engineering

Do not use top-down analyst TAM slides ("\$40B global software market") for demand planning. Build a **bottom-up, named-account TAM** inside your CRM or data warehouse:

$$\text{Bottom-Up TAM} = \sum (\text{Verified ICP Accounts per Segment} \times \text{Segment Avg. ACV})$$

### Operational Account Universe Metrics
1. **Total Named ICP Accounts:** Exact count of companies matching Tier 1 + Tier 2 criteria pulled from multi-vendor enrichment (e.g., Apollo, Clay, ZoomInfo, Crunchbase, LinkedIn Sales Navigator, BuiltWith/HG Insights).
2. **Serviceable Addressable Accounts (SAM):** Subset reachable via your active geographies, languages, and compliance certifications.
3. **Active In-Market Pool (Quarterly):** Estimated `5–10%` of SAM entering a buying window in any given quarter—plus accounts exhibiting verified 1st/2nd/3rd-party intent signals.
4. **TAM Penetration & Saturation Ratio:**
   - `Reached Accounts / Total Named ICP Accounts` (via paid + outbound + organic).
   - **Rule of Thumb:** If your Tier 1 + Tier 2 TAM is `< 5,000 accounts`, avoid broad non-ICP search/social scaling; focus on high-precision account saturation, multithreading, and frequency management. If your TAM is `> 50,000 accounts`, invest in scalable category/SEO/PLG/algorithmic paid media engines.

---

## 6. Governance & Operational Sync

An ICP document sitting in Notion changes nothing. Operationalize it across the GTM stack:
- **CRM (`Account` Object):** Mandatory `ICP_Tier__c` (`Tier 1`, `Tier 2`, `Tier 3`, `Anti-ICP`) auto-populated via enrichment waterfall and locked by RevOps.
- **Ad Platforms:** Sync Tier 1 and Tier 2 account lists dynamically as Matched Audiences; upload Anti-ICP and Current Customers as global exclusion lists (unless running expansion plays).
- **Attribution & Pipeline Reporting:** Filter every pipeline and CAC dashboard by `ICP_Tier__c` so non-ICP leads never inflate marketing performance.
- **Quarterly Drift Audit:** Every quarter, compare Closed-Won and Closed-Lost deals against ICP tiers. If Tier 3 accounts are suddenly closing at high NRR, investigate an emerging new segment.

---

## 7. Common Failure Modes & Anti-Patterns

- **Averaging Divergent Segments:** Blending SMB (\$8k ACV) and Enterprise (\$200k ACV) into one "average ICP" produces messaging that resonates with neither.
- **Ignoring the Buying Committee in Paid Media:** Running LinkedIn ads exclusively to VP/C-Suite (high CPMs, low engagement) while ignoring the Directors/Managers who actually initiate evaluations and search for vendors.
- **Static Annual TAM Lists:** In fast-moving markets, 20–30% of contact data decays annually and company technographics shift quarterly. Treat TAM enrichment as a continuous pipeline, not a one-time CSV upload.

---

## Related Playbooks & Templates

- [Demand Creation vs. Demand Capture](01-demand-creation-vs-capture.md)
- [Messaging, Positioning & Category Design](03-messaging-category-design.md)
- [Signal-Based GTM & Modern ABX](../03-core-methodologies/02-signal-based-gtm-and-abx.md)
- [AI-Native Outbound & RevOps Automation](../03-core-methodologies/05-ai-native-outbound-and-revops.md)
- [ICP & Buying Committee Canvas Template](../06-templates/01-icp-and-buying-committee-canvas.md)
