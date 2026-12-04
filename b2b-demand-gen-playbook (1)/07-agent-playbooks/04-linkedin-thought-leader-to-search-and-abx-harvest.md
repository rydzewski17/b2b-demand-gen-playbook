# `[PROVEN]` PB-04: LinkedIn Thought Leader Waterfall → Buying-Committee Saturation → Hand-Raiser Harvest

> **Status:** `[PROVEN]` | **Playbook ID:** `PB-04` | **GTM Motions:** Enterprise ABM, Mid-Market Sales-Led & Hybrid ABX (`$30K – $350K+ ACV`) | **Primary Owner:** Head of Demand Gen / Paid Media Lead + RevOps + ABX Pod | **Recommended Autonomy:** `L3` Multi-Layer Supervised Orchestration | **Min Monthly Budget:** `$15K – $60K+/mo` (`>= 400` Named Tier 1/2 Accounts) | **Category:** ABM & Enterprise | **Entry Level:** Advanced

---

## 1. Strategic Premise & Why Single-Touch LinkedIn Ads Fail

Most B2B teams run LinkedIn Ads backwards: they target cold enterprise accounts with a brand-page banner saying *"Book a Demo"* (`0.35%` CTR, `$18–$35` CPC, `0.4%` LP conversion rate) and conclude *"LinkedIn is too expensive."* The structural flaw is ignoring the **95–5 Rule** and **Buying-Committee Mechanics**:

1. **Brand Pages Are Ignored; Practitioners Trust Peers:** Executives and technical leaders scroll past corporate logos but stop for unvarnished, first-person posts from peer VPs, Founders, and Principal Architects. **Thought Leader Ads (TLAs)** and **ungated Document Carousels** routinely generate `2.5x–5x` higher engagement rates at `50%–70%` lower cost per engaged ICP impression than brand-page direct-response ads.
2. **One Champion Cannot Sign a `$75K+` Contract:** Even when one VP clicks an ad, B2B deals involve **5 to 11 stakeholders** (Economic Buyer, Technical Evaluator, InfoSec, Champion). Single-person retargeting leaves the rest of the committee cold—stalling deals in Stage 1 or losing them to status quo.
3. **LinkedIn Creates Demand; Search & Outbound Harvest It:** Warmed buying committees rarely click a LinkedIn ad to book a demo immediately. They type your brand or category into Google 10–30 days later—or reply to a hyper-relevant SDR/executive note referencing the exact operational bottleneck they just engaged with.

**PB-04 turns LinkedIn from an expensive direct-response channel into a closed-loop Account-Level Waterfall:** it uses zero-click Executive/SME TLAs and Document Carousels to surface surging Tier 1/2 accounts, saturates the *entire* buying committee with role-specific proof across LinkedIn, Google RLSA, YouTube, and Meta, and harvests declared intent through an executive-grade **"Custom Architecture Teardown / Executive Briefing"** landing page paired with signal-triggered outreach.

### ACV & Motion Calibration

| ACV Band & Segment | Target Account List Size | Stage 1 TLA Cadence | Buying-Committee Depth (Stage 2) | Primary Stage 3 Harvest Offer |
| :--- | :--- | :--- | :--- | :--- |
| **Mid-Market (`$30K – $75K ACV`)** | `1,000 – 3,000` Named Tier 1/2 Accounts | `3–4` SME/Exec TLAs + `2` Carousels/mo | 3 Role Tracks (Exec, Tech, Champion) | `"Custom 25-Min Architecture Teardown"` |
| **Enterprise (`$75K – $250K ACV`)** | `250 – 1,000` Named Tier 1/2 Accounts | `4–5` Exec/Architect TLAs + `2` Benchmarks/mo | 3 Role Tracks + 1:Few Vertical Proof | `"Executive Architecture & ROI Briefing"` |
| **Strategic ABM (`$250K+ ACV`)** | `50 – 250` Named Tier 1 Accounts | `5` Bespoke POV TLAs + Analyst/Peer Clips | Account-Clustered Committee Pods | `"Private C-Suite Working Session + Audit"` |

---

## 2. End-to-End Multi-Stage Architecture

```mermaid
flowchart LR
    subgraph S1["Stage 1: Cold ICP Thought Leader Waterfall"]
        TAL["Named Tier 1/2 ICP Accounts\n(CRM Target Account List\nLAN OFF + Expansion OFF)"]
        TLA["3-5 Executive / SME TLAs\n(First-Person POV + Trade-Offs\nZero-Click Feed Value)"]
        DOC["Ungated Document Carousels\n(6-10 Slide Architecture /\nBenchmark Breakdowns)"]
    end

    subgraph GATE["Behavioral Gate & Account Surge Engine"]
        ENG["LinkedIn Engagement Pool\n(>= 50% Carousel Swipes OR\n>= 50% Video Views OR\n>= 3 Account Engagements)"]
        SCORE["Warehouse / CRM Surge Gate\n(Account_Engagement_Score >= 60\nvia Company Engagement API +\n1P Site De-Anonymization)"]
    end

    subgraph S2["Stage 2: Full Buying-Committee Saturation"]
        EB["Economic Buyer Track\n(CFO / CRO / VP Fin:\nPayback Brief + TCO Proof)"]
        TE["Technical Evaluator Track\n(VP Eng / Architect / CISO:\nArchitecture + Security Sandbox)"]
        CH["Champion Track\n(Dir / Head of Ops:\nInternal Business Case Deck)"]
        RLSA["Google Search RLSA (+50% Boost)\n+ YouTube & Meta Air Cover\n(Synced via Reverse-ETL)"]
    end

    subgraph S3["Stage 3: Hand-Raiser Harvest & Revenue Loop"]
        LP["Hand-Raiser LP:\nCustom Architecture Teardown /\nExecutive Briefing (3-4 Fields + SRA)"]
        SDR["Value-First SDR / Exec Outreach\n(References Exact Theme Engaged\n< 2h SLA on Surge Spike)"]
        CRM["Instant AE Calendar -> Stage 2 SQO\n& Closed-Won Revenue Feedback\n(LinkedIn CAPI + Google OCT)"]
    end

    TAL --> TLA
    TAL --> DOC
    TLA --> ENG
    DOC --> ENG
    ENG --> SCORE
    SCORE --> EB
    SCORE --> TE
    SCORE --> CH
    SCORE --> RLSA
    EB --> LP
    TE --> LP
    CH --> LP
    RLSA --> LP
    SCORE -- "Exact Engaged Theme +\nBuying Committee Contacts" --> SDR
    SDR --> LP
    LP --> CRM
    CRM -. "Suppress Open Opps & Customers\nShift to Deal-Acceleration Proof" .-> TAL
    CRM -. "Offline Stage 2 SQO Value\n(LinkedIn CAPI + Google OCT)" .-> S2
```

---

## 3. Machine-Readable Agent Execution Spec (`YAML`)

```yaml
playbook_id: "PB-04"
name: "LinkedIn Thought Leader Waterfall to Buying-Committee Saturation and Hand-Raiser Harvest"
status: "PROVEN"
version: "2.1"
autonomy_level: "L3_SUPERVISED_ORCHESTRATION"
gtm_motions: ["enterprise_abm", "mid_market_sales_led", "hybrid_abx"]
acv_band_usd:
  min: 30000
  target: 85000
  max: 350000

targeting_invariants:
  audience_source: "crm_named_tier1_tier2_accounts"
  min_matched_accounts: 300
  linkedin_audience_network: false
  audience_expansion: false
  hard_suppressions:
    - "SUPP_Active_Customers"
    - "SUPP_Open_Opportunities_Stage2Plus"
    - "SUPP_Recent_Demo_30d"
    - "SUPP_Competitors"
    - "SUPP_Internal_Employees"

stages:
  stage_1_thought_leader_waterfall:
    objective: "zero_click_account_warming_and_intent_surfacing"
    channels: ["linkedin_thought_leader_ads", "linkedin_document_ads"]
    active_creatives:
      thought_leader_ads: { min: 3, max: 5, authors: ["CEO/Founder", "VP_Eng_or_CTO", "Lead_Practitioner_SME"] }
      document_carousels: { min: 2, max: 3, gated: false, slides: [6, 10] }
    bidding:
      strategy: "manual_cpc_or_engagement_cap"
      frequency_cap_per_member_7d: 3
    creative_rotation_days: 28

  behavioral_gate:
    gate_logic: "ANY_ENGAGEMENT_SIGNAL_AND_ACCOUNT_SURGE_SYNC"
    member_level_triggers:
      carousel_swipe_depth_pct: ">= 50"
      video_completion_pct: ">= 50"
      tla_click_or_reaction: true
    account_level_surge_gate:
      engaged_touches_30d: ">= 3"
      min_unique_engaged_members: 2
      warehouse_score_field: "Account_Engagement_Score"
      warehouse_score_threshold: ">= 60"
      scoring_weights:
        tla_deep_engagement: 15
        carousel_50pct_swipe: 20
        high_intent_web_visit: 25
        multi_role_member_bonus: 20
      decay_half_life_days: 21
    sync_destinations:
      - destination: "linkedin_matched_audience"
        pool_name: "PB04_S2_Surging_Accounts_45d"
        cadence: "daily_reverse_etl"
      - destination: "google_ads_customer_match_rlsa"
        pool_name: "PB04_S2_Surging_Accounts_RLSA"
        bid_modifier_pct: "+50"
        cadence: "daily_reverse_etl"
      - destination: "youtube_and_meta_custom_audiences"
        pool_name: "PB04_S2_AirCover_Committee_45d"
        cadence: "daily_reverse_etl"
      - destination: "crm_and_slack_abx_channel"
        webhook_event: "account_surge_tier1_triggered"
        payload_fields: ["account_id", "domain", "engagement_score", "top_engaged_theme", "engaged_titles"]

  stage_2_buying_committee_saturation:
    objective: "multi_threaded_committee_conviction_and_cross_channel_surround"
    window_days: 45
    role_segmented_tracks:
      - role_cluster: "economic_buyer"
        titles: ["CFO", "CRO", "COO", "CEO", "VP Finance", "SVP Operations"]
        creative_offer: "CFO Payback Brief & 12-Month TCO Model"
        destination_lp: "/lp/executive-briefing-roi"
      - role_cluster: "technical_evaluator"
        titles: ["CTO", "VP Engineering", "CISO", "Principal Architect", "Head of Infrastructure"]
        creative_offer: "Interactive Architecture & Security Sandbox (SOC2/SSO/API)"
        destination_lp: "/lp/architecture-teardown-sandbox"
      - role_cluster: "champion"
        titles: ["VP Operations", "Director", "Head of RevOps/Security/Data"]
        creative_offer: "Internal Business Case Deck & Peer Implementation Case Study"
        destination_lp: "/lp/architecture-teardown"
    cross_channel_amplifiers:
      google_search_rlsa:
        mode: "observation_on_bofu_and_targeting_on_midfunnel"
        bid_modifier: "+50%"
      youtube_air_cover:
        format: "45s_skippable_product_proof_and_customer_roi"
        freq_cap_7d: 2
      meta_air_cover:
        format: "4x5_and_9x16_founder_proof_and_case_card"
        audience_network: false
        freq_cap_7d: 3

  stage_3_hand_raiser_harvest:
    primary_lp: "/lp/architecture-teardown"
    lp_archetype: "retargeting_proof_and_executive_briefing"
    offer_framing: "Custom 25-Min Architecture Teardown or Executive Briefing (No Generic Slide Decks)"
    form_fields_visible: ["work_email", "full_name", "primary_bottleneck_select", "sra_how_did_you_hear"]
    instant_scheduling: true
    outbound_orchestration:
      trigger: "Account_Engagement_Score >= 60 AND no_open_opp"
      sla_hours: 4
      channel_sequence: ["personalized_email", "linkedin_exec_or_sdr_note", "voice_drop_optional"]
      mandatory_context_rule: "MUST reference exact engaged theme without creepy 'I saw you clicked our ad' surveillance language"

tracking_and_reward_loop:
  server_side_endpoint: "https://metrics.yourdomain.com"
  click_id_persistence_days: 90
  captured_ids: ["li_fat_id", "gclid", "gbraid", "wbraid", "fbclid", "utm_campaign", "utm_content"]
  offline_conversions:
    fast_loop: { event: "Qualified_Briefing_Booked_ICP", platforms: ["linkedin_capi", "google_oct", "meta_capi"] }
    core_loop: { event: "Stage_2_SQO_Value_Weighted", platforms: ["linkedin_capi", "google_oct"], value_formula: "expected_acv * segment_win_rate" }
    truth_loop: { event: "Closed_Won_ARR", platforms: ["linkedin_capi", "google_oct"] }
  synthetic_qa_interval_minutes: 60

budget_split_pct:
  stage_1_tla_and_carousels: 45
  stage_2_committee_saturation_linkedin: 30
  stage_2_google_rlsa_youtube_meta_aircover: 15
  stage_3_hand_raiser_harvest_retargeting: 10

circuit_breakers:
  - name: "tracking_failure_halt"
    condition: "synthetic_qa_consecutive_failures >= 2 OR li_capi_emq < 7.0"
    action: "auto_pause_stage2_and_stage3_harvest_campaigns + alert_revops_p1"
  - name: "non_icp_bleed_guard"
    condition: "weekly_target_account_impression_share < 85%"
    action: "audit_audience_expansion_and_pause_leaking_adset"
  - name: "sdr_saturation_throttle"
    condition: "surging_accounts_per_sdr_week > 25"
    action: "raise_warehouse_surge_threshold_from_60_to_75"

hitl_approval_gates:
  - "New executive TLA posts and SME POV scripts (brand/legal voice sign-off)"
  - "Net-new customer case study quotes or financial payback claims"
  - "Monthly budget shifts > 15% across stages"
```

---

## 4. Stage-by-Stage Execution Playbook

### Stage 1: Cold ICP Thought Leader Waterfall (`45%` of Budget)

**Objective:** Earn unforced executive and practitioner attention inside named Tier 1/2 accounts at low cost while generating clean behavioral signals that reveal *which* accounts are in active pain.

1. **Precision Account Targeting (Zero Leakage):**
   - Upload your CRM **Tier 1 + Tier 2 Target Account List** (`300–3,000` accounts) via daily Reverse-ETL (Census/Hightouch) or native CRM sync. Verify match rate `>= 75%`.
   - Layer strictly by **Job Function + Seniority** (or exact Job Titles for `< 1,000` accounts) across your 3 core buying-committee roles.
   - **Hard Switches:** `LinkedIn Audience Network (LAN) = OFF`, `Enable Audience Expansion = OFF`. Attach all 5 global suppression lists (`Active Customers`, `Open Stage 2+ Opps`, `Recent 30d Demos`, `Competitors`, `Employees`).
2. **The 3–5 TLA + Document Carousel Creative Mix:**
   - **3–5 Executive / SME Thought Leader Ads:** Sponsor organic LinkedIn posts published from personal profiles of your **CEO/Founder** (category economics & board-level trade-offs), **CTO/Principal Architect** (unvarnished system teardown & architecture mistakes), and **Head of Customer Engineering / SME** (concrete implementation lessons). Posts must deliver complete standalone value in-feed (zero-click) with **no hard CTA**—at most a subtle P.S. or comment link.
   - **2–3 Ungated Document Carousels (`6–10` slides, PDF upload):** Visual, high-contrast operational breakdowns (*"2026 [Category] TCO Benchmark Across 140 Teams"*, *"7-Step Migration Architecture Blueprint"*). Every slide ends with a visual cliffhanger pulling the buyer to swipe past Slide 4 (`>= 50%` swipe gate).
3. **Thematic Tagging for Downstream Orchestration:**
   - Tag every Stage 1 ad with a standardized `theme_tag` in `utm_content` and CRM campaign metadata (e.g., `theme=legacy-migration`, `theme=soc2-automation`, `theme=finops-cost-control`). This tag drives both Stage 2 creative matching and Stage 3 SDR outreach context.

---

### Behavioral Gate & Account Surge Engine (The Orchestration Hinge)

**Why This Gate Matters:** Raw impressions do not indicate buying readiness, and a single accidental mobile tap does not justify SDR outreach or multi-channel spend. The Behavioral Gate separates passive scrollers from accounts exhibiting **multi-touch buying-committee heat**.

1. **Native LinkedIn Engagement Retargeting Pool (Immediate Member/Account Signal):**
   - Build dynamic LinkedIn Engagement Retargeting audiences capturing members who cross any high-intent threshold within the trailing `45 days`:
     - **Document Ad Engagement:** `>= 50%` carousel swipe depth (or slide-level interaction).
     - **Video TLA Engagement:** `>= 50%` video completion on `45s–90s` SME/Founder clips.
     - **Account-Level Touch Threshold:** `>= 3` engaged touches (clicks, expands, reactions, comments, saves, company-page visits) originating from the same named Tier 1/2 company domain.
2. **Warehouse & CRM Surge Scoring (`Account_Engagement_Score >= 60`):**
   - Ingest **LinkedIn Company Engagement Report** data daily (via LinkedIn Marketing API, Fibbler, Factors.ai, Dreamdata, or Funnel.io) into your cloud warehouse (Snowflake/BigQuery) and join with first-party site activity (de-anonymized via Vector/RB2B/Warmly/Clearbit Reveal) and MAP email activity.
   - Compute a rolling 30-day decayed `Account_Engagement_Score` (21-day half-life):
     - TLA Expand / Click / Reaction = `+15 pts`
     - Ungated Carousel `>= 50%` Swipe = `+20 pts`
     - Organic / Direct High-Intent Site Visit (`/pricing`, `/compare/*`, `/security`) = `+25 pts`
     - **Multi-Role Bonus (`>= 2` distinct functions/titles engaging within 14 days)** = `+20 pts`
   - **Trigger Condition:** When `Account_Engagement_Score >= 60` AND `engaged_touches_30d >= 3` AND `no_open_opp`:
     - Write `ABX_Stage = "Surging_Stage2"` and `Top_Engaged_Theme` to CRM Account record.
     - Push account domain + enriched buying-committee work emails (hashed SHA-256) via daily Reverse-ETL to:
       1. **LinkedIn Matched Audience** (`PB04_S2_Surging_Accounts_45d`)
       2. **Google Ads Customer Match / RLSA** (`PB04_S2_Surging_Accounts_RLSA`)
       3. **YouTube & Meta Custom Audiences** (`PB04_S2_AirCover_Committee_45d`)
     - Fire structured Slack alert to `#abx-account-signals` for the assigned AE/SDR pod.

---

### Stage 2: Full Buying-Committee Saturation & Cross-Channel Air Cover (`45%` of Budget)

Once an account crosses `Account_Engagement_Score >= 60`, do **not** only retarget the one person who swiped the carousel. Expand ads across **every member of the buying committee** at that surging account for `45 days` using **role-segmented proof**:

| Buying Committee Role | LinkedIn Target Titles | Role-Specific Creative Asset | Primary Proof & Objection Neutralized | Dedicated Destination LP |
| :--- | :--- | :--- | :--- | :--- |
| **Economic Buyer** | CFO, CRO, COO, CEO, VP Finance | `45s` Executive ROI Video + Single-Image Payback Proof Card (`"4.2-Month Median Payback Across 60 Enterprise Deployments"`) | Hard TCO savings, vendor consolidation math, zero surprise implementation overrun | `/lp/executive-briefing-roi` |
| **Technical Evaluator** | CTO, VP Eng, CISO, Principal Architect, Head of IT | Annotated Architecture Diagram + `60s` Live UI/API Walkthrough Video (`"Read-Only OAuth Setup in 15 Min — SOC 2 Type II"`) | Security posture, latency, API ergonomics, zero data retention, stack fit | `/lp/architecture-teardown-sandbox` |
| **Internal Champion** | VP/Director/Head of Core Function (RevOps, Security, Data) | Ungated 5-Slide `"Internal Business Case & Peer Case Study"` Carousel + Switcher Quote Card | Gives the champion ready-made slides and peer benchmarks to sell internally | `/lp/architecture-teardown` |

**Cross-Channel Multipliers (Synchronized to the Same Surging Account Cohort):**
- **Google Search RLSA (`+50%` Bid Modifier):** Attach `PB04_S2_Surging_Accounts_RLSA` in **Observation Mode (`+50%` bid boost)** across all Tier 1 Non-Brand and Competitor Search campaigns—so the moment *anyone* from a surging account searches your category or competitor, you guarantee Absolute Top `#1` placement. Additionally run a small **Targeting-Only RLSA** ad group on broader problem keywords exclusively for surging accounts.
- **YouTube In-Stream / Shorts Air Cover (`<= 2` imp/week):** Serve `45s–60s` customer ROI and live product demo videos to surging-account Customer Match contacts (`$0.04–$0.09` CPV—cheapest video impression reach in B2B).
- **Meta (`4:5` & `9:16` Feed/Reels, `<= 3` imp/week, Audience Network OFF):** Serve crisp, high-contrast peer quote cards and founder product clips off-hours to keep mental availability high between LinkedIn sessions.

---

### Stage 3: Hand-Raiser Harvest & Value-First Outreach (`10%` Paid Budget + ABX Pod)

**Paid Hand-Raiser Harvest (Days 1–14 of Peak Surge or Site Return):**
- Any surging committee member who visits `/pricing`, `/security`, `/compare/*`, or engages with a Stage 2 proof asset enters a tight high-intent LinkedIn + Meta Harvest retargeting ad set promoting **one unmistakable, high-value offer**:
  > **"Book a Custom 25-Min Architecture Teardown (With a Principal Engineer — Zero Slide Decks)"** *(or `"Executive Payback Briefing"` for C-Suite)*.

**Value-First SDR / Executive Outreach (Triggered Within 4 Hours of Surge Gate):**
- **The Golden Rule of Signal-Based Outbound:** **NEVER** say *"I saw your team liked our LinkedIn post"* or *"Our intent data showed you swiped our carousel."* That triggers immediate surveillance creepiness and destroys executive trust.
- Instead, reference the **exact operational theme** (`Top_Engaged_Theme`) and lead with an ungated, bespoke diagnostic asset:

> **Example Value-First Outreach (Champion / Technical Evaluator — Theme: `legacy-migration`):**
> **Subject:** `Zero-downtime migration blueprint for [Company] ([Current Stack])`
>
> *[First Name] — we've been working with [Peer Company 1] and [Peer Company 2] as they consolidate off [Legacy Tool] onto [Modern Stack] without pausing quarterly reporting.*
>
> *Put together a 1-page side-by-side architecture schematic showing how teams cut migration cutover from 6 months to 3 weeks (including the exact read-only validation script). Happy to send it over—no call needed.*
>
> *If you're evaluating options this quarter, our Principal Architect also runs 25-minute live teardowns where we map your exact stack and hand you the written roadmap afterward. Worth sending the 1-pager first?*

- **Executive-to-Executive Multi-Threading:** For Tier 1 Enterprise accounts (`> $100K ACV`), trigger a parallel 3-line LinkedIn DM or email from your **VP/Founder** to their **CFO/CTO** referencing the peer benchmark brief—never pitching a generic discovery call.

---

## 5. Full-Stack Landing Page, Design, Tone & Tracking Contract

### A. Message-Match & Scent Continuity Chain

1. **Stage 2 Ad Hook:** *"Cut Snowflake Compute Spend 38% Without Throttling BI Dashboards — See the Architecture"*
2. **Stage 3 LP `H1`:** *"Get a Custom 25-Min Snowflake Architecture Teardown for Your Team"* (verbatim domain/pain mirror).
3. **Visual Continuity:** Same dark-slate/high-contrast architectural schematic aesthetic used in the LinkedIn Document Carousel and Video TLA.
4. **Offer Friction Calibration:** Stripped top nav (Logo + SOC 2 pill only), elevated 4-field enriched form (`Work Email`, `Full Name`, `Primary Stack/Bottleneck`, mandatory open-text SRA `"How did you hear about us?"`) -> **Instant Solutions Engineer / AE Calendar Modal** on submit.
5. **Post-Submit Scent:** Confirmation email attaches a 1-page pre-call teardown checklist echoing the exact `Top_Engaged_Theme` and names the Solutions Engineer joining the call.

### B. Stage 3 Hand-Raiser LP Wireframe Spec (`/lp/architecture-teardown`)

| Block | Copy & Structural Blueprint | Visual / Interactive Asset | Conversion Guardrail |
| :--- | :--- | :--- | :--- |
| **1. Hero & Capture (Z-Pattern)** | **Eyebrow:** `FOR [ICP TITLE] AT SCALING [VERTICAL] TEAMS` **H1:** `Get a Custom 25-Min Architecture Teardown` **3 Bullets:** *(1) Live bottleneck audit of your current stack; (2) Peer benchmark & payback math; (3) Written 30-day roadmap you keep.* | Right column: Elevated Form Card (`3–4` visible fields + Mandatory SRA + Isolated Primary CTA `"Pick Your Teardown Slot"`) + microcopy: *"Instant calendar next screen • Solutions Engineer included • Zero slide decks."* | Zero top-nav links; CTA visible above the fold on `1440px` desktop & `390px` mobile. |
| **2. Micro-Trust Strip** | `"Trusted by 250+ Enterprise Engineering & Finance Teams • 4.9/5 G2"` | 6 monochrome ICP logos (`70%` opacity) + `SOC 2 Type II / ISO 27001 / GDPR` badges. | Grayscale logos never compete with CTA button color. |
| **3. Deliverable Preview ("What You Walk Away With")** | Shows the exact redacted 3-artifact deliverable buyers receive after the 25-minute session. | High-DPI annotated deliverable screenshot (Architecture Diagram + 12-Month Payback Model + Risk Checklist). | Eliminates *"Is this just a disguised SDR interrogation?"* anxiety. |
| **4. Role-Based Proof Tabs** | Interactive 3-tab switcher (`For CFOs`, `For Architects / InfoSec`, `For Champions`) displaying role-calibrated ROI metrics and quotes. | Named customer headshots + verified quantitative before/after cards (`claim_id` locked). | Lets champions forward the exact URL to their CFO or CISO. |
| **5. Objection FAQ & Post-Submit Calendar** | 5 crisp FAQs (Prep required? Pricing ranges? InfoSec/NDA? Who attends? Post-call obligation?). | Instant Chili Piper / RevenueHero / Default calendar embed triggered immediately post-submit for ICP matches. | Sub-ICP matches route gracefully to Interactive Sandbox instead of burning SE calendar time. |

### C. Design, Color & Tone Token Contract

| Token Role | Hex Spec (Light / Dark Mode) | Screen Share | Hard Enforcement Rule |
| :--- | :---: | :---: | :--- |
| **Canvas Background** | `#FFFFFF` / `#0B1220` | `58%–65%` | Clean institutional breathing room; zero stock photos or abstract 3D blobs. |
| **Elevated Card / Form** | `#F8FAFC` / `#131C31` | `15%–20%` | Visible `1.5px` stroke border (`>= 3.0:1` luminance contrast). |
| **Primary / Muted Ink** | `#0F172A` & `#475569` / `#F8FAFC` & `#94A3B8` | `12%–15%` | Body copy `>= 4.5:1` WCAG AA (`>= 7.0:1` on proof tables). |
| **Structural Brand Accent** | `#334155` or Brand Secondary | `5%–8%` | Eyebrows, chart lines, dividers (**strictly forbidden on primary CTA**). |
| **Isolated Primary CTA** | **`#2563EB` (Light) / `#10B981` (Dark)** | **`1%–3%`** | **Reserved exclusively for Primary CTA & active form ring** (`>= 7.0:1` text contrast). |

- **Copy Tone Rules:** Peer-to-peer senior practitioner voice (Grade `8–11`). Banned AI-slop lexicon: `"game-changer"`, `"seamless"`, `"revolutionize"`, `"unlock the power of"`, `"cutting-edge"`. Every numeric ROI claim must map to an approved `claim_id` in the Claim-Evidence Library.

### D. Server-Side Tracking, Attribution & QA Contract

- **First-Party sGTM Endpoint (`https://metrics.yourdomain.com`):** Persist `li_fat_id`, `gclid`, `gbraid`, `wbraid`, `fbclid`, and full UTMs in first-party `90-day` cookies + `localStorage`, writing both First-Touch and Last-Touch values into hidden form inputs and CRM Lead/Contact fields.
- **Triangulated Measurement (No Last-Click Blindness):** Because Stage 1 TLAs are intentionally **zero-click**, evaluate PB-04 using **Hybrid Attribution**:
  1. **Account-Level View-Through & Engagement Lift** (Surging Tier 1/2 accounts vs. non-exposed holdout slice).
  2. **Self-Reported Attribution (SRA)** parsing mentions of LinkedIn, executive names, or specific TLA topics.
  3. **Server-Side CAPI / OCT Feedback:** Fire deduplicated `Qualified_Briefing_Booked_ICP` (Fast Loop) and value-weighted `Stage_2_SQO` + `Closed_Won_ARR` (Core/Truth Loop) back to LinkedIn CAPI and Google OCT using SHA-256 hashed email + `li_fat_id`/`gclid`.
- **Hourly Synthetic QA Monitor:** Automated headless canary visits `/lp/architecture-teardown?li_fat_id=QA_CANARY&utm_campaign=pb04_qa`, submits suppressed test lead, and verifies end-to-end delivery to Warehouse + CRM + CAPI queue within `60s`.

---

## 6. Budget Split & Directional Benchmarks

### Monthly Budget Allocation Blueprint

| Funnel Stage / Channel | Budget Share | Starter Tier (`$20K/mo`) | Scale Tier (`$60K/mo`) | Primary Optimization KPI |
| :--- | :---: | :---: | :---: | :--- |
| **Stage 1: LinkedIn Exec/SME TLAs + Ungated Carousels** | `45%` | `$9,000` | `$27,000` | Cost per Engaged Target Account & `%` Accounts Reaching `>= 3` Touches |
| **Stage 2: LinkedIn Buying-Committee Role Retargeting** | `30%` | `$6,000` | `$18,000` | Multi-Threaded Committee Reach (`>= 3` Roles/Account) & Proof Engagement |
| **Stage 2: Google RLSA (`+50%`) + YouTube & Meta Air Cover** | `15%` | `$3,000` | `$9,000` | RLSA Incremental SQO Rate & Cross-Channel View-Through Lift |
| **Stage 3: Hand-Raiser Harvest Retargeting (LI + Meta)** | `10%` | `$2,000` | `$6,000` | Qualified Teardown Bookings & Cost per Stage 2 SQO (CP-SQO) |

### Directional Performance Benchmarks

*Benchmarks represent directional ranges for Mid-Market/Enterprise B2B teams (`$30K–$250K ACV`) with clean target account lists and established SME voices.*

| Stage & Metric | Underperforming (Action Needed) | Healthy Target Range | Top-Quartile Benchmark |
| :--- | :---: | :---: | :---: |
| **Stage 1: TLA Engagement Rate (Click + Expand + React)** | `< 2.5%` | `4.0% – 8.0%` | `10.0%+` |
| **Stage 1: Document Carousel `>= 50%` Swipe Rate** | `< 12%` | `20% – 35%` | `40%+` |
| **Stage 1: Target Account Impression Penetration (90d)** | `< 50%` | `70% – 85%` | `90%+` |
| **Behavioral Gate: `%` of Named Accounts Surging (`Score >= 60`) / Quarter** | `< 6%` | `12% – 22%` | `25% – 35%` |
| **Stage 2: Surging Account RLSA Search CVR vs. Cold Search** | `< 1.3x` | `1.8x – 2.8x` | `3.0x+` |
| **Stage 3: Hand-Raiser LP CVR (Qualified Teardown Booking)** | `< 3.5%` | `5.5% – 10.0%` | `12.0%+` |
| **Stage 3: Surging Account Outbound-to-Meeting Conversion Rate** | `< 3.0%` | `6.0% – 12.0%` | `15.0%+` |
| **Full-Funnel: Surging vs. Cold Account Pipeline Velocity / Win-Rate Lift** | `< 1.2x` | `1.5x – 2.2x` | `2.5x+` |
| **Full-Funnel: Sourced + Verified Influenced Pipeline-to-Spend (120d)** | `< 3.0x` | `5.0x – 9.0x` | `10.0x+` |

---

## 7. Kill / Iterate / Scale Decision Rules

| Review Window | Condition / Trigger | Automated / Human Decision | Exact Remediation or Action |
| :--- | :--- | :--- | :--- |
| **Day 14 (Leading Signal Gate)** | TLA engagement rate `< 2.5%` OR Carousel `>= 50%` swipe rate `< 12%` after `10,000+` ICP impressions | **ITERATE CREATIVE** | Kill corporate-sounding TLAs; interview an engineer/customer-facing SME for an unvarnished failure story or architecture benchmark; rewrite Slide 1 hook. |
| **Day 14 (Targeting Hygiene Gate)** | `< 85%` of LinkedIn spend delivering to named Tier 1/2 accounts | **HARD CIRCUIT BREAKER** | Immediately audit `Audience Expansion` / `LAN` toggles and job-title overlap; tighten account list match quality. |
| **Day 30 (Behavioral Gate & LP CRO)** | Strong account surge (`>= 12%` accounts `Score >= 60`) BUT Stage 3 LP CVR `< 3.5%` or Instant Book `< 55%` | **ITERATE LP & OFFER** | Audit message-match between top-engaged TLA theme and LP H1; swap generic `"Book Demo"` copy to concrete `"25-Min Stack Teardown"` deliverable preview; reduce form to 3 visible fields. |
| **Day 45 (SDR Activation Gate)** | Surging accounts pushed to CRM have `< 40%` SDR follow-up within 24h OR `< 3%` reply rate | **RECALIBRATE GATE / ENABLEMENT** | Audit SDR emails for creepy surveillance phrasing; raise surge threshold from `60` to `75` if pods are overloaded; enforce `< 4h` SLA in weekly Pipeline Council. |
| **Day 60–90 (Pipeline Scale Gate)** | Surging account cohort shows `>= 1.5x` Opp creation lift vs. holdout AND blended CP-SQO `<=` target (`>= 5x` Pipeline-to-Spend) | **SCALE (`+25%–40%`)** | Expand named Tier 2 account list by `30%`, onboard 2 additional SME voices (e.g., Head of Security, Solutions Architect), and launch vertical-specific Stage 2 proof tracks. |
| **Day 90 (Hard Kill Gate)** | Zero measurable lift in branded search, direct demo volume, SRA mentions, or surging-account opp creation vs. control accounts after creative + LP iterations | **KILL / REALLOCATE** | Pause paid TLA distribution; re-audit ICP TAM accuracy and product-category pain urgency before reallocating budget to Capture (`PB-05`). |

---

## 8. Failure Modes, Anti-Patterns & Remediations

1. **Disguised Corporate Press Releases as "Thought Leader Ads":** Sponsoring polished marketing announcements (*"We're thrilled to announce our Q3 release!"*) from the CEO's profile. Buyers immediately smell ghostwritten corporate PR and scroll past, collapsing engagement below `1.5%`. *Fix:* Only boost posts containing a **contrarian point of view, concrete numbers, real architecture screenshots, or hard lessons learned** written in first-person practitioner voice.
2. **Surveillance-Tone SDR Outreach ("Creepy Intent Stalking"):** SDRs emailing a VP saying *"Saw your company swiped our SOC 2 LinkedIn carousel 4 times this week—want 15 minutes?"* This permanently burns brand trust at Tier 1 accounts. *Fix:* Pass only the **topic theme** (`theme=soc2-automation`) and peer proof asset to SDRs; ban all references to ad clicks, cookies, or intent tools in outreach templates.
3. **Single-Person Retargeting Blindness:** Retargeting *only* the individual user who clicked a Stage 1 TLA instead of expanding Stage 2 retargeting to the **entire buying committee at that surging account**. The champion stays warm while the CFO and CISO remain completely cold and veto the deal. *Fix:* Trigger Stage 2 LinkedIn Matched Audiences at the **Account Domain Level** layered across all 3 buying-committee role tracks.
4. **Evaluating Zero-Click TLAs on Last-Click LinkedIn ROAS:** Demand Gen leadership panics at Day 21 because LinkedIn Campaign Manager shows `$0` last-click pipeline on Stage 1 TLAs and kills the top of the waterfall. *Fix:* Hold out `15%–20%` of comparable Tier 1/2 accounts as a clean **control cohort** and measure incremental Opportunity Creation, Branded Search lift, RLSA SQO rate, and SRA mentions at Day 60–90.
5. **Forgetting to Suppress Open Opportunities from Hand-Raiser Ads:** Showing *"Book a Custom Architecture Teardown"* ads to an account already in Stage 3 procurement wastes budget and makes your marketing team look disconnected from your AE. *Fix:* Automate daily CRM suppression of `Stage >= 2` accounts from Stage 1 and Stage 3 Harvest campaigns—shifting them into a lightweight **Deal-Acceleration Proof** track (security, CFO payback, implementation speed) until Closed-Won.
6. **Stale TLA Creative Causing High Frequency Burnout:** Running the same 2 executive posts to a 500-account list for 4 months until frequency hits `12x` and executives hide your ads. *Fix:* Enforce a strict `3 imp/member/7d` frequency cap, rotate in `2–3` fresh organic high-performers every `28 days`, and only sponsor posts that already proved organic resonance (`>= 3%` organic engagement).

---

## Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nExec posts + Thought Leader Ads"]
    L2["Level 2: Advanced\nEngagement gate + committee ads"]
    L3["Level 3: Expert\nPB-23 orchestration"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Executive posts (PB-54) amplified to TAL with Thought Leader Ads. | Executive content; TAL. | Account engagement measurable. |
| **2. Advanced** | Account engagement threshold gate; role-segmented committee ads; RLSA for engaged accounts. | Account matching; audiences above 300 members. | Engaged accounts open opportunities at a higher rate than non-engaged. |
| **3. Expert** | Run inside PB-23 tiers and stages with control accounts; hand to PB-24 on opportunity. | PB-23 measurement. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

---

## Related Playbooks & Templates

- **Foundations:** [Demand Creation vs. Demand Capture](../01-foundations/01-demand-creation-vs-capture.md) | [ICP, Buying Committees & TAM](../01-foundations/02-icp-buying-committees-tam.md)
- **GTM Motions:** [Enterprise ABM & Sales-Led](../02-gtm-motions/01-enterprise-abm-sales-led.md)
- **Core Methodologies:** [Signal-Based GTM & ABX](../03-core-methodologies/02-signal-based-gtm-and-abx.md) | [Content Engines & Executive Brand](../03-core-methodologies/03-content-engines-and-exec-brand.md) | [Paid Media Architecture](../03-core-methodologies/04-paid-media-architecture.md) | [Full-Stack Agentic Demand Systems](../03-core-methodologies/07-full-stack-agentic-demand-systems.md) | [Multi-Channel Paid Funnels](../03-core-methodologies/08-multi-channel-paid-funnels-and-orchestration.md) | [Landing Pages, Design/Tone & Tracking](../03-core-methodologies/10-landing-pages-tracking-and-message-match.md)
- **Measurement & SOPs:** [Hybrid Attribution Framework](../04-measurement-and-analytics/01-hybrid-attribution-framework.md) | [Incrementality & MMM](../04-measurement-and-analytics/02-incrementality-and-mmm.md) | [Signal-to-Outbound Workflow SOP](../05-sops/03-signal-to-outbound-workflow-sop.md) | [Full-Funnel Google & Multi-Channel Setup SOP](../05-sops/06-full-funnel-google-multichannel-setup-sop.md)
- **Templates:** [ABX Account Play Brief](../06-templates/03-abx-account-play-brief.md) | [Full-Stack Multi-Channel Funnel & LP Blueprint](../06-templates/08-multichannel-funnel-and-lp-blueprint.md)
- **Companion Agent Playbooks:** [PB-05: Google Search Intent Ladder & RLSA Loop](./05-google-search-intent-ladder-and-rlsa-loop.md) | [PB-06: Live Teardown Workshop Conversion Waterfall](./06-webinar-and-live-workshop-conversion-waterfall.md)
