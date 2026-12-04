# `[PROVEN]` PB-05: Google Search Intent Ladder → Engaged-Scroll Segmentation → RLSA & Multi-Channel Closure

> **Status:** `[PROVEN]` | **Playbook ID:** `PB-05` | **GTM Motions:** Mid-Market Sales-Led, High-Velocity SMB & PLG/PLS (`$10K – $120K ACV`) | **Primary Owner:** Paid Search & Growth Lead + Web/CRO + RevOps | **Recommended Autonomy:** `L3` Multi-Layer Supervised Orchestration (`L4` Eligible at `>= 100` SQOs/mo) | **Min Monthly Budget:** `$12K – $80K+/mo` | **Category:** Search & Paid Capture | **Entry Level:** Basic

---

## 1. Strategic Premise & Why Single-Click Google Search Bleeds CAC

Most B2B paid search programs suffer from two simultaneous bottlenecks:

1. **The High-Intent Volume Ceiling:** Pure bottom-of-funnel exact-match software terms (`"enterprise [category] software"`) have high conversion rates (`6%–14%`) but small search volume and brutal `$25–$90` CPCs. Once you hit `80%` Impression Share on those 30 keywords, you cannot scale pipeline by simply raising bids.
2. **The 94% First-Session Drop-Off & Retargeting Pollution Trap:** Meanwhile, `80%` of B2B buyers begin their search one rung higher on the **Intent Ladder**—querying operational problems, frameworks, compliance checklists, and architecture benchmarks. Teams that send those mid-funnel searchers straight to a cold `"Book a Demo"` page suffer `85%+` bounce rates. Worse, teams that drop *all* site visitors into a generic `180-day` retargeting bucket waste `40%–60%` of retargeting spend chasing `< 15s` accidental clickers, students, job seekers, and bot crawlers.

**PB-05 solves both constraints with a behavioral sGTM segmentation engine:** it pairs mid-funnel problem/framework Search terms (routed to high-utility **Diagnostic / Interactive Guide LPs**) with strict **server-side Engaged-Scroll Filtering** (`>= 60%` scroll OR `>= 45s` active time OR `/pricing` / `/compare` view—**hard-excluding `< 15s` bouncers**). Only verified high-engagement buyers enter your **Google RLSA (`+40% to +80%` bid modifiers)** and **14/45-day cross-channel YouTube/LinkedIn/Meta proof pools**, converging on an **instant-booking Demo LP** whose **CRM Stage 2 SQO & Closed-Won values** feed back via **Google Offline Conversion Tracking (`gclid`/`gbraid`/`wbraid`)** so Smart Bidding optimizes for revenue rather than raw clicks.

### ACV & Motion Calibration

| ACV Band & Motion | Stage 1 Intent Ladder Focus | Behavioral Gate Strictness | Stage 2 RLSA Modifier Range | Primary OCT Bidding Progression |
| :--- | :--- | :--- | :---: | :--- |
| **SMB / PLG (`$10K – $25K ACV`)** | `50%` Non-Brand Category + `50%` Mid-Funnel Problem/Template Queries | `>= 60%` scroll OR `>= 45s` active OR Tool Start (`< 15s` excluded) | `+40% – +60%` | Manual CPC -> Max Conv (`Qualified_Demo_or_PQL`) -> `tCPA` on SQO |
| **Mid-Market (`$25K – $75K ACV`)** | `55%` Non-Brand Category + `45%` Diagnostic/Framework Queries | `>= 60%` scroll OR `>= 45s` active OR `/pricing` / `/compare` (`< 15s` excluded) | `+50% – +75%` | Manual CPC -> `tCPA` (`Qualified_Demo_ICP`) -> `tROAS` on `Stage_2_SQO` |
| **Upper Mid-Market (`$75K – $120K+ ACV`)** | `45%` Non-Brand Category + `35%` Framework + `20%` Competitor | Same behavioral gate + ICP Firmographic Enrichment Layer (Vector/Clearbit) | `+60% – +80%` | Manual CPC w/ Bid Caps -> `Max Conv Value` on Value-Weighted `Stage_2_SQO` |

---

## 2. End-to-End Multi-Stage Architecture

```mermaid
flowchart LR
    subgraph S1["Stage 1: Google Search Intent Ladder"]
        Q1["Mid-Funnel Problem & Framework Queries\n(Exact & Tight Phrase STAGs\nSearch Partners OFF / Display OFF)"]
        Q2["Non-Brand Category & Competitor Terms\n(Commercial Software Modifiers\nStrict Negative Keyword Hygiene)"]
        LP1["Message-Matched Diagnostic /\nInteractive Guide LPs\n(Ungated Utility + Soft Email Capture)"]
    end

    subgraph GATE["Behavioral Gate via sGTM (First-Party Server Filter)"]
        BOUNCE["HARD EXCLUDE: < 15s Bouncers,\nBot Sessions & Career/Support Pages\n(Zero Retargeting Pixels Fired)"]
        QUAL["Engaged-Scroll Qualification Gate\n(>= 60% Scroll Depth OR\n>= 45s Active Time OR\n/pricing or /compare View)"]
    end

    subgraph S2["Stage 2: RLSA Boost & Multi-Channel Proof Loop"]
        RLSA["Google Search RLSA (+40% to +80%)\n(Observation Boost on BOFU +\nTargeting-Only on Broad Terms)"]
        XCHAN["14d Hot & 45d Warm Proof Pools\n(YouTube Product Demo Videos +\nLinkedIn & Meta ROI Case Cards)"]
        EMAIL["Behavioral Email Drip (MAP)\n(4-Touch Topic-Matched Nurture\nfor Identified Diagnostic Leads)"]
    end

    subgraph S3["Stage 3: Instant-Booking Closure & OCT Revenue Loop"]
        LP2["Instant-Booking Demo LP\n(3-4 Enriched Fields + Mandatory SRA +\nLive AE Calendar Modal)"]
        CRM["CRM Pipeline & Revenue Truth\n(Stage 2 SQO Expected ACV +\nClosed-Won ARR)"]
        OCT["Google Offline Conversion Tracking\n(gclid / gbraid / wbraid + SHA-256 Email\nTrains Smart Bidding on Pipeline)"]
    end

    Q1 --> LP1
    Q2 --> LP1
    Q2 -- "Direct Commercial Intent" --> LP2
    LP1 --> BOUNCE
    LP1 --> QUAL
    QUAL -- "sGTM Filtered Pool" --> RLSA
    QUAL -- "sGTM Filtered Pool" --> XCHAN
    LP1 -- "Optional Diagnostic Email" --> EMAIL
    RLSA --> LP2
    XCHAN --> LP2
    EMAIL --> LP2
    LP2 --> CRM
    CRM --> OCT
    OCT -. "Value-Based Smart Bidding\n(tCPA / Max Conv Value on SQO)" .-> Q2
    OCT -. "Value-Based Smart Bidding\n(Trains Mid-Funnel Expansion)" .-> Q1
    CRM -. "Suppress Booked Demos,\nOpen Opps & Customers" .-> XCHAN
```

---

## 3. Machine-Readable Agent Execution Spec (`YAML`)

```yaml
playbook_id: "PB-05"
name: "Google Search Intent Ladder to Engaged-Scroll Segmentation and RLSA Multi-Channel Closure"
status: "PROVEN"
version: "2.2"
autonomy_level: "L3_SUPERVISED_ORCHESTRATION"
gtm_motions: ["mid_market_sales_led", "high_velocity_smb", "plg_pls"]
acv_band_usd:
  min: 10000
  target: 45000
  max: 120000

search_hygiene_invariants:
  search_partners: false
  display_network_expansion: false
  auto_apply_recommendations: false
  broad_match_without_rlsa_or_oct_sqo: false
  shared_negative_lists:
    - "NEG_Jobs_Careers_Salary"
    - "NEG_Academic_Free_Templates_DIY"
    - "NEG_Existing_Customer_Support_Login"
    - "NEG_Brand_Isolation"
  hard_suppressions:
    - "SUPP_Active_Customers"
    - "SUPP_Open_Opportunities"
    - "SUPP_Recent_Demo_30d"
    - "SUPP_Competitors"
    - "SUPP_Disqualified_SubICP"

stages:
  stage_1_search_intent_ladder:
    campaign_tiers:
      - tier: "mid_funnel_problem_framework"
        match_types: ["exact", "tight_phrase"]
        ad_group_structure: "STAG_3_to_8_keywords_per_intent_cluster"
        destination_lp: "/lp/diagnostic-[cluster]"
        lp_archetype: "diagnostic_interactive_guide"
      - tier: "non_brand_category_commercial"
        match_types: ["exact", "tight_phrase"]
        ad_group_structure: "STAG_3_to_8_keywords_per_intent_cluster"
        destination_lp: "/lp/[category]-platform"
        lp_archetype: "high_intent_search_capture"
    weekly_str_audit:
      autonomous_negative_add: true
      criteria: "zero_icp_relevance OR click_cost > 1.5x_target_cpc_with_0_engaged_sessions"

  behavioral_gate_sgtm:
    enforcement_layer: "server_side_gtm_first_party"
    explicit_exclusions:
      active_time_seconds_lt: 15
      bot_or_headless_signature: true
      excluded_paths: ["/careers", "/login", "/support", "/docs/api-errors"]
    qualification_criteria:
      logic: "OR"
      rules:
        - metric: "scroll_depth_pct"
          operator: ">="
          value: 60
        - metric: "active_engaged_time_seconds"
          operator: ">="
          value: 45
        - metric: "page_path_matches"
          operator: "IN"
          values: ["/pricing", "/compare/*", "/security", "/demo"]
    filtered_event_name: "Engaged_ICP_Evaluator_Qualified"
    downstream_pools:
      - platform: "google_ads_rlsa"
        audience_name: "PB05_Engaged_Searchers_45d"
        membership_days: 45
      - platform: "youtube_remarketing"
        audience_name: "PB05_YT_Engaged_14d_45d"
        windows_days: [14, 45]
      - platform: "linkedin_matched_audience"
        audience_name: "PB05_LI_Engaged_ICP_Layer_45d"
        firmographic_overlay: "icp_company_size_and_function"
      - platform: "meta_custom_audience"
        audience_name: "PB05_Meta_Engaged_14d_45d"
        windows_days: [14, 45]

  stage_2_rlsa_and_multichannel_closure:
    google_search_rlsa:
      observation_campaigns: ["non_brand_category_commercial", "competitor_comparison"]
      bid_modifier_range_pct: ["+40%", "+80%"]
      targeting_only_rlsa_campaign:
        enabled: true
        keywords: "broader_mid_funnel_and_category_research_terms"
        audience_restriction: "PB05_Engaged_Searchers_45d ONLY"
    cross_channel_retargeting:
      tier_1_hot_days_1_14:
        channels: ["youtube_in_stream", "linkedin_video_and_single_image", "meta_feed_and_reels"]
        creative_angles: ["60s_live_product_demo_video", "quantified_roi_case_card", "competitor_migration_proof"]
        freq_cap_7d_per_channel: 3
        destination_lp: "/lp/demo-instant"
      tier_2_warm_days_15_45:
        exclude_audience: "tier_1_hot_days_1_14"
        channels: ["youtube_in_stream", "linkedin_tla_and_carousel", "meta_feed"]
        creative_angles: ["customer_teardown_video", "g2_peer_proof", "interactive_sandbox_invite"]
        freq_cap_7d_per_channel: 2
        destination_lp: "/lp/demo-instant"
    behavioral_email_drip:
      trigger: "identified_via_diagnostic_tool_or_known_map_cookie AND no_demo_booked"
      cadence_days: [0, 3, 7, 14]
      touches:
        - day: 0
          content: "Personalized diagnostic result summary + benchmark delta"
        - day: 3
          content: "90-second annotated product workflow video solving exact flagged bottleneck"
        - day: 7
          content: "Peer customer ROI breakdown + 1-click architecture comparison"
        - day: 14
          content: "Direct 15-min live walkthrough slot with Solutions Engineer"
      exit_on: ["demo_booked", "open_opp", "unsubscribe"]

  stage_3_instant_demo_and_oct_loop:
    destination_lp: "/lp/demo-instant"
    lp_archetype: "high_intent_instant_booking_capture"
    form_fields_visible: ["work_email", "full_name", "company_size_or_stack", "sra_how_did_you_hear"]
    enrichment_realtime: true
    instant_scheduler: "chili_piper_or_revenuehero_or_default"
    speed_to_lead_unbooked_sla_minutes: 5
    google_oct_pipeline:
      identifiers_captured: ["gclid", "gbraid", "wbraid", "sha256_work_email", "sha256_phone"]
      upload_cadence: "daily_automated_api"
      conversion_actions:
        - name: "OCT_Qualified_Demo_Booked_ICP"
          primary_for_bidding: "phase_1_until_30_sqos_per_month"
          value_type: "static_tier_proxy"
        - name: "OCT_Stage_2_SQO_Pipeline"
          primary_for_bidding: "phase_2_scale_target"
          value_formula: "expected_acv * segment_historical_win_rate"
        - name: "OCT_Closed_Won_Revenue"
          primary_for_bidding: "value_adjustment_and_roas_calibration"
          value_formula: "actual_contract_arr"
      smart_bidding_graduation_gate:
        min_monthly_oct_conversions: 30
        transition_path: "manual_cpc -> max_conversions_with_tcpa -> max_conversion_value_troas"

budget_split_pct:
  stage_1_non_brand_and_midfunnel_search: 55
  stage_2_rlsa_boost_and_targeting_search: 15
  stage_2_youtube_linkedin_meta_retargeting: 25
  stage_3_hot_capture_remarketing_and_cro_reserve: 5

circuit_breakers:
  - name: "gclid_or_oct_drop_halt"
    condition: "gclid_capture_rate < 85% OR synthetic_qa_failures >= 2"
    action: "freeze_smart_bidding_changes + alert_revops_p1"
  - name: "bouncer_surge_guard"
    condition: "under_15s_bounce_rate > 65% over 250 clicks in any STAG"
    action: "auto_pause_ad_group + trigger_str_and_lp_speed_audit"
  - name: "dq_rate_protection"
    condition: "rolling_14d_sales_dq_rate > 40%"
    action: "exclude_offending_keywords + revert_oct_bidding_guardrail"

hitl_approval_gates:
  - "Switching bidding strategy (e.g., Manual CPC -> tCPA or tROAS)"
  - "Launching net-new Diagnostic LP tools or modifying OCT Expected ACV weights"
  - "Scaling monthly search budget > 15%"
```

---

## 4. Stage-by-Stage Execution Playbook

### Stage 1: Google Search Intent Ladder (`55%` of Budget)

Structure Google Search as **Single-Theme Ad Groups (STAGs)** of `3–8` tightly related Exact and Phrase match keywords—never bloated 50-keyword buckets—with `Search Partners = OFF` and `Display Network = OFF`:

1. **Rung 1 — Mid-Funnel Problem & Framework Queries (`35%–45%` of Search Spend):**
   - Target high-volume operational bottleneck searches where buyers are actively diagnosing pain before locking a vendor shortlist (e.g., `"how to automate soc2 evidence collection"`, `"snowflake warehouse cost optimization framework"`, `"multi-entity revrec reconciliation checklist"`).
   - **Never send Rung 1 queries to a cold `/demo` form.** Route them to a **message-matched Diagnostic / Interactive Guide LP** (e.g., 60-second interactive maturity grader, live cost calculator, or structured teardown blueprint) that delivers immediate ungated value while earning `>= 60%` scroll depth and `>= 45s` active reading time.
2. **Rung 2 — Non-Brand Commercial Category & Competitor Terms (`55%–65%` of Search Spend):**
   - Target explicit software-buying modifiers (`software`, `platform`, `tool`, `solution`, `pricing`, `[competitor] alternative`, `vs [competitor]`).
   - Route directly to a message-matched **Commercial Capture LP** or **Competitor Comparison LP** with an embedded interactive product preview and elevated instant-booking form.
3. **Autonomous Weekly Search Terms Report (STR) Hygiene:**
   - Maintain 4 shared negative keyword lists (`Jobs/Salary`, `Free/DIY/Academic`, `Support/Login`, `Brand Isolation`). Every Monday, the Search QA agent flags and auto-negates any query spending `> 1.5x` target CPC with `0` engaged sessions (`< 15s` bounce).

---

### Behavioral Gate: Server-Side Engaged-Scroll Segmentation (`sGTM`)

**The Critical Difference Between Amateur and Pro Retargeting:** Default Google Ads, Meta, and LinkedIn pixels fire on `PageView` at `t = 0.2s`—meaning a distracted user who clicks your ad by mistake and hits Back in `4 seconds` gets chased across the internet for 90 days.

**Implement the Server-Side Engagement Filter in sGTM:**
1. **Hard Exclusion of `< 15s` Bouncers & Non-Buyer Traffic:**
   - Do **NOT** fire retargeting pool events on raw `page_view`.
   - Deploy a lightweight first-party engagement timer + scroll observer (`IntersectionObserver`) that tracks **active tab focus time** (pausing when the browser tab is backgrounded) and vertical scroll depth.
   - Any session exiting in **`< 15 seconds`**, failing bot/Turnstile heuristics, or landing on `/careers`, `/login`, or `/support` is **explicitly dropped at the sGTM server container**—zero remarketing signals leave your domain.
2. **Qualifying Event (`Engaged_ICP_Evaluator_Qualified`):**
   - Fire the server-side `Engaged_ICP_Evaluator_Qualified` event **once per session** the moment a visitor clears **ANY** of these three thresholds (provided `active_time >= 15s`):
     - **`>= 60%` Scroll Depth** on a Diagnostic / Interactive Guide / Category LP, **OR**
     - **`>= 45 seconds` Active Engaged Time** (tab in focus + pointer/scroll activity), **OR**
     - **High-Intent Page View** (`/pricing`, `/compare/*`, `/security`, or `/demo` non-converter).
3. **Simultaneous Multi-Platform Pool Population (via sGTM):**
   - Fan out `Engaged_ICP_Evaluator_Qualified` server-side to populate four clean, bouncer-free audiences simultaneously:
     - **Google Ads RLSA Pool** (`PB05_Engaged_Searchers_45d` — requires `1,000+` active users for Search RLSA; seed via Stage 1 + Organic Blog high-intent traffic if volume is ramping).
     - **YouTube Remarketing Pool** (`14d` Hot / `45d` Warm).
     - **LinkedIn Website Retargeting Pool** (layered strictly with **ICP Company Size + Job Function/Seniority** so non-ICP readers are suppressed).
     - **Meta Custom Audience** (`14d` Hot / `45d` Warm, deduplicated via `event_id`).

---

### Stage 2: RLSA Boost (`+40% to +80%`) & 14/45-Day Cross-Channel Closure (`40%` of Budget)

1. **Google Search RLSA Loop (`+40% to +80%` Bid Modifiers):**
   - **Observation Mode Boost:** Attach `PB05_Engaged_Searchers_45d` across all Non-Brand Category and Competitor campaigns with a **`+40%` to `+80%` bid modifier** (or feed as high-priority Audience Signal under Value-Based Smart Bidding). When an engaged Diagnostic reader returns to Google 9 days later searching `"[category] pricing"` or `"[competitor] vs [brand]"`, you outbid every competitor for Position `#1`.
   - **Targeting-Only RLSA Expansion Campaign:** Run a dedicated Search campaign restricted **exclusively** (`Targeting` mode) to `PB05_Engaged_Searchers_45d` bidding on broader, high-volume category/problem keywords that would be unprofitable for cold traffic—harvesting returning researchers at `2x–3.5x` higher CVR.
2. **14/45-Day Cross-Channel Product Demo & ROI Surround Sound:**
   - **Days 1–14 (Hot Proof Window — `<= 3` imp/wk/channel):**
     - **YouTube In-Stream/Shorts:** `45s–60s` live annotated product demo showing the *exact* workflow from their Stage 1 Diagnostic LP (`"Saw our SOC 2 benchmark? Watch how teams automate evidence collection in 90 seconds"`).
     - **LinkedIn (ICP-Layered) & Meta (`4:5` / `9:16`):** Side-by-side ROI proof cards, verified G2 switcher quotes, and direct `"Book Your Live Walkthrough"` ads.
   - **Days 15–45 (Warm Conviction Window — Exclude `1–14d` Hot Pool, `<= 2` imp/wk):**
     - Customer implementation teardown videos, transparent pricing/onboarding roadmaps, and interactive sandbox invites.
3. **Behavioral Email Drip (For Identified Diagnostic/Guide Leads):**
   - Visitors who optionally enter their work email on the Stage 1 Diagnostic/Interactive Guide LP to export their PDF scorecard or benchmark report enter a **4-touch behavioral email sequence** (`Day 0`, `Day 3`, `Day 7`, `Day 14`) dynamically branched by their diagnostic score/bottleneck—auto-exiting the second they book a demo or enter an open opportunity.

---

### Stage 3: Instant-Booking Demo LP & Google OCT Revenue Feedback (`5%` Direct + Full Loop)

1. **Frictionless Instant-Booking Demo LP (`/lp/demo-instant`):**
   - All Stage 2 RLSA clicks, Hot Retargeting ads, and Behavioral Email CTAs converge on `/lp/demo-instant` (or cluster-matched slot variants).
   - **3–4 visible fields** (`Work Email`, `Full Name`, `Primary Stack/Goal`, mandatory open-text SRA `"How did you hear about us?"`) backed by real-time enrichment (Clearbit/Apollo/Clay) -> **Instant Live AE Calendar Modal** (Chili Piper / RevenueHero / Default).
   - Any ICP submitter who exits before picking a calendar slot triggers a **`< 5-minute` SDR Speed-to-Lead rescue alert** in Slack.
2. **Google Offline Conversion Tracking (OCT) — Training Smart Bidding on Pipeline, Not Clicks:**
   - Persist `gclid`, `gbraid`, and `wbraid` in first-party `90-day` server cookies + hidden form fields -> write to CRM Lead & Opportunity records.
   - Automate daily CRM-to-Google Ads API uploads (via native Salesforce/HubSpot connector, Hightouch, or Zapier/Workato) firing three progressive offline events:
     1. **`OCT_Qualified_Demo_Booked_ICP` (Day 0–2):** Fires *only* when `ICP_Fit = True` AND a calendar slot is booked (excludes students, competitors, and sub-ICP junk). Used as Primary bidding goal *only* while monthly Stage 2 SQOs are `< 30/mo`.
     2. **`OCT_Stage_2_SQO_Pipeline` (Day 7–30 — Primary Bidding Signal at Scale):** Fires when AE accepts and qualifies Stage 2 Opportunity, passing **Dynamic Conversion Value = `Expected_ACV × Segment_Win_Rate`** (e.g., `$50,000 × 0.25 = $12,500`). Transitions Google Search from `Manual CPC` -> `tCPA` -> **`Max Conversion Value (tROAS)`**.
     3. **`OCT_Closed_Won_Revenue` (Day 30–90):** Uploads actual Closed-Won ARR via `Conversion Adjustment` / secondary value tracking to calibrate quarterly segment win-rate priors and prove true ROAS.

---

## 5. Full-Stack Landing Page, Design, Tone & Tracking Contract

### A. Dual-LP Message-Match & Scent Continuity Architecture

| Funnel Stage | LP Archetype & URL | Exact Lexical Mirror Rule | Form & Navigation Policy | Target LP CVR |
| :--- | :--- | :--- | :--- | :---: |
| **Stage 1 (Mid-Funnel Search)** | **Diagnostic / Interactive Guide LP** (`/lp/diagnostic-[cluster]`) | Query `"snowflake cost optimization"` -> H1: `"Calculate Your Snowflake Compute Waste in 60 Seconds"` | Stripped top nav (Logo + Trust Pill); **Ungated interactive diagnostic** (optional 1-field work email for PDF export + secondary `"Skip to Live Demo"` link). | **`45%–65%` Engaged Gate Pass** (`8%–18%` Diagnostic Completion) |
| **Stage 3 (RLSA & Retargeting Closure)** | **Instant-Booking Demo LP** (`/lp/demo-instant`) | Returning searcher / retargeting ad -> H1 echoes exact pain + proof: `"Cut Snowflake Compute Spend 38% — See It Live on Your Schema"` | Stripped top nav; Z-pattern elevated form card (`3–4` fields + Mandatory SRA + Isolated CTA `"Pick a Live 20-Min Slot"` -> Instant Calendar Modal). | **`8%–16%` (RLSA)** / **`5%–10%` (Retargeting)** |

### B. Stage 1 & Stage 3 LP Wireframe Guardrails

- **Stage 1 Diagnostic LP Blocks:** *(1)* Split Hero (Query-mirrored H1 + interactive calculator/diagnostic widget above the fold—zero wall of text); *(2)* Live Benchmark Visualization contrasting user inputs against anonymized ICP median; *(3)* 3-Step Annotated UI Solution Preview showing how the platform fixes the exact gap; *(4)* Peer Proof Card + Soft Split CTA (`"Email My Full Scorecard"` OR `"Book a 20-Min Live Walkthrough"`).
- **Stage 3 Instant-Booking LP Blocks:** *(1)* Zero-Leakage Z-Pattern Hero (H1 + 3 outcome bullets + 6 monochrome ICP logos left; Elevated 4-field form card right with microcopy `"Live AE calendar on next screen • Zero generic slide decks"`); *(2)* 3-Metric Proof & Compliance Strip (`SOC 2 Type II`, `ISO 27001`, median go-live days); *(3)* 3 Alternating Cropped Product UI Screenshots; *(4)* Native Integrations Grid; *(5)* Objection-Crushing FAQ Accordion (Pricing, IT Lift, Security, Migration).

### C. Design, Color & Tone Token Contract

| Design / Copy Dimension | Machine-Enforceable Contract Rule |
| :--- | :--- |
| **Single Dominant CTA Isolation** | Reserve **1 high-contrast action hex** (`1%–3%` screen area, `>= 7.0:1` button-text contrast, `>= 3.0:1` vs. card surface) **exclusively** for Primary Submit / Run Diagnostic / Pick Slot buttons. Never reuse CTA color on icons, checkmarks, or badges. |
| **Surface & Typography Hygiene** | Light mode default (`#FFFFFF` canvas, `#F8FAFC` form card, `#0F172A` primary ink, `#475569` muted ink, `>= 4.5:1` WCAG AA) for Ops/Finance/Enterprise; Dark mode (`#090D16` / `#111827`) allowed for Dev/Infra/Security. Max prose width `62ch`, `LCP < 2.0s` mobile & desktop, `CLS < 0.1`. |
| **Product-UI-First Rule** | Zero stock photos, zero abstract 3D blobs. Every LP displays real cropped product UI or an interactive diagnostic output. |
| **VoC Tone & Claim-to-Proof** | Follow `[Action Verb] + [Concrete Bottleneck] + [Quantified Outcome] + [Without Primary Fear]`. Ban `"AI-powered end-to-end platform"`, `"seamless"`, `"supercharge"`. Every numeric claim links to a verified `claim_id` paired with proof within 1 viewport scroll. |

### D. Server-Side Tracking & Synthetic QA Contract

- **sGTM Custom First-Party Subdomain (`https://metrics.yourdomain.com`):** Sets HTTP-only `90-day` first-party cookies for `gclid`, `gbraid`, `wbraid`, `li_fat_id`, `fbclid`, and UTMs (`first_touch` write-once + `most_recent` overwrite).
- **Consent Mode v2 Compliance:** Default denied in EEA/UK until CMP consent granted; Enhanced Conversions for Leads (SHA-256 hashed email + phone) enabled alongside `gclid`/`gbraid`/`wbraid` to maximize iOS Safari and cross-device match rates (`>= 90%`).
- **Hourly Synthetic Canary QA:** Headless Playwright monitor runs two automated tests every 60 minutes:
  1. *Bouncer Test:* Lands with `?gclid=QA_BOUNCE_01`, exits at `5 seconds` -> asserts **`0` retargeting events** fired in sGTM logs.
  2. *Engaged + Submit Test:* Lands with `?gclid=QA_PASS_01`, scrolls `75%` + waits `48s` -> asserts `Engaged_ICP_Evaluator_Qualified` fires -> submits test demo -> asserts `gclid` populates CRM Lead + OCT staging queue within `60s`.

---

## 6. Budget Split & Directional Benchmarks

### Monthly Budget Allocation Blueprint

| Funnel Stage / Channel | Budget Share | Starter Tier (`$15K/mo`) | Scale Tier (`$60K/mo`) | Primary Optimization KPI |
| :--- | :---: | :---: | :---: | :--- |
| **Stage 1: Non-Brand Category + Mid-Funnel Problem Search** | `55%` | `$8,250` | `$33,000` | Cost per Engaged ICP Session (`>= 60%` scroll / `45s`) & Direct SQOs |
| **Stage 2: Google Search RLSA (`+40–80%` Boost + Targeting)** | `15%` | `$2,250` | `$9,000` | RLSA Demo CVR Lift & Incremental CP-SQO |
| **Stage 2: Cross-Channel Retargeting (YouTube + LI + Meta)** | `25%` | `$3,750` | `$15,000` | View-Through + Click-Through Assisted SQOs & Demo Booking Lift |
| **Stage 3: Hot Remarketing (`1–14d`) & Modular LP CRO Reserve** | `5%` | `$750` | `$3,000` | Instant Calendar Book Rate (`>= 65%`) & Stage 2 SQO Rate |

### Directional Performance Benchmarks

| Stage & Metric | Underperforming (Fix Now) | Healthy Target Range | Top-Quartile Benchmark |
| :--- | :---: | :---: | :---: |
| **Stage 1: Under-15s Bouncer Exclusion Rate** | `> 55%` bouncing `< 15s` | `20% – 40%` excluded cleanly | `< 20%` bouncing |
| **Stage 1: Behavioral Gate Pass Rate (`>= 60%` Scroll / `>= 45s`)** | `< 25%` of clicks | `38% – 55%` of clicks | `60%+` of clicks |
| **Stage 1: Mid-Funnel Diagnostic Completion Rate** | `< 6%` | `10% – 20%` | `25%+` |
| **Stage 2: RLSA Returning Searcher Demo CVR vs. Cold Search** | `< 1.5x` | `2.0x – 3.2x` | `3.5x+` |
| **Stage 2: Behavioral Email Drip Click-to-Demo Conversion Rate** | `< 1.5%` | `3.0% – 6.5%` | `8.0%+` |
| **Stage 3: Instant-Booking Demo LP CVR (Non-Brand + RLSA)** | `< 4.0%` | `6.5% – 12.0%` | `14.0% – 18.0%` |
| **Stage 3: Qualified Form -> Instant AE Calendar Booked %** | `< 50%` | `65% – 80%` | `85%+` |
| **Stage 3: Demo Booked -> Stage 2 SQO Qualification Rate (Post-OCT)** | `< 28%` | `42% – 58%` | `60%+` |
| **Full-Funnel: Blended Pipeline-to-Spend Ratio (90d)** | `< 3.5x` | `5.0x – 8.5x` | `10.0x+` |

---

## 7. Kill / Iterate / Scale Decision Rules

| Review Window | Condition / Trigger | Decision | Exact Action |
| :--- | :--- | :--- | :--- |
| **Day 7–14 (Search Hygiene & Gate)** | Any STAG has `< 15s` bounce rate `> 60%` OR Behavioral Gate Pass Rate `< 25%` after `200` clicks | **ITERATE KEYWORDS / LP** | Mine STR for hidden non-commercial intent (add negatives); check mobile LCP (`< 2.0s`); tighten `H1` verbatim match to exact top 3 search queries. |
| **Day 14 (Tracking Circuit Breaker)** | `gclid`/`gbraid`/`wbraid` capture rate on CRM Demo Leads `< 85%` OR sGTM firing on `< 15s` bounces | **HARD CIRCUIT BREAKER** | Pause Smart Bidding transitions immediately; fix sGTM server cookie persistence and `active_time >= 15s` guard before scaling spend. |
| **Day 30 (CRO & RLSA Gate)** | Strong Stage 1 Engagement (`>= 40%` gate pass) BUT Stage 3 Demo LP CVR `< 4.0%` OR Instant Calendar Book `< 55%` | **ITERATE LP & ROUTING** | Simplify Demo LP form to `3–4` visible fields, swap generic `"Request Demo"` CTA to `"Pick Your 20-Min Live Walkthrough"`, verify Chili Piper/RevenueHero enrichment fallback. |
| **Day 45 (OCT Bidding Graduation)** | `>= 30` CRM `OCT_Stage_2_SQO_Pipeline` conversions uploaded in trailing 30d with `>= 90%` match rate and DQ rate `< 30%` | **GRADUATE TO VALUE BIDDING** | Transition Tier 1 Non-Brand Search from Manual CPC / `tCPA` to **`Max Conversion Value (tROAS)`** optimizing strictly on `Stage_2_SQO` Expected ACV value. |
| **Day 60 (Pipeline Scale Gate)** | Blended CP-SQO `<=` target (`>= 5x` Pipeline-to-Spend), RLSA CVR `>= 2.0x` cold baseline, and Impression Share `< 75%` | **SCALE (`+25%–35%`)** | Increase Stage 1 Non-Brand + RLSA budgets, clone winning Diagnostic LP template for the next 3 adjacent problem-query clusters, and add Competitor STAGs. |
| **Day 60–90 (Cluster Kill Gate)** | Any Mid-Funnel Problem STAG delivers `< 2.0x` assisted + direct pipeline after 2 LP/creative iterations AND `> 45%` Sales DQ rate | **KILL CLUSTER** | Pause offending problem cluster; reallocate spend to top-performing Non-Brand Category + RLSA clusters and reinvest creative budget into `PB-04` or `PB-06`. |

---

## 8. Failure Modes, Anti-Patterns & Remediations

1. **Retargeting Pool Poisoning (`< 15s` Bouncers Included):** Firing Google/Meta/LinkedIn retargeting pixels on raw `PageView` inflates audience size with accidental mobile clicks, job applicants, and bots—driving up retargeting CPMs and collapsing RLSA conversion rates. *Fix:* Enforce the `active_time >= 15s` exclusion and `>= 60%` scroll / `>= 45s` active gate strictly inside **sGTM** before any remarketing tag fires.
2. **Training Google Smart Bidding on Unqualified Form Fills:** Setting a raw `"Thank You Page"` form submit as Google Ads' Primary conversion action causes Smart Bidding to hunt for the cheapest form fillers (students, agencies, micro-SMBs), cratering Demo-to-SQO rates to `< 18%`. *Fix:* Remove raw form submits from Primary bidding; feed **ICP-Enriched Qualified Bookings** (Fast Loop) and graduate to **Value-Weighted `Stage_2_SQO` OCT** at `30+` monthly SQOs.
3. **Leaving Google Search Partners, Display Expansion, or Auto-Apply ON:** Google silently shifts `15%–35%` of Search budget into low-quality syndicated search sites and broad-match tangents that generate click-farm bounces. *Fix:* Lock `Search Partners = OFF`, `Display Network = OFF`, and `Auto-Apply Recommendations = OFF` as immutable agent invariants verified daily via API.
4. **Sending Mid-Funnel Problem Queries to a Cold `"Book a Demo"` Wall:** A buyer searching `"soc2 audit evidence checklist"` is not ready for a 30-minute sales discovery call; forcing a hard demo wall drives an `88%` bounce rate and wastes `$18/click`. *Fix:* Route Rung 1 problem queries strictly to ungated **Diagnostic / Interactive Guide LPs**, harvest engagement via sGTM, and close them 7–30 days later through RLSA and retargeting proof.
5. **Broken `gclid` Persistence Across Subdomains or Multi-Session Returns:** A buyer clicks a Google ad on `www.domain.com/lp/diagnostic`, clicks to `app.domain.com` or returns 12 days later via direct URL, and `gclid` is lost—blinding OCT uploads. *Fix:* Store `gclid`, `gbraid`, and `wbraid` in a root-domain first-party server cookie (`Domain=.yourdomain.com`, `90-day` TTL) via sGTM and copy into both hidden form fields and Enhanced Conversions (SHA-256 email).
6. **RLSA Audience Below Google's Minimum Search Size (`< 1,000` Active Users):** Small niche B2B sites build a tight `14-day` RLSA list of only `400` users, causing Google Search RLSA to silently serve zero impressions. *Fix:* Use a `45-day` membership duration for Search RLSA (`PB05_Engaged_Searchers_45d`), combine paid + organic engaged visitors meeting the exact same sGTM scroll/time gate, and supplement with CRM Customer Match lists (`>= 1,000` matched contacts).

---

## Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nExact/phrase BOFU search"]
    L2["Level 2: Advanced\nEngagement-gated RLSA"]
    L3["Level 3: Expert\nValue-weighted OCT bidding"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Exact and phrase match on high-intent terms with tight negatives and message-matched pages. | Search account; landing pages. | Conversions tracked to CRM. |
| **2. Advanced** | Engaged-scroll gate audiences, RLSA bid layers, cross-channel proof retargeting. | sGTM; audiences. | Offline conversions flow daily. |
| **3. Expert** | Value-weighted offline conversion bidding on SQO and revenue; PMax only per PB-30. | Revenue-loop imports. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

---

## Related Playbooks & Templates

- **Foundations:** [Demand Creation vs. Demand Capture](../01-foundations/01-demand-creation-vs-capture.md) | [Unit Economics & Reverse Funnel Math](../01-foundations/04-unit-economics-funnel-math.md)
- **GTM Motions:** [High-Velocity SMB & Inbound SaaS](../02-gtm-motions/03-high-velocity-smb-inbound.md) | [PLG & Product-Led Sales](../02-gtm-motions/02-plg-and-product-led-sales.md)
- **Core Methodologies:** [CRO & Split-Funnel Conversion Architecture](../03-core-methodologies/06-cro-and-conversion-architecture.md) | [Full-Stack Agentic Demand Systems](../03-core-methodologies/07-full-stack-agentic-demand-systems.md) | [Multi-Channel Paid Funnels & Orchestration](../03-core-methodologies/08-multi-channel-paid-funnels-and-orchestration.md) | [High-Traffic B2B Acquisition Engines](../03-core-methodologies/09-high-traffic-b2b-acquisition-engines.md) | [Landing Pages, Design/Tone & Tracking](../03-core-methodologies/10-landing-pages-tracking-and-message-match.md)
- **Measurement & SOPs:** [Split-Funnel Pipeline Analytics & SLAs](../04-measurement-and-analytics/03-pipeline-analytics-and-slas.md) | [Lead Routing & Speed-to-Lead SOP](../05-sops/05-lead-routing-and-speed-to-lead-sop.md) | [Full-Funnel Google & Multi-Channel Setup SOP](../05-sops/06-full-funnel-google-multichannel-setup-sop.md)
- **Templates:** [UTM & Campaign Taxonomy](../06-templates/05-utm-and-campaign-taxonomy.md) | [Full-Stack Multi-Channel Funnel & LP Blueprint](../06-templates/08-multichannel-funnel-and-lp-blueprint.md)
- **Companion Agent Playbooks:** [PB-04: LinkedIn Thought Leader Waterfall & ABX Harvest](./04-linkedin-thought-leader-to-search-and-abx-harvest.md) | [PB-06: Live Teardown Workshop Conversion Waterfall](./06-webinar-and-live-workshop-conversion-waterfall.md)
