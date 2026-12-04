# `[PROVEN]` PB-03: Competitor Displacement Surround-Sound Funnel

> **Playbook ID:** `PB-03` | **Lifecycle Status:** `PROVEN` (Core 80% Budget Eligible) | **Best Fit Motions:** Mid-Market Sales-Led ($20K–$150K ACV), Enterprise ABM ($100K+ ACV), High-Velocity SMB ($10K–$30K ACV) in Mature/Crowded Categories | **Autonomy Tier:** `L3` (Autonomous Technographic/G2 Sync, Search Negative Hygiene, Incumbent Audience Routing & Tracking QA; HITL Approval on Competitive Claims, Legal/Trademark Review & Contract Buyout Offers) | **Minimum Viable Budget:** $10,000–$15,000/mo across Search + LinkedIn + YouTube + Meta | **Category:** Search & Paid Capture | **Entry Level:** Advanced

---

## 1. Executive Thesis & Why Incumbent-Specific Surround Sound Wins Rip-and-Replace Deals

Most B2B teams run competitor search ads like a blunt instrument: bid `$40/click` on `"[Competitor] alternative"`, send clicks to a generic `/demo` page that never mentions the competitor, and give up when 94% of visitors leave to ask their engineering or finance team about switching risk.

In mature B2B categories, **buyers rarely fail to switch because they love their incumbent—they fail to switch because of perceived migration risk, data-loss anxiety, and renewal timing.** **PB-03 engineers a precision, incumbent-tagged displacement engine:**
1. **Multi-Source Incumbent Intent Capture (Stage 1):** Simultaneously captures active switchers via **Google Search** (`[Competitor] alternative / pricing / vs`), **YouTube Competitor Teardowns**, **G2 Comparison & Category Intent**, and **Technographic Detection** (BuiltWith / HG Insights / Clay showing active incumbent install + renewal window).
2. **Incumbent Tagging Gate (`comp_A`, `comp_B`, `comp_C`):** Every click, video view, G2 surge, or technographic match is tagged strictly to the **exact incumbent** via sGTM + CRM enrichment—never dumping `Competitor A` (legacy enterprise bloat) and `Competitor B` (underpowered SMB point tool) into the same generic retargeting pool.
3. **30-Day Multi-Channel Surround Sound (Stage 2):** Tagged accounts and visitors receive 30 days of hyper-specific **LinkedIn, YouTube, Meta, and Google RLSA (+60%)** proof addressing *that exact incumbent's* #1 architectural failure, backed by verified G2 switcher quotes, transparent side-by-side comparison LPs, and zero-downtime migration proof.
4. **De-Risked Hand-Raiser + Renewal-Window Exec/SDR Sync (Stage 3):** Converts evaluators via a concrete commercial wedge—**"Free Migration Blueprint / Side-by-Side TCO Audit"**—paired with a renewal-timed SDR & executive email sequence armed with the exact competitive battlecard.

---

## 2. Incumbent-Tagged Surround-Sound Architecture

```mermaid
flowchart LR
    subgraph S1["Stage 1: Multi-Source Competitor Intent Capture (45% Budget)"]
        SRC_GS["Google Search Tier 2\n('[Comp A/B] alternative',\n'pricing', 'vs', 'migration')"]
        SRC_YT["YouTube Competitor Teardowns\n(Custom Intent: Comp Domains\n+ Brand Searchers, 90-180s)"]
        SRC_G2["G2 Buyer Intent & Comparison\n(Account Viewing Comp A/B\nor Head-to-Head Grid)"]
        SRC_TECH["Technographic & Renewal Feed\n(BuiltWith / HG Insights:\nComp A/B Installed + 90-120d\nBefore Estimated Renewal)"]
    end

    subgraph GATE["Behavioral & Enrichment Gate: Incumbent Tagging"]
        TAG["sGTM First-Party Tag +\nCRM Enrichment & Dedupe\n(Exclude Comp Employees &\nCurrent Customers)"]
        POOL_A["Cohort: comp_A\n(Legacy Bloat / Slow Deploy /\nHidden Overage Fees)"]
        POOL_B["Cohort: comp_B\n(Point Tool Ceiling /\nBroken Governance / No API)"]
        TAG --> POOL_A
        TAG --> POOL_B
    end

    subgraph S2["Stage 2: 30-Day Incumbent-Specific Surround Sound (35% Budget)"]
        SS_LI["LinkedIn Buying-Committee Ads\n(Verified Comp A/B Switcher Quotes\n+ TLA Migration Breakdown)"]
        SS_YT["YouTube & Meta Retargeting\n(45s Side-by-Side UI Contrast +\n'Zero-Downtime Switch' Proof)"]
        SS_RLSA["Google Search RLSA (+60%)\n(Dominate 'Pricing', 'Review' &\nCategory Searches for 30d)"]
        COMP_LP["Transparent Comparison LP\n(/compare/comp-a & /compare/comp-b)\nHonest Trade-Offs + Migration Plan"]
        SS_LI --> COMP_LP
        SS_YT --> COMP_LP
        SS_RLSA --> COMP_LP
    end

    subgraph S3["Stage 3: De-Risked Hand-Raiser & Renewal Sync (20% Budget)"]
        HR_OFFER["Hand-Raiser Offer LP:\n'Free Migration Blueprint /\nSide-by-Side TCO Audit'\n(Auto-Tags competitor_evaluated)"]
        REN_SEQ["Renewal-Window SDR & Exec Sequence\n(90-120d Pre-Renewal Trigger +\nCFO TCO Sheet + Switcher Case)"]
        AE_PIPE["AE Battlecard Briefing +\nInstant Calendar + sGTM/OCT\nStage-2 SQO Feedback Loop"]
        HR_OFFER --> AE_PIPE
        REN_SEQ --> AE_PIPE
    end

    SRC_GS --> TAG
    SRC_YT --> TAG
    SRC_G2 --> TAG
    SRC_TECH --> TAG
    POOL_A --> SS_LI
    POOL_A --> SS_YT
    POOL_A --> SS_RLSA
    POOL_B --> SS_LI
    POOL_B --> SS_YT
    POOL_B --> SS_RLSA
    COMP_LP --> HR_OFFER
    POOL_A --> REN_SEQ
    POOL_B --> REN_SEQ
    AE_PIPE -. "SUPPRESS All Acquisition Ads\nUpon Demo Booked / Active Eval" .-> GATE
```

---

## 3. Canonical YAML Agent Execution Spec

```yaml
playbook_id: "PB-03"
name: "Competitor Displacement Surround-Sound Funnel"
status: "PROVEN"
version: "2.2.0"
owner_role: "Competitive PMM + Paid Media Lead + RevOps"
autonomy_tier: "L3_SUPERVISED_CLOSED_LOOP"

budget_allocation:
  min_monthly_usd: 10000
  stage_split_pct:
    stage_1_competitor_intent_capture: 45
    stage_2_30d_surround_sound: 35
    stage_3_migration_handraiser_and_rlsa: 20
  incumbent_budget_weighting: "Allocate dynamically by verified CRM win-rate × pipeline velocity per incumbent"
  daily_pacing_tolerance_pct: 15

competitor_registry:
  - incumbent_tag: "comp_A"
    display_name: "Legacy Incumbent A"
    primary_wedge: "6-month implementation lag + opaque enterprise add-on fees"
    honest_concession: "Strong fit if you already run their full legacy ERP suite on-prem"
    comparison_lp: "/compare/comp-a"
    migration_guarantee: "14-Day Parallel-Run Cutover with Dedicated Solutions Engineer"
    claim_ids: ["CLM-COMP-A-01", "CLM-COMP-A-02"]
  - incumbent_tag: "comp_B"
    display_name: "SMB Point-Tool B"
    primary_wedge: "Breaks past 50 seats; lacks RBAC, SOC 2 audit logs & bi-directional API"
    honest_concession: "Good lightweight starter option for < 15-person teams"
    comparison_lp: "/compare/comp-b"
    migration_guarantee: "Automated 1-Click Historical Data Importer + Zero Downtime"
    claim_ids: ["CLM-COMP-B-01", "CLM-COMP-B-02"]

stage_1_ingress:
  google_search:
    match_types: ["exact", "tight_phrase"]
    allowed_modifiers: ["alternative", "alternatives", "vs", "pricing", "competitors", "migration", "limitations", "reviews"]
    mandatory_negatives: ["login", "sign in", "support", "help desk", "status", "careers", "jobs", "phone number", "customer service", "cancel subscription"]
    trademark_policy: "NEVER use trademarked competitor name in RSA headline if restricted by regional Google policy; use category-switcher framing + verified comparison URL slug"
  youtube_teardowns:
    targeting: ["Custom_Intent_Comp_Domains", "Custom_Intent_Comp_Alternative_Searches"]
    creative_duration_sec: [90, 180]
    gate_to_stage_2: "video_view_pct >= 50 OR lp_click"
  g2_and_technographic:
    g2_triggers: ["compare_page_view", "competitor_profile_surge", "category_intent_tier12"]
    technographic_sources: ["BuiltWith", "HG_Insights", "Clay_DNS_Stack"]
    renewal_window_days_prior: [120, 45]

behavioral_gate:
  tagging_contract:
    sgtm_cookie_and_event: "incumbent_tag IN ['comp_A', 'comp_B']"
    crm_account_field: "primary_incumbent_detected"
    crm_contact_field: "competitor_evaluated"
    strict_isolation_rule: "A buyer tagged comp_A MUST NEVER see comp_B comparison ads or LPs"
  mandatory_exclusions_at_gate:
    - "Competitor_Owned_Domains_And_IPs"
    - "CRM_Active_Customers"
    - "CRM_Open_Opportunities_Stage_1_Plus"
    - "Anti_ICP_Sub_Threshold_Accounts"

stage_2_surround_sound:
  window_days: 30
  channels:
    - platform: "linkedin"
      audience: "Account_Buying_Committee_By_Incumbent_Tag (Champion + Technical + CFO)"
      formats: ["verified_g2_switcher_quote_card", "thought_leader_migration_teardown", "document_carousel_tco_breakdown"]
      frequency_cap: "5_impressions_per_7d"
    - platform: "youtube_and_meta"
      formats: ["45s_side_by_side_ui_contrast", "30s_zero_downtime_migration_walkthrough"]
      meta_audience_network: false
      frequency_cap: "5_impressions_per_7d"
    - platform: "google_search_rlsa"
      bid_modifier_pct: "+60"
      scope: "All_Brand_Category_And_Competitor_Search"

stage_3_handraiser_and_renewal_sync:
  primary_offer:
    headline: "Free {{incumbent_name}} Migration Blueprint & Side-by-Side TCO Audit"
    deliverables: ["3-Step Zero-Downtime Cutover Timeline", "3-Year License + Engineering TCO Model", "Contract Overlap / Buyout Options"]
    instant_scheduler: true
  renewal_outbound_sync:
    trigger: "(g2_surge OR comp_lp_repeat_visit >= 2) OR (technographic_installed AND days_to_renewal BETWEEN 45 AND 120)"
    sequences:
      champion_and_tech: "SEQ_PB03_MIGRATION_DE_RISK_4TOUCH"
      cfo_and_procurement: "SEQ_PB03_EXEC_TCO_CONSOLIDATION_3TOUCH"
    slack_alert_channel: "slack_competitive_displacement_alerts"
    auto_attach_ae_battlecard: true

full_stack_contract:
  lp_archetype: "Methodology_10_Archetype_3_Competitor_Comparison"
  required_lp_blocks:
    - "Respectful_Positioning_Hero"
    - "Honest_TradeOff_Box_Choose_Comp_If_vs_Choose_Us_If"
    - "Factual_Architecture_Comparison_Table_No_Cartoon_Checkmarks"
    - "Verified_G2_And_Named_Switcher_Proof"
    - "3_Step_Zero_Downtime_Migration_Blueprint"
    - "Pre_Tagged_Migration_Audit_Booking_Form"
  tone_and_legal_guardrails:
    voice: "Objective, architectural, respectful; zero mudslinging or unverified FUD"
    factual_verification_cadence_days: 90
    primary_cta_isolation: true
    wcag_min_contrast: 4.5
  tracking_contract:
    architecture: "sGTM_First_Party_Subdomain"
    micro_events: ["comp_lp_matrix_scrolled_50pct", "migration_blueprint_clicked", "tco_audit_form_submitted", "calendar_slot_booked"]
    offline_conversion_loop:
      fast_loop: "Migration_Audit_Booked_ICP (within 2 hrs)"
      revenue_loop: "Stage_2_SQO_Competitive_Displace & Closed_Won_ARR (daily CRM sync)"

decision_engine:
  kill_rules:
    - metric: "search_support_login_waste_share_pct"
      condition: "> 8% of Stage 1 Search spend"
      action: "IMMEDIATE_NEGATIVE_KEYWORD_PURGE_AND_EXACT_MATCH_LOCK"
    - metric: "comp_lp_cvr_pct"
      condition: "< 3.5% after 250 qualified clicks"
      action: "AUDIT_COMPARISON_CREDIBILITY_AND_OFFER_BEFORE_TOUCHING_BIDS"
    - metric: "incumbent_specific_win_rate_pct"
      condition: "< 12% after >= 15 closed opportunities"
      action: "DEPRECATE_INCUMBENT_BUCKET_REALLOCATE_TO_HIGHER_WINRATE_COMPETITOR"
  iterate_rules:
    - trigger: "high_comp_lp_dwell_gt_90s_low_form_submit_lt_4pct"
      layer_to_mutate: "Layer_1_And_4_Strengthen_Migration_DeRisking_And_Add_TCO_Preview"
      do_not_mutate: ["search_cpc_caps"]
    - trigger: "stage_1_cpc_inflation_gt_35pct_qoq"
      layer_to_mutate: "Layer_8_Shift_15pct_Budget_From_Search_To_YouTube_And_G2_Technographic_Surround"
  scale_rules:
    - condition: "verified_cp_sqo <= 1.0x target AND competitive_win_rate >= 25% AND payback_months <= 12"
      action: "SCALE_INCUMBENT_BUCKET_25PCT_AND_EXPAND_TO_COMP_C_REGISTRY"
```

---

## 4. Stage-by-Stage Execution Blueprint

### Stage 1: Multi-Source Competitor Intent Capture (45% of Playbook Budget)
Relying solely on Google Search competitor bidding leaves you vulnerable to `$40–$80` CPC bidding wars and misses 85% of frustrated incumbent accounts who haven't googled `"alternative"` yet. PB-03 combines **4 parallel ingress pipes**:
1. **Google Search Tier 2 (Tight Intent Modifiers Only):**
   - **Never bid bare competitor brand names** (`"Competitor A"`) in broad/phrase match—60%–80% of those clicks are existing customers trying to log in or contact support!
   - Restrict bids strictly to **commercial-switching modifiers** in Exact and Tight Phrase match: `"[Comp A] alternative"`, `"[Comp A] pricing"`, `"[Comp A] vs [Your Brand]"`, `"[Comp A] vs [Comp B]"`, `"migrate off [Comp A]"`, `"[Comp A] limitations"`.
   - Load a mandatory 60+ term support/navigational negative list (`login`, `sign in`, `support`, `status`, `docs`, `careers`, `cancel`, `phone`, `api docs`) on Day 1.
2. **YouTube Competitor Teardown Videos (`$0.04–$0.09/view`):**
   - Target Custom Intent segments built from `Comp A` / `Comp B` domain visitors and recent searchers of `[Comp A] pricing/alternatives`.
   - Run an objective 90–180s architectural teardown (*"Why scaling security teams hit a wall on [Legacy Approach] past 500 endpoints—and how modern teams migrate in 14 days"*). Viewers reaching `>= 50%` or clicking enter the exact `comp_A` or `comp_B` pool at 1/20th the cost of a Search click.
3. **G2 Buyer Intent & Comparison Surge:**
   - Sync real-time G2 account-level signals (`Viewed Comp A Profile`, `Viewed Head-to-Head Comparison Grid`, `Category Alternatives Surge`) directly into CRM and Reverse-ETL.
4. **Technographic Install + Renewal-Window Detection:**
   - Pull verified Tier 1/2 ICP accounts running `Comp A` or `Comp B` (via BuiltWith, HG Insights, Wappalyzer, or Clay DNS/script detection) combined with estimated contract renewal windows (`45–120 days` prior to renewal, inferred from initial tech-install dates, job postings, or prior Closed-Lost CRM notes).

### Behavioral Gate: Strict Incumbent Isolation (`comp_A` vs. `comp_B`)
- **Why Isolation Is Non-Negotiable:** Buyers leaving an overpriced legacy enterprise suite (`comp_A`) care about **deployment speed, modern UX, and eliminating hidden add-on fees**. Buyers outgrowing a cheap SMB point tool (`comp_B`) care about **enterprise RBAC, SOC 2 compliance, and API scale**. Mixing them produces generic mush that converts neither.
- **Technical Tagging:** Every Stage 1 entry writes a first-party sGTM event (`incumbent_tag = comp_A`) and maps to CRM fields `primary_incumbent_detected` (Account) and `competitor_evaluated` (Contact/Opportunity).
- **Mandatory Hygiene Filter:** Immediately strip all **competitor employees** (via competitor domain + IP exclusion lists), **active customers**, and **Anti-ICP micro-accounts** so you never pay LinkedIn to show competitive ads to your competitor's VP of Marketing!

### Stage 2: 30-Day Incumbent-Specific Surround Sound (35% Budget)
Once tagged into `comp_A` or `comp_B`, the buyer (and their full buying committee inside Tier 1/2 matched accounts) enters a tightly capped **30-day multi-channel blitz**:
- **LinkedIn Buying-Committee Air Cover (50% of Stage 2):** Target the Champion, Technical Evaluator, and CFO inside `comp_A` / `comp_B` surging accounts with **Verified G2 Switcher Quote Cards**, **Thought Leader Migration Breakdowns**, and **3-Year TCO Document Carousels**.
- **YouTube & Meta Retargeting (30% of Stage 2):** 45-second split-screen UI contrast clips (*"Legacy 14-Click Manual Rule vs. 1-Click Automated Sync"*) + 30-second `"Zero-Downtime 14-Day Migration"` proof clips.
- **Google Search RLSA (`+60%` Bid Modifier, 20% of Stage 2):** Aggressively boost bids when `comp_A` / `comp_B` tagged users search category terms, pricing, or reviews on Google over the next 30 days.
- **Transparent Side-by-Side Comparison LP (`/compare/comp-a`):** Built strictly on Methodology 10 Archetype 3:
  - Opens with an **Honest Trade-Off Box** (*"Choose [Comp A] if you require on-prem legacy mainframe connectors. Choose [Brand] if you need cloud-native deployment in 14 days with zero per-seat overages."*). Admitting one real strength of the incumbent multiplies buyer trust in your advantages by 3x.
  - Factual architectural table (no childish walls of green checkmarks vs. red Xs).
  - Named switchers + verifiable migration metrics + visual 3-step cutover timeline.

### Stage 3: `"Free Migration Blueprint / Side-by-Side TCO Audit"` & Renewal-Window Sync (20% Budget)
- **The De-Risked Hand-Raiser Offer:** Never ask an incumbent evaluator to *"Book a Generic Sales Demo."* Offer a tangible deliverable they can carry straight to their VP/CFO:
  - **1. Custom 3-Step Migration Blueprint** (mapping their exact data export, parallel validation, and zero-downtime cutover).
  - **2. Side-by-Side 3-Year TCO Model** (exposing hidden add-ons, professional services, and maintenance headcount).
  - **3. Contract Overlap / Buyout Credit** (if commercial policy allows—neutralizing the *"we have 4 months left on our contract"* objection).
- **Renewal-Window SDR & Executive Email Sequence:**
  - Triggered **90–120 days prior to renewal** (or immediately upon repeat `/compare/*` visit / G2 surge) on Tier 1/2 accounts.
  - **Dual-Threaded Angles:** Champion/Technical track receives the 3-step zero-downtime migration schematic + peer switcher clip; CFO/Procurement track receives the 1-page 3-Year TCO consolidation sheet (sent from a VP/Founder peer alias where appropriate for Tier 1 deals).
- **Auto-Attached AE Battlecard:** Form submission passes `competitor_evaluated = comp_A` directly into CRM, routing to an AE with the exact `Comp A` objection-handling battlecard and switcher reference list attached before minute 1 of the call.

---

## 5. Full-Stack LP, Design, Tone & Server-Side Tracking Contract

| Full-Stack Layer | Non-Negotiable Specification for PB-03 |
| :--- | :--- |
| **Message-Match & Scent Continuity** | Search ads for `[Comp A] alternative` MUST route exclusively to `/compare/comp-a`—never to `/demo` or a generic `/compare` hub. Every Stage 2 LinkedIn/YouTube/Meta ad for `comp_A` cites the same named switcher quote and migration timeline featured in Blocks 4–5 of `/compare/comp-a`. |
| **Visual Design & Color Token Isolation** | Use **Light-Mode Institutional Clarity (`#FFFFFF` / `#F8FAFC`, `#0F172A` ink)** on comparison tables for `>= 7.0:1` F-pattern scanning contrast. Use subtle neutral styling for the incumbent column and a crisp structural accent for your column—reserving the **1 isolated primary CTA token (`1%–3%` screen share)** strictly for `"Get Your Free Migration Blueprint"` / `"Book Side-by-Side TCO Audit"`. |
| **Tone, Honesty & Legal Hygiene** | Confident, architectural, and scrupulously factual. Never invent competitor flaws or leave outdated competitor pricing on comparison LPs (audit quarterly every 90 days). Respect Google Ads trademark policies in ad copy—win via sharper value framing and comparison URLs rather than violating trademark rules. |
| **Server-Side Tracking (sGTM / CAPI / OCT)** | Persist `incumbent_tag`, `gclid`, `li_fat_id`, and `fbclid` in first-party sGTM cookies. Fire `comp_lp_matrix_scrolled_50pct`, `migration_blueprint_clicked`, and `tco_audit_form_submitted` cleanly. Feed CRM **Stage 2 Competitive SQO** and **Closed-Won Displacement ARR** back via daily OCT/CAPI so Google/LinkedIn learn which competitor cohorts actually convert and close—not just which generate cheap clicks. |

---

## 6. Performance Benchmarks & Unit Economics Targets

| Funnel Metric | Poor (Diagnose Layer) | Healthy Target Band | Top-Decile Benchmark |
| :--- | :---: | :---: | :---: |
| **Stage 1 Search Support/Login Waste Share** | `> 8%` | **`< 3%`** | `< 1%` |
| **Stage 1 Search Click → Comparison LP CVR** | `< 3.5%` | **`5.5% – 11.0%`** | `14.0%+` |
| **Stage 2 Surround-Sound CTR (LI / YT / Meta)** | `< 0.7%` | **`1.2% – 2.4%`** | `3.0%+` |
| **Migration Audit Demo Show Rate** | `< 70%` | **`82% – 92%`** | `95%+` |
| **Demo → Stage 2 SQO Qualification Rate** | `< 45%` | **`60% – 75%`** | `82%+` |
| **Competitive Head-to-Head Win Rate** | `< 15%` | **`25% – 38%`** | `45%+` |
| **Sales Cycle Velocity vs. Cold Inbound** | Slower | **`20% – 35% Faster`** | `40%+ Faster` |
| **Blended Pipeline-to-Spend Ratio (90d)** | `< 4.0x` | **`6.0x – 10.0x`** | `14.0x+` |

---

## 7. Agent Kill / Iterate / Scale Decision Matrix

| Observed Signal | Probable Root Cause Layer | Mandatory Agent Diagnostic & Mutation | Forbidden Mutation |
| :--- | :--- | :--- | :--- |
| **Search Waste `> 8%` (`login`, `support`, `status`)** | Layer 8 (Match-Type Drift / Missing Negatives) | Immediately add navigational negatives from Search Terms Report and lock competitor ad groups strictly to Exact + Tight Phrase. | Do NOT pause the entire competitor campaign before cleaning query hygiene. |
| **High LP Dwell (`> 90s`) + Low CVR (`< 3.5%`)** | Layer 1/4 (Unresolved Switching Fear or Biased Table) | Audit Honest Trade-Off Box & Migration Blueprint visibility; replace generic `"Request Demo"` CTA with `"Get Free 14-Day Migration Blueprint"`. | Do NOT cut Google Search bids while post-click conversion is broken. |
| **High Clicks + Low ICP Match (`< 50%`)** | Layer 8 (Targeting Wrong-Tier Incumbent) | Inspect which incumbent attracts micro-SMBs (e.g., `comp_B` free-tier users); add enterprise qualifiers in ad copy (`"For 100+ Seat Teams"`) and tighten LinkedIn company-size overlays. | Do NOT mix `comp_A` and `comp_B` pools to chase volume. |
| **Strong SQO Creation + `< 12%` Competitive Win Rate** | Layer 1/7 (Product Parity Gap or Weak Battlecard) | Flag PMM & Sales Leadership with CRM Closed-Lost reason codes; deprecate paid spend on unwinnable incumbent bucket and reallocate to higher-win-rate incumbent. | Do NOT increase ad spend to brute-force a product parity deficit. |
| **Search CPCs Spike `> 35%` QoQ (Bidding War)** | Layer 8 (Auction Saturation) | Shift 15%–25% of Stage 1 budget from direct Search bidding into **YouTube Competitor Teardowns + G2/Technographic LinkedIn Surround Sound** (circumventing the Google auction war). | Do NOT enter an irrational CPC war above your marginal CP-SQO ceiling. |
| **CP-SQO `<= 1.0x` Target & Win Rate `>= 25%`** | Proven Displacement Engine | Expand budget `+25%` on winning incumbent cohorts and onboard `comp_C` into `competitor_registry` with full comparison LP + switcher proof. | Do NOT launch `comp_C` without verified switcher quotes and updated battlecards. |

---

## 8. Common Failure Modes & Anti-Patterns

1. **Bidding Broad-Match Bare Competitor Names:** Burning 65% of your Google Ads budget on angry existing users trying to reset their password on your competitor's login page is the fastest way to kill competitive ROI.
2. **Cartoonish "All Green Checks vs. All Red Xs" Comparison Pages:** Modern B2B technical evaluators immediately dismiss dishonest comparison matrices as propaganda. Always include a **credible Honest Trade-Off Box** and verifiable architectural facts.
3. **Forgetting Competitor Employee & Existing Customer Exclusions:** Failing to exclude competitor domains/IPs wastes budget and tips off rival PMM teams to launch counter-campaigns; failing to exclude your own customers creates awkward account-management escalations.
4. **Pitching Displacement 10 Months Before Renewal With Zero Buyout Path:** Technographic outreach that ignores contract timing gets polite *"reach back out in Q4"* brush-offs. Pair early signals with light LinkedIn/YouTube surround sound, and fire intensive SDR/TCO pushes inside the **45–120 day pre-renewal window** (or offer contract-overlap credits).
5. **Running Competitor Ads Without Sales Battlecard Alignment:** Generating 40 competitive demos for AEs who don't know `Comp A`'s exact pricing traps or migration mechanics tanks competitive win rate. Always pass `competitor_evaluated` into CRM with auto-attached battlecards.

---

## Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nComparison pages + competitor search"]
    L2["Level 2: Advanced\nSurround-sound sequence"]
    L3["Level 3: Expert\nRenewal-timed displacement"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Honest comparison pages and exact-match competitor search terms. | Legal-reviewed pages. | Competitor traffic converts to meetings. |
| **2. Advanced** | Incumbent tagging and 30-day switch-proof sequence across channels; migration assessment offer. | Technographic or self-reported incumbent data. | Switch assessments produce SQOs. |
| **3. Expert** | Renewal-window timing (PB-13, PB-66), review-site comparison intent (PB-32), and win-loss feedback (PB-98). | Renewal estimates; intent data. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

---

## Related Playbooks & Templates

- **Schema & Lifecycle Governance:** [PB-00: Agent Playbook Schema, Autonomy Contracts & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md)
- **Adjacent Agent Playbooks:** [PB-01: YouTube Video Waterfall → Multi-Channel Hand-Raiser](./01-youtube-video-waterfall-to-handraiser.md) · [PB-02: Interactive Tool / Grader Magnet → Retargeting Blitz](./02-interactive-tool-magnet-to-retargeting-blitz.md)
- **Core Methodologies:** [02. Signal-Based GTM & Modern ABX](../03-core-methodologies/02-signal-based-gtm-and-abx.md) · [04. Paid Media Architecture](../03-core-methodologies/04-paid-media-architecture.md) · [08. Multi-Channel Paid Funnels & Orchestration](../03-core-methodologies/08-multi-channel-paid-funnels-and-orchestration.md) · [10. End-to-End Conversion Engineering](../03-core-methodologies/10-landing-pages-tracking-and-message-match.md)
- **Execution SOPs & Templates:** [SOP 03: Signal-to-Outbound Workflow](../05-sops/03-signal-to-outbound-workflow-sop.md) · [SOP 06: Full-Funnel Google Ads & Multi-Channel Setup](../05-sops/06-full-funnel-google-multichannel-setup-sop.md) · [Template 03: ABX Account Play Brief](../06-templates/03-abx-account-play-brief.md) · [Template 08: Multi-Channel Funnel & LP Blueprint](../06-templates/08-multichannel-funnel-and-lp-blueprint.md)
- **Foundations:** [03. Messaging, Positioning & Category Design](../01-foundations/03-messaging-category-design.md)
