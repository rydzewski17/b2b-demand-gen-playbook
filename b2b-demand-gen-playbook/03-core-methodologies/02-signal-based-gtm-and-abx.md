# Signal-Based GTM, Intent Orchestration & Modern ABX

> **Applies to:** Enterprise ABM, Mid-Market Sales-Led, Hybrid PLG/PLS | **Primary Owner:** Head of Demand Generation & RevOps Lead | **Review Cadence:** Monthly (Signal Thresholds) / Quarterly (Account Tiers & Plays)

---

## 1. From Static Lists & MQL Scoring to Signal-Based ABX

Legacy B2B marketing operated on two broken abstractions:
1. **Individual MQL Lead Scoring:** Assigning arbitrary points to a single person (e.g., email open +5, webinar registration +25, eBook download +50 = MQL) ignores the reality that modern B2B purchases involve **6 to 11 stakeholders** across technical, economic, and security functions. One junior analyst downloading three PDFs does not equal an in-market buying committee.
2. **Static Target Account Lists (TALs):** Locking 500 accounts into a spreadsheet every January and blasting them equally for 12 months wastes 80%+ of ad spend and SDR capacity on the ~95% of accounts that are **not currently in-market**.

**Modern Signal-Based ABX (Account-Based Experience)** replaces static list blasting and single-lead MQLs with dynamic orchestration: continuously ingesting 1st-, 2nd-, and 3rd-party buying signals, resolving them to **ICP accounts and buying-committee personas**, applying mathematical **stacking and time-decay**, and triggering coordinated sales + marketing plays *only* when an account crosses an actionable intent threshold.

---

## 2. The 3-Tier Signal Taxonomy

Not all signals are created equal. Treating a noisy 3rd-party publisher topic surge the same as a pricing-page visit from a former champion destroys sales trust in marketing within 30 days. Classify every signal into three fidelity tiers:

| Tier | Signal Category | Concrete Examples | Signal Fidelity | Primary Actionability |
| :--- | :--- | :--- | :--- | :--- |
| **1st-Party** (Owned Data) | **Product / PLG Usage** | Free workspace hits seat/API ceiling, user invites 3+ teammates from same domain, views billing/upgrade or SSO/SAML settings. | **Very High** | Immediate PLS / AE outreach with usage-contextualized value play. |
| **1st-Party** (Owned Data) | **High-Intent Web Behavior** | De-anonymized ICP account logs 3+ sessions in 7 days across `/pricing`, `/security`, `/integrations`, `/docs`, or competitor comparison pages. | **High** | Add to 1:Few paid retargeting + trigger buying-committee outbound if stacked with ICP fit. |
| **1st-Party** (Owned Data) | **CRM & Historical Intelligence** | Closed-Lost opportunity hits 90 days before competitor renewal date; past champion or power user changes jobs to a Tier 1/2 ICP account. | **Very High** | Automated warm-entry AE play referencing prior context. |
| **1st-Party** (Owned Data) | **Direct Engagement** | Completes interactive product tour (>60% steps), attends executive roundtable, replies to newsletter, participates as podcast guest. | **High** | Context-specific AE/exec follow-up; never generic automated cadence. |
| **2nd-Party** (Ecosystem) | **Review & Comparison Platforms** | G2 / TrustRadius / Gartner Peer Insights activity: account viewing your profile, category page, or head-to-head comparison with a rival. | **Medium–High** | Trigger competitive air-cover ads + research-led outbound to relevant persona. |
| **2nd-Party** (Ecosystem) | **Partner & Marketplace** | App install or listing view on AWS/Snowflake/Salesforce/HubSpot marketplace; agency or SI partner flags active RFP/scoping. | **High** | Co-sell warm intro via Partner Manager + joint solution brief. |
| **2nd-Party** (Ecosystem) | **Community & Developer** | GitHub repo stars/forks from corporate email, technical questions asked in your Slack/Discord or vertical peer communities. | **Medium–High** | Technical SME/DevRel engagement first; commercial outreach only on expansion signals. |
| **3rd-Party** (External Market) | **Executive & Org Changes** | New VP/C-level hire in buyer department (first 90-day mandate window); promotion of internal champion; rapid headcount growth in buyer team. | **Medium (Strong Trigger)** | 90-day strategic diagnostic play + LinkedIn Thought Leader Ad warming. |
| **3rd-Party** (External Market) | **Technographic & Hiring** | Installs complementary tool (e.g., Snowflake/HubSpot), removes competitor tag, or posts 3+ job descriptions mentioning a pain point or rival stack. | **Medium** | Hyper-relevant workflow outbound citing tech/hiring context (without being creepy). |
| **3rd-Party** (External Market) | **Financial & Strategic Events** | Series B–D funding round, M&A announcement, IPO filing, earnings call transcript mentions efficiency/compliance mandate. | **Low–Medium** | Account tier promotion + strategic narrative outreach tied to stated mandate. |
| **3rd-Party** (External Market) | **Bidstream / Publisher Topic Intent** | Bombora, 6sense, or Demandbase topic surge across publisher networks. | **Low (Standalone)** | **Corroboration & ad targeting ONLY.** Never trigger cold SDR outreach from a lone 3rd-party topic surge. |

---

## 3. Signal Stacking, Weighting & Decay Curves

### Why Isolated Signals Fail

An isolated 3rd-party topic surge or a single blog visit typically yields **<1% to 2%** meeting conversion and generates severe sales fatigue. **Signal Stacking** requires *convergence* across multiple independent signal dimensions within a bounded time window before mobilizing expensive human sales capacity.

**Example High-Precision Signal Stack (18–30% Meeting Conversion):**
> `ICP Tier 1/2 Fit` + `Complementary Tech Stack (3rd-Party)` + `New VP Hire in Past 60 Days (3rd-Party)` + `2+ Buying-Committee Members Visit /pricing or /docs Within 14 Days (1st-Party)` -> **Triggers Tier 1 Swarm Play**.

### Signal Weighting & Exponential Decay Architecture

Signals lose predictive value rapidly. A pricing-page visit from 48 hours ago indicates active evaluation; the same visit from 45 days ago is stale noise. Implement a **half-life decay model** in your warehouse/CDP or RevOps scoring engine so account scores automatically cool down unless reinforced:

$$\text{Effective Signal Score}(t) = W_0 \times \left(\frac{1}{2}\right)^{\frac{t}{H}}$$

Where $W_0$ is the base signal weight, $t$ is elapsed days since the event, and $H$ is the signal's half-life in days.

| Signal Event | Base Weight ($W_0$) | Half-Life ($H$) | Cap / Frequency Guardrail |
| :--- | :---: | :---: | :--- |
| Declared Intent (Demo / Contact / Pricing Form) | **Auto-Bypass (Instant Route)** | N/A | Immediate <5 min SLA regardless of score |
| Past Champion Joins Target ICP Account | **+45 pts** | 45 days | 1x per contact move |
| PQL Activation / Paywall / Admin Invite | **+40 pts** | 10 days | Max +60 pts/account per 14 days |
| High-Intent Web Burst (`/pricing`, `/security`, `/vs-*`) | **+25 pts** | 4 days | Max 1x per unique persona per 7 days |
| G2 Competitor Comparison View | **+20 pts** | 10 days | Max 1x per 14 days |
| New VP / C-Suite Buyer Hire | **+20 pts** | 60 days | Valid during Days 1–120 in role |
| Hiring Surge / Job Description Keyword Match | **+15 pts** | 30 days | Max +25 pts/account |
| Paid Ad High-Intent Engagement (Doc Ad / Video 75%+) | **+10 pts** | 14 days | Max +20 pts/account |
| 3rd-Party Topic Intent Surge (Bombora/6sense) | **+10 pts** | 14 days | Capped at 15% of total activation threshold |

**Activation Threshold Example (Account-Level MQA = 70 Points + >=2 Distinct Signals):**
Notice that **no single 3rd-party signal—and no combination of solely 3rd-party intent surges—can cross 70 points** without either a strong 1st-party/2nd-party signal or a verified strategic trigger (e.g., Champion Job Change + Hiring Surge + Web Activity).

### Signal Orchestration Architecture

```mermaid
flowchart LR
    subgraph S1["1st-Party Signals"]
        A1["Product Telemetry\n(Segment / Warehouse)"]
        A2["Web Intent\n(Pricing / Docs / Security)"]
        A3["CRM History\n(Closed-Lost / Champions)"]
    end

    subgraph S2["2nd & 3rd-Party Signals"]
        B1["G2 / Marketplace\n& Community"]
        B2["Clay / Enrichers\n(Hiring / Tech / Funding)"]
        B3["Publisher Intent\n(Corroboration Only)"]
    end

    S1 --> C["Identity Resolution\n(Domain + Persona Matching)"]
    S2 --> C
    C --> D["ICP Filter & Tier Check\n(Firmographic + Technographic)"]
    D --> E["Signal Stacking &\nHalf-Life Decay Engine"]
    E --> F{"Score >= Threshold\nAND >=2 Signal Types?"}
    F -- "No (25-69 pts)" --> G["Marketing Air-Cover Only\n(LinkedIn Matched Audience +\nZero-Click Education)"]
    F -- "Yes (>=70 pts)" --> H["Buying-Group Assembly\n(Enrich 4-6 Committee Roles)"]
    H --> I["Orchestrated ABX Play\n(Slack Alert + CRM Task +\n1:Few Ads + Multi-Thread Outbound)"]
```

---

## 4. Buying-Group Orchestration vs. MQL Lead Scoring

Closing mid-market and enterprise deals requires engaging the entire **Buying Committee**, not chasing whoever happened to click an ad. When an account crosses the MQA threshold, RevOps automatically maps and enriches contacts across the core buying-group roles defined in [ICP, Buying Committees & TAM](../01-foundations/02-icp-buying-committees-tam.md):

| Buying-Group Role | Primary Motivation | Content / Ad Air-Cover Angle | Sales Outbound Angle |
| :--- | :--- | :--- | :--- |
| **Champion / Functional Leader** (e.g., VP/Director) | Solving team bottleneck, career visibility, hitting quarterly KPI | Operational playbooks, peer case teardowns, ROI benchmarks | Pain-specific workflow teardown + peer benchmark comparison |
| **Economic Buyer** (e.g., CFO, CRO, CIO, CEO) | Revenue impact, payback period (<12 mo), risk reduction, consolidation | Executive summaries, TCO/consolidation math, analyst validation | Strategic business case tied to board/earnings priorities |
| **Technical Evaluator** (e.g., Architect, RevOps, Staff Eng) | Integration cleanliness, latency, reliability, zero maintenance burden | Ungated API docs, architecture diagrams, interactive sandbox | Direct technical walkthrough with Solutions Engineer (no fluff) |
| **Blocker / Gatekeeper** (e.g., InfoSec, Legal, Procurement) | Compliance (SOC2/ISO/GDPR), data residency, predictable terms | Ungated Trust Center, security architecture brief, transparent pricing | Proactive security packet delivery before procurement asks |

### Buying-Group Qualification Criteria (MQA)

Promote an account from *Warming* to *Active Sales-Marketing Swarm* when it satisfies **both**:
1. **Fit:** Confirmed Tier 1, 2, or 3 ICP account (never waste ABX plays on non-ICP domains).
2. **Stacked Engagement / Coverage:** Account decay-adjusted score >=70 **AND** either (a) >=2 distinct buying-committee personas showing 1st/2nd-party engagement within 30 days, OR (b) 1 high-fidelity trigger (Champion Job Change, PQL ceiling, Closed-Lost renewal window) paired with 1 corroborating signal.

---

## 5. Dynamic Account Tiering (1:1 / 1:Few / 1:Many)

Account tiers should **not** be static annual assignments. Use a **Dynamic Tiering Model** where accounts move *up* into higher-touch tiers as stacked signals spike and automatically demote back to low-cost air-cover after **60 days of zero engagement or active disqualification**.

| Dimension | Tier 1 — 1:1 Strategic ABX | Tier 2 — 1:Few Cluster ABX | Tier 3 — 1:Many Programmatic Signal |
| :--- | :--- | :--- | :--- |
| **Target ACV Range** | $150K – $1M+ | $40K – $150K | $15K – $40K |
| **Active Account Volume** | 10 – 30 accounts (3–5 per Enterprise AE) | 50 – 250 accounts (grouped by 3–5 verticals or use-case clusters) | 500 – 5,000 accounts (dynamic signal-triggered cohort) |
| **Budget Allocation (% of ABX Spend)** | 35% – 45% | 35% – 40% | 15% – 25% |
| **Marketing Asset Customization** | Bespoke account microsite, custom ROI/architecture dossier, executive direct mail, tailored 1:1 event/dinner invite | Cluster-specific landing pages, vertical benchmark reports, industry-specific LinkedIn Thought Leader & Document Ads | Modular dynamic landing pages, automated signal-triggered paid retargeting, templated use-case playbooks |
| **Sales Engagement Motion** | AE + SE + Executive Sponsor co-authored account plan; manual multi-threading across 5–8 stakeholders | AE/SDR pod running 3-persona trigger-contextualized multi-channel plays (LinkedIn + Email + Phone) | AI-assisted signal-triggered outbound sequences (see [AI-Native Outbound](./05-ai-native-outbound-and-revops.md)) |
| **Promotion Rule (Move Up)** | Enterprise TAM account hits >=70 stacked score OR exec intro secured | Tier 3 account with $40K+ ACV potential hits >=70 stacked score | Any ICP account enters active signal window (>=25 pts) |
| **Demotion / Cool-Down Rule** | No buying-committee reply or 1st-party activity after 60-day play -> demote to Tier 2/3 air-cover for 90 days | 45 days post-play with zero engagement -> remove from active outbound, keep in low-CPM brand nurture | Score decays below 20 pts -> pause paid capture retargeting automatically |

---

## 6. Sales-Marketing Trigger Plays

Every trigger play requires a strict **Trigger Definition**, **SLA**, **Marketing Air-Cover Action**, and **Sales Execution Action** (for step-by-step operational plumbing, see [Signal-to-Outbound Workflow SOP](../05-sops/03-signal-to-outbound-workflow-sop.md)).

### Play 1: Champion Job Change ("Warm Entry")
- **Trigger:** Former customer champion, power user, or closed-won buyer changes LinkedIn role to an ICP Tier 1/2 account (tracked via UserGems, Champify, or Clay).
- **Timing & SLA:** Enrich within 24 hours; **wait until Days 20–45 in new role** before commercial outreach (Day 1 outreach fails because they don't even have laptop access yet).
- **Marketing Air-Cover:** Auto-add new account's buying committee to LinkedIn matched audience running customer proof and Thought Leader Ads.
- **Sales Action:** Previous AE or CSM sends genuine congrats note on Day 5 (no pitch); on Day 30, sends a 90-day playbook relevant to their new org's tech stack + offer of a complimentary baseline audit.

### Play 2: High-Intent Web Surge (Pricing / Security / Docs)
- **Trigger:** De-anonymized Tier 1/2 ICP account logs >=3 high-intent pageviews (`/pricing`, `/security`, `/vs-competitor`, `/docs`) across >=2 sessions within 7 days.
- **Timing & SLA:** Slack alert to account owner within **2 hours**; sequence launch within **24 hours**.
- **Marketing Air-Cover:** Shift account into *Bottom-Funnel Capture* ad group (ROI proof, interactive product tour, G2 rating social proof).
- **Sales Action:** **Never say *"I saw someone at your company on our pricing page."*** Instead, multi-thread 3 buying-committee personas with an insight-led message anchored to the inferred problem (e.g., if they viewed `/vs-competitor`, share an objective migration guide or benchmark teardown).

### Play 3: Closed-Lost Competitor Renewal Window
- **Trigger:** Previous Stage 2+ Closed-Lost opportunity (lost to a named competitor or "Timing/Budget") reaches **120 days prior** to estimated annual contract renewal.
- **Timing & SLA:** Automated CRM task + Slack brief 120 days out.
- **Marketing Air-Cover:** Serve targeted comparison proof, newly shipped features that address the exact recorded `Closed-Lost Reason`, and updated customer case studies to the account's buying committee.
- **Sales Action:** AE reviews original call recordings/notes, sends a personalized 60-second video/email highlighting the exact gap that blocked the deal last year and how it is now resolved.

### Play 4: Product Usage Ceiling / PLS Escalation
- **Trigger:** Free/self-serve workspace hits >=80% of tier limit, adds >=3 users from an ICP corporate domain, or an admin clicks locked enterprise features (SSO, audit logs, RBAC).
- **Timing & SLA:** **<4 business hours** for active paywall/enterprise-feature click.
- **Marketing Air-Cover:** Suppress generic TOFU ads; serve enterprise security, deployment speed, and multi-team rollout proof to the account's VP/Economic Buyer.
- **Sales Action:** Consultative outreach offering a technical workspace optimization session (not a hard license pitch) while simultaneously warming the Economic Buyer with internal adoption telemetry (*"4 engineers on your team built 12 workflows this month"*).

### Play 5: New Executive 90-Day Diagnostic
- **Trigger:** Target ICP account hires a new VP or C-level leader in your buyer function (CRO, CISO, VP Data, VP Eng).
- **Timing & SLA:** Enroll in Marketing Air-Cover immediately; Sales outreach between **Days 30 and 75**.
- **Marketing Air-Cover:** Serve executive thought leadership + peer benchmark data (the exact framing a new exec needs for their first board deck).
- **Sales Action:** Offer a peer-benchmarked diagnostic or intro to two similar executives in your customer base; anchor messaging to their public mandate (podcast appearances, LinkedIn announcement, open requisitions).

---

## 7. Directional Benchmarks

| Metric | Sub-Optimal / Legacy MQL | High-Performing Signal-Based ABX |
| :--- | :--- | :--- |
| **Account-to-Pipeline Conversion (Active Tier 1 / 1:1)** | 5% – 10% | **20% – 35%** |
| **Account-to-Pipeline Conversion (Active Tier 2 / 1:Few)** | 2% – 4% | **8% – 15%** |
| **Meeting Booked Rate (Stacked Signal Outbound vs. Cold List)** | 0.5% – 1.5% (cold) | **4% – 12%** (stacked 1st + 3rd party) |
| **Win Rate Delta (3+ Engaged Buying-Committee Personas vs. Single-Threaded)** | Baseline (1.0x) | **1.8x – 2.5x higher win rate** |
| **Signal-to-Action SLA (High-Intent 1st-Party Triggers)** | 3 – 7 days | **<4 hours (PQL/Declared) / <24 hours (Web Surge)** |
| **False-Positive / Sales Rejection Rate on Triggered MQAs** | >50% | **<15% – 20%** |

---

## 8. Failure Modes & Anti-Patterns

1. **Creepy Surveillance Copy (*"I saw you visited our pricing page at 2:14 PM"*):** Explicitly calling out de-anonymized web tracking destroys buyer trust and creates instant pushback—especially when IP-to-company matching is only 40–65% accurate on remote/VPN traffic. *Fix:* Use signals to decide **who** and **when** to contact, and let domain expertise dictate **what** you say.
2. **Routing Standalone 3rd-Party Intent Surges to SDRs:** Bombora/6sense topic surges have massive false-positive rates at the individual contact level. Dumping raw intent alerts into Slack causes SDRs to ignore *all* marketing signals within two weeks. *Fix:* Require signal stacking (3rd-party intent capped at 15% of threshold) and restrict standalone 3rd-party intent to paid ad air-cover.
3. **Over-Engineering Predictive ML Scoring Too Early:** Building custom propensity models with <300 Closed-Won deals produces overfitted black-box scores that sales refuses to trust. *Fix:* Start with transparent, rules-based signal stacking and half-life decay; audit monthly against actual Opportunity creation.
4. **Ignoring Signal Decay Windows:** Allowing stale clicks from 6 months ago to accumulate until an account hits "MQA" creates zombie pipeline alerts. *Fix:* Enforce strict half-life decay (4–14 days for web/intent; 45–60 days for org changes).
5. **Single-Threaded Outreach on Account-Level Signals:** Seeing a company-level surge and only emailing one random Manager wastes the timing window. *Fix:* Automatically enrich and coordinate outreach across 3–5 buying-committee personas simultaneously.
6. **Marketing Air-Cover Disconnected from Sales Sequences:** Running generic brand ads while sales pitches a totally different pain point breaks message coherence. *Fix:* Sync ad-set membership dynamically from CRM/CDP stage so every account in an active trigger play sees ads reinforcing the exact play narrative.

---

## Related Playbooks & Templates

- [ICP, Buying Committees & TAM](../01-foundations/02-icp-buying-committees-tam.md)
- [Enterprise ABM & Sales-Led Motion](../02-gtm-motions/01-enterprise-abm-sales-led.md)
- [PLG & Product-Led Sales Motion](../02-gtm-motions/02-plg-and-product-led-sales.md)
- [Paid Media Architecture & Creative Strategy](./04-paid-media-architecture.md)
- [AI-Native Outbound, Enrichment & RevOps Orchestration](./05-ai-native-outbound-and-revops.md)
- [Pipeline Analytics & SLAs](../04-measurement-and-analytics/03-pipeline-analytics-and-slas.md)
- [Signal-to-Outbound Workflow SOP](../05-sops/03-signal-to-outbound-workflow-sop.md)
- [ABX Account Play Brief Template](../06-templates/03-abx-account-play-brief.md)
- [ICP & Buying Committee Canvas](../06-templates/01-icp-and-buying-committee-canvas.md)
