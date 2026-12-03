# Paid Media Architecture & Creative Strategy

> **Applies to:** All B2B GTM Motions (channel mix calibrated by ACV) | **Primary Owner:** Head of Demand Generation / Paid Media Lead | **Review Cadence:** Weekly (Pacing & Creative Fatigue) / Monthly (Marginal CAC & Budget Reallocation)

---

## 1. Full-Funnel Architecture: Separating Demand Creation vs. Demand Capture

The most expensive mistake in B2B paid media is collapsing **Demand Creation** and **Demand Capture** into the same campaigns, bidding objectives, and ROAS targets.

- **Demand Creation (The 95% Out-of-Market):** Reaching ICP buying committees *before* they enter an active buying cycle to shape problem framing, category preference, and brand recall. Measured on ICP reach, account engagement lift, SRA attribution, branded search lift, and holdout incrementality—**never** last-click CPL.
- **Demand Capture (The 5% In-Market):** Intercepting buyers who are actively searching for a solution, comparing vendors, or evaluating your brand right now. Measured on Qualified Pipeline (SQL / Stage 2+ Opp), Marginal Pipeline CAC, and Payback Period.

```mermaid
flowchart LR
    subgraph CREATE["Demand Creation Engine (Out-of-Market 95%)"]
        C1["LinkedIn Thought Leader Ads\n& Ungated Document Ads"]
        C2["YouTube / Meta / Podcast\nProblem & POV Creative"]
        C3["1:1 & 1:Few ABM\nAccount Warming"]
    end

    subgraph WARM["Signal & Engagement Pool"]
        W1["ICP Engaged Accounts\n(30-90 Day Decay Pool)"]
        W2["Branded & Category\nSearch Demand Lift"]
    end

    subgraph CAPTURE["Demand Capture Engine (In-Market 5%)"]
        P1["Google High-Intent Search\n(Exact/Phrase BOFU + Competitor)"]
        P2["Retargeting Decay Tiers\n(Proof, Interactive Tour, Demo)"]
        P3["Review Sites & Marketplaces\n(G2 / Capterra Intent)"]
    end

    subgraph REV["Revenue Feedback Loop"]
        R1["Split-Funnel Conversion\n(Declared Intent Only)"]
        R2["CRM Stage 2+ SQL / Opp"]
        R3["Offline Conversion API\n(GCLID / CAPI / LinkedIn CAPI)"]
    end

    CREATE --> WARM
    WARM --> CAPTURE
    CAPTURE --> R1
    R1 --> R2
    R2 --> R3
    R3 -.->|"Trains Bidding Algos\non Real Pipeline Value"| CAPTURE
```

### Budget Split Framework by Market Maturity & ACV

| Scenario | Demand Creation Share | Demand Capture Share | Strategic Rationale |
| :--- | :---: | :---: | :--- |
| **New Category / Evangelical Product** (Low search volume) | **65% – 75%** | **25% – 35%** | Search volume does not exist yet; you must manufacture problem awareness and branded search. |
| **Established / Competitive Category** (High search volume, $15K–$75K ACV) | **40% – 50%** | **50% – 60%** | Capture existing high-intent search immediately while funding Creation to prevent marginal CPC runaway. |
| **Enterprise ABM ($100K+ ACV, Narrow TAM <2,000 Accounts)** | **70% – 80%** | **20% – 30%** | Buying committees rarely Google "$250K enterprise platform"; surround-sound account warming drives deals. |
| **High-Velocity SMB / PLG (<$15K ACV)** | **35% – 45%** | **55% – 65%** | High search & Meta intent density supports rapid self-serve capture backed by creative-led scale. |

---

## 2. Creative-as-Targeting in Modern Ad Algorithms

Legacy paid media relied on hyper-granular manual micro-segmentation (splitting budgets across 20 tiny ad sets of 1,500 users). In modern algorithmic ad platforms (Meta Advantage+, YouTube Custom Segments, Google Smart Bidding, LinkedIn Predictive), over-segmentation starves algorithms of statistical learning data and inflates CPMs.

**Modern Principle:** Let audience guardrails define the *eligibility sandbox*, and let **Creative do the precision targeting**.

### How High-Performing B2B Creative Self-Selects ICPs

1. **Explicit ICP & Pain Call-Out in First 2 Seconds / Line 1:** Immediately signal *who* this is for and *what* breaks if they ignore it (e.g., *"For VP Engineering leaders burning 20% of sprint capacity on SOC2 evidence collection..."*). Non-ICP users scroll past; ICP buyers pause, training the algorithm's engagement graph.
2. **Pattern-Breaking B2B Visual Grammar:** Kill abstract isometric SaaS illustrations and smiling stock-photo boardrooms. Use:
   - Annotated real product UI screenshots showing the exact "aha" workflow.
   - Clean, high-contrast before/after system diagrams or benchmark bar charts.
   - Lo-fi native executive talking-head clips (which look like organic peer content, not ads).
   - Authentic customer Slack/G2 quote cards with named titles and quantified outcomes.
3. **Modular Creative Testing Matrix:** Test systematically across **Angle** (Pain vs. ROI vs. Status-Quo Teardown vs. Competitor Migration), **Format** (Thought Leader Post vs. Static Diagram vs. 60s Video vs. Carousel), and **Proof Type** (Customer Metric vs. Interactive UI vs. Benchmark Data). Never test 12 random ads at once; isolate 1 variable per sprint (see [Paid Creative Testing SOP](../05-sops/04-paid-creative-testing-sop.md)).

### Creative Fatigue Thresholds & Refresh Cadence

| Platform | Fatigue Warning Signal | Mandatory Refresh Cadence |
| :--- | :--- | :--- |
| **LinkedIn (Cold Creation)** | 30-day frequency > 6–8 OR CTR declines >25% from peak | Rotate 2–4 fresh hooks/TLAs every **3–4 weeks** |
| **LinkedIn (Retargeting / ABM)** | 30-day frequency > 10–12 OR engagement rate flatlines | Refresh proof/angles every **4–6 weeks** |
| **Meta / YouTube** | Hook rate (3-sec view) drops >20% OR CPA spikes >30% over 7d | Weekly/bi-weekly modular hook iteration on winning scripts |
| **Google Search (RSAs)** | Asset rating "Low" OR ad group CTR below category baseline | Monthly headline/pinning & landing-page message-match audit |

---

## 3. Channel-Specific Execution Blueprints

### A. LinkedIn Ads (Primary B2B Precision & ABX Engine)

LinkedIn carries the highest CPMs in B2B ($45–$130+ CPM), which makes sloppy setup ruinously expensive—yet its firmographic and title accuracy makes it unmatched for mid-market and enterprise demand creation and ABM.

| LinkedIn Ad Format | Primary Funnel Role | Exact Tactical Execution | What to Avoid |
| :--- | :--- | :--- | :--- |
| **Thought Leader Ads (TLAs)** | **Demand Creation & Warm Proof** | Sponsor top 20% highest-performing organic posts from your CEO, CTO, domain SMEs, and consenting customers. Delivers **2x–3x higher CTR** and **40%–60% lower cost per engagement** than brand-page ads. | Boosting sterile PR announcements or posts with zero native insight. |
| **Document Ads (Ungated)** | **Demand Creation & Mid-Funnel Education** | Upload 6–10 slide tactical PDF carousels (playbooks, benchmarks, architecture teardowns) **completely ungated** so buyers swipe through natively in-feed; retarget users who engage >=25%+. | Gating Document Ads behind LinkedIn Lead Gen Forms (inflates junk MQLs, kills swipe reach). |
| **Single Image & Short Video** | **Retargeting & Bottom-Funnel Capture** | Serve concrete product UI walkthroughs, G2 proof, interactive tour CTAs, and competitor comparison angles strictly to warm/retargeting or high-signal ABM audiences. | Serving cold "Book a Demo" static banners to unengaged audiences. |
| **Text & Spotlight Ads** | **Ultra-Low-CPM ABM Air-Cover** | Run desktop-sidebar awareness overlays across Tier 1/2 Target Account Lists. High impression density at $0.10–$0.40 effective CPM equivalent on CPC-bid floors—ideal for active-opportunity brand surround sound. | Expecting click-through conversions (measure as pure visual frequency air-cover). |
| **Conversation Ads** | **Surgical High-Value Offers Only** | Reserve strictly for warm/ICP-verified audiences with genuinely compelling offers (private executive dinner invite, tailored benchmark audit, VIP workshop)—capped strictly at 1 send per 45–60 days. | Cold spam InMails pitching generic 15-minute discovery calls. |

**Mandatory LinkedIn Hygiene Settings:**
- Turn **OFF** `LinkedIn Audience Network` (high bot/accidental mobile-game click waste).
- Turn **OFF** `Enable Audience Expansion` on precision ICP and ABM campaigns (dilutes targeting outside your buying committee).
- Always layer **Company List (CRM-synced Matched Audience)** + **Job Function/Seniority or Exact Job Title** + **Exclude Existing Customers, Competitors, Employees, and Junior/Intern Seniorities**.
- Use **Manual CPC bidding** (starting 15–25% below LinkedIn's suggested range and scaling up only if budget fails to pace) on traffic/capture campaigns to avoid LinkedIn's automated max-delivery overbidding.

### B. Google Search (Primary Demand Capture Engine)

Google Search captures declared in-market demand—and is the #1 place B2B teams quietly burn 40%+ of budget on sloppy keyword match types and brand-campaign cannibalization.

**Required 4-Campaign Structural Separation:**
1. **Non-Brand High-Intent (Exact & Tight Phrase Match):** Commercial software/solution modifiers (`[category] software`, `[category] platform`, `[use case] automation tool`, `enterprise [category]`). Never mix broad match without mature Offline Conversion Tracking and deep negative lists.
2. **Competitor Conquesting:** High-intent alternative and comparison queries (`[competitor] alternatives`, `[competitor] pricing`, `[brand] vs [competitor]`). Send traffic strictly to dedicated, honest comparison pages—never the generic homepage.
3. **Brand Defense (Isolated & Capped):** Exact match `[brand name]` queries. Keep strictly separated from Non-Brand so cheap $2 branded clicks never mask $45 non-brand waste. Run periodic **geo-holdout incrementality tests** (especially when organic #1 rank exists and competitors aren't bidding aggressively) to avoid overpaying for clicks you would have won organically.
4. **Long-Tail / Pain-Point Testing Sandbox:** Isolated small budget (10–15% of search spend) to mine new converting search terms before graduating proven winners into High-Intent Exact.

**Negative Keyword Hygiene & Offline Conversion Tracking (OCT):**
- Audit the **Search Terms Report (STR)** weekly and maintain shared negative lists (`jobs`, `careers`, `salary`, `login`, `support`, `free`, `open source`, `definition`, `reddit`, `wikipedia`, `pdf`, irrelevant homonyms).
- **Never bid on raw form submissions (`Lead`) or pageviews.** Pass `GCLID` into CRM on form submit, and fire **Offline Conversion Imports (OCI / Enhanced Conversions for Leads)** back to Google Ads *only* when an account hits **Qualified Demo Held / Stage 2 Pipeline Opportunity**, weighted by expected ACV (Value-Based Bidding). This stops Smart Bidding from chasing cheap non-ICP students and SMB junk.

### C. Meta, YouTube & Programmatic (Scale & Low-CPM Surround Sound)

| Channel | Best Fit | Core Tactical Mechanics | Key Guardrail |
| :--- | :--- | :--- | :--- |
| **YouTube (In-Stream & Shorts)** | Mid-Market, PLG, Technical B2B ($10K–$150K ACV) | Target **Custom Intent Segments** built from your top 50 high-intent Google Search keywords and competitor URLs; run 45–90s product teardowns + customer stories; retarget website/pricing visitors at $10–$25 CPM. | Exclude kids' channels, mobile gaming apps, and TV-screen placements unless running dedicated CTV brand tests. |
| **Meta (Facebook & Instagram)** | SMB, PLG, Mid-Market ($5K–$50K ACV) + Cheap Retargeting | Broad/Lookalike audiences built from Closed-Won CRM customer lists + **Creative-as-Targeting**; deploy **Server-Side Conversions API (CAPI)** firing on PQL/SQL milestones; ideal for $8–$20 CPM retargeting of LinkedIn/Search visitors. | Never use Meta's native Instant Forms without strict work-email + qualification friction; watch for low-intent mobile clicks. |
| **Programmatic Display / ABM Display** | Enterprise ABM ($75K+ ACV) | IP/cookie-matched account air-cover via 6sense, Demandbase, RollWorks, or Metadata synced to CRM stages (especially active Stage 1–3 deals to keep buying committees warm). | Enforce strict **domain allowlists**, exclude Made-For-Advertising (MFA) junk inventory and mobile apps, cap frequency, and judge by **account lift/win-rate**, never click-through ROAS. |

---

## 4. Frequency Capping & Retargeting Decay Tiers

Showing the exact same *"Book a Demo"* banner to a buyer 47 times over 6 months destroys brand affinity and incinerates budget. Structure retargeting into **time-bound decay tiers** that mirror how buyers actually evaluate vendors:

| Decay Window | Audience Definition | Offer / Creative Angle | Channel Mix | Frequency Cap Target |
| :--- | :--- | :--- | :--- | :--- |
| **Tier 1: Hot Intent (Days 1–14)** | Visited `/pricing`, `/demo`, `/security`, `/vs-*`, or completed >50% interactive tour (not yet converted) | Direct social proof (G2 quotes, ROI stats), objection killers (fast deployment, SOC2), frictionless "Book Tailored Walkthrough" or Sandbox CTA | LinkedIn Single Image/Video + YouTube + Meta | **4–6 impressions / person / week** |
| **Tier 2: Warm Evaluator (Days 15–45)** | High-intent visitors from Days 15–45 OR engaged >=25% with ungated LinkedIn Video/Doc Ads / BOFU blog readers | Customer case teardowns, migration guides, executive Thought Leader Ads, interactive product tour | LinkedIn TLA/Doc + Meta + YouTube | **2–4 impressions / person / week** |
| **Tier 3: Cool Nurture (Days 46–90)** | Engaged within 90 days, no recent commercial page activity | Fresh category POV, new benchmark reports, major product releases, live webinar/roundtable invites | LinkedIn TLA + Low-CPM Display/Meta | **1–2 impressions / person / week** |
| **Day 91+: Auto-Suppress** | Zero high-intent or ad engagement for >90 days | **Remove from retargeting pool** to stop budget burn; return to cold TAM eligibility if ICP-qualified | Excluded | **0** |

*Always exclude existing customers (unless running a dedicated Expansion/Cross-Sell campaign), open late-stage opportunities from generic "Book a Demo" CTAs (move them to an **Active Deal Air-Cover** campaign showing ROI, security, and peer proof instead), and career-page-only visitors.*

---

## 5. Offer-Tier Bidding & Marginal CAC Curves

### Offer-to-Temperature Alignment

| Buyer Temperature | Wrong Offer (Kills Efficiency) | Right Offer (Maximizes Conversion) |
| :--- | :--- | :--- |
| **Cold (Out-of-Market)** | "Book a 30-Minute Demo" | Zero-click Thought Leader insight, ungated benchmark teardown, short problem-agitation video |
| **Warm (Problem-Aware)** | Generic 40-page gated eBook | Ungated interactive product tour, live practitioner workshop, vertical ROI breakdown |
| **Hot (In-Market / Searching)** | Newsletter signup or TOFU blog post | Frictionless tailored demo with instant booking, interactive sandbox, transparent pricing + migration audit |

### Managing Marginal CAC vs. Blended CAC

Paid channels do not scale linearly. Every channel obeys a diminishing-returns curve: the first $15K/month captures cheap, high-intent buyers, while pushing spend to $60K/month forces the algorithm into progressively lower-intent auctions.

- **Blended CAC** (`Total Spend / Total Won Customers`) hides waste because early cheap conversions average down expensive incremental spend.
- **Marginal CAC** (`Incremental Spend / Incremental Qualified Pipeline or Customers`) exposes the exact **efficiency elbow** where the next $10K of budget stops generating acceptable payback.

| Marginal Pipeline CAC vs. Target | Marginal Payback Period | Operating Decision |
| :--- | :--- | :--- |
| **< 0.8x Target** (e.g., >5x Pipeline-to-Spend) | < 12 months | **Scale Aggressively (+20–30% budget/month)** while expanding creative velocity to delay fatigue. |
| **0.8x – 1.15x Target** (e.g., 3x–5x Pipeline-to-Spend) | 12 – 18 months | **Hold & Optimize:** Maintain spend; unlock headroom via CRO, OCT value bidding, and fresh creative hooks before adding budget. |
| **> 1.25x Target** (e.g., <2.5x Pipeline-to-Spend for 2+ consecutive months) | > 18–24 months | **Cut Marginal Spend / Reallocate:** Pull back to the prior efficiency elbow and shift surplus budget into under-saturated Creation channels (TLAs, YouTube, Podcasts, GEO). |

---

## 6. Directional Benchmarks

*Use as directional diagnostic ranges; always anchor decisions to your own ACV, gross margin, and payback thresholds from [Unit Economics & Funnel Math](../01-foundations/04-unit-economics-funnel-math.md).*

| Channel & Campaign Type | Primary KPI | Directional High-Performing Benchmark |
| :--- | :--- | :--- |
| **LinkedIn Thought Leader Ads (Creation)** | Engagement Rate / Cost per ICP Reach | **3% – 8% engagement rate**; **40% – 60% lower CPC** vs. brand ads |
| **LinkedIn Ungated Document Ads** | Swipe / Dwell Engagement | **5% – 12% engagement rate**; **15% – 30% slide completion** |
| **Google Non-Brand High-Intent Search** | Click-to-Declared-Intent CVR | **3% – 8% LP conversion rate** (on dedicated BOFU/comparison pages) |
| **Paid Capture Qualified Rate (Demo -> SQL/Stage 2)** | Pipeline Qualification Rate | **35% – 60%** (with OCT + ICP enrichment filtering) |
| **Blended Paid Media Pipeline-to-Spend Ratio** | Qualified Pipeline / Ad Spend | **3x – 5x** (Enterprise/Mid-Market); **4x – 7x** (Mature Capture) |
| **Paid Search Brand Share of Budget** | Share of Total Search Spend | **< 10% – 15%** (unless active competitor conquesting requires defense) |

---

## 7. Failure Modes & Anti-Patterns

1. **Leaving LinkedIn Audience Network & Audience Expansion Enabled:** Silently dumps 25–50% of budget into junk third-party mobile apps and non-ICP job titles. *Fix:* Audit campaign settings on every launch via [Campaign Launch & QA SOP](../05-sops/02-campaign-launch-and-qa-sop.md).
2. **Optimizing Google & Meta Smart Bidding on Raw Unqualified Form Fills:** Algorithms will dutifully find the cheapest form-fillers on earth—students, bots, and micro-SMBs—collapsing sales close rates. *Fix:* Implement server-side Offline Conversion Tracking (OCI/CAPI) firing strictly on CRM-verified SQL / Stage 2 Opportunities.
3. **Blending Brand & Non-Brand Search in One Campaign:** $1.50 branded clicks disguise $40 non-brand clicks that produce zero pipeline, creating an illusion of strong ROAS. *Fix:* Strictly isolate Brand, Non-Brand High-Intent, and Competitor campaigns.
4. **Blasting Cold LinkedIn Audiences with "Book a Demo" Ads:** 95% of your ICP is not in-market today; pushing hard commercial CTAs to cold feeds yields <0.25% CTR, $1,500+ CPLs, and severe banner blindness. *Fix:* Lead with zero-click Thought Leader Ads and ungated education; deploy commercial CTAs only on Capture & Hot Retargeting tiers.
5. **Running Static Retargeting Forever Without Exclusions or Decay Caps:** Existing customers and active Stage 3 enterprise buyers keep seeing "Try Free" ads while cold bounces get stalked for 180 days. *Fix:* Enforce 14/45/90-day decay tiers and automated CRM customer/opportunity exclusions.
6. **Scaling Budgets Based on Blended Averages Instead of Marginal CAC:** Increasing Google Search spend by 50% when non-brand Impression Share is already 85% simply inflates your own CPCs without adding net-new pipeline. *Fix:* Track marginal CAC per incremental budget tranche and run quarterly incrementality tests.

---

## Related Playbooks & Templates

- [Demand Creation vs. Demand Capture](../01-foundations/01-demand-creation-vs-capture.md)
- [Unit Economics & Funnel Math](../01-foundations/04-unit-economics-funnel-math.md)
- [Signal-Based GTM, Intent Orchestration & Modern ABX](./02-signal-based-gtm-and-abx.md)
- [Conversion Rate Optimization & Split-Funnel Architecture](./06-cro-and-conversion-architecture.md)
- [Incrementality & Marketing Mix Modeling](../04-measurement-and-analytics/02-incrementality-and-mmm.md)
- [Campaign Launch & QA SOP](../05-sops/02-campaign-launch-and-qa-sop.md)
- [Paid Creative Testing SOP](../05-sops/04-paid-creative-testing-sop.md)
- [UTM & Campaign Taxonomy Template](../06-templates/05-utm-and-campaign-taxonomy.md)
- [Experiment Brief & Log Template](../06-templates/04-experiment-brief-and-log.md)
