# `[PROVEN]` PB-02: Interactive Tool / Grader Magnet → Score-Segmented Retargeting & Email Blitz

> **Playbook ID:** `PB-02` | **Lifecycle Status:** `PROVEN` (Core 80% Budget Eligible) | **Best Fit Motions:** PLG/PLS, High-Velocity SMB ($8K–$30K ACV), Mid-Market Sales-Led ($25K–$100K ACV), B2B Advisory | **Autonomy Tier:** `L3` (Autonomous Score-Band Audience Routing, Paid Pacing, Tracking QA & Email/Retargeting Sync; HITL Approval on Scoring Algorithm Changes & New Diagnostic Offers) | **Minimum Viable Budget:** $8,000–$12,000/mo Paid Media (or $4,000/mo Retargeting-Only when paired with high-volume Organic/SEO Tool Traffic) | **Category:** Content, SEO & AI Search | **Entry Level:** Advanced

---

## 1. Executive Thesis & Why Diagnostic Score Segmentation Beats Generic Lead Magnets

Static PDF whitepapers and gated eBooks convert at 2%–5% on cold traffic, deliver zero buying-intent context, and force Sales to open discovery calls with generic *"Tell me about your stack"* questions. **PB-02 replaces static lead traps with an Ungated-First-Screen Interactive Grader, ROI Calculator, or Benchmark Tool** that generates **two compounding assets simultaneously**:
1. **High-Volume, Low-CPA Top-of-Funnel Acquisition:** Because buyers immediately interact with sliders, stack selectors, or domain checks *before* hitting any email gate (the Endowed Progress Effect), tool completion rates hit **25%–55%** and work-email unlock rates reach **18%–35%**—at 40%–65% lower CPL than direct cold demo ads.
2. **Zero-Party Diagnostic Telemetry (`Score Band × ICP Fit`):** Instead of lumping every tool user into one generic nurture list, the tool calculates a **Diagnostic Score Band** (`Critical Gap`, `Scaling Bottleneck`, or `Advanced/Optimize`) and enriches **ICP Fit Tier** (`Tier 1/2` vs. `Tier 3/Non-ICP`) in real time via sGTM + CRM payload.

Every downstream touchpoint—a **4-email diagnostic breakdown**, **score-matched LinkedIn/YouTube/Meta case-study retargeting**, **Google RLSA boost**, and a **pre-populated `"Fix Your [Exact Gap] in 15 Mins"` Hand-Raiser LP**—adapts dynamically to the exact bottleneck the buyer just self-diagnosed, while passing every calculator input directly into the AE's CRM opportunity record so discovery starts at minute 10 instead of minute 0.

---

## 2. Score-Segmented Funnel & Zero-Party Data Architecture

```mermaid
flowchart LR
    subgraph S1["Stage 1: High-Volume Cold Ingress (55% Paid Budget + SEO)"]
        SRC_G["Google Search\n(Calculator / Benchmark /\nTemplate Queries)"]
        SRC_YT["YouTube & Meta Cold\n(Visual Tool Demo Clips)"]
        SRC_SEO["Programmatic / Organic SEO\n(Free Grader Pages)"]
        TOOL["Ungated-First-Screen Tool\n(3-6 Interactive Inputs ->\nLive Preview Score + 1-Field\nWork Email Full Report Unlock)"]
        SRC_G --> TOOL
        SRC_YT --> TOOL
        SRC_SEO --> TOOL
    end

    subgraph GATE["Behavioral Gate: sGTM + Real-Time Enrichment Matrix"]
        CALC["sGTM Event + Hidden CRM Payload\n(Score Band + Primary Gap Tag +\nStack Inputs + Clearbit/Apollo ICP Tier)"]
        T_NON["Non-ICP / Student / Micro-SMB\n-> Self-Serve Report Only\n(ZERO Paid Retargeting Spend)"]
        BAND_A["Band A: Critical Gap (0-49)\n× Tier 1/2 ICP\n(Urgent Remediation Proof)"]
        BAND_B["Band B: Scaling Bottleneck (50-79)\n× Tier 1/2 ICP\n(Automation & Efficiency Proof)"]
        BAND_C["Band C: Advanced / Optimize (80-100)\n× Tier 1/2 ICP\n(Architecture & TCO Proof)"]
        CALC --> T_NON
        CALC --> BAND_A
        CALC --> BAND_B
        CALC --> BAND_C
    end

    subgraph S2["Stage 2: Score-Matched Retargeting & 4-Email Blitz (30% Budget)"]
        EM_SEQ["Score-Specific 4-Email Sequence\n(Day 0 Report / Day 2 Gap Case /\nDay 5 90s Fix / Day 9 15m Offer)"]
        RT_LI["LinkedIn Retargeting\n(Gap-Matched Case Studies +\nPeer Proof Ads)"]
        RT_YT_M["YouTube & Meta Retargeting\n(30s Walkthroughs Matching\nExact Score Band Gap)"]
        RT_RLSA["Google Search RLSA\n(+50% Bid Boost on BOFU\nCategory & Pain Terms)"]
    end

    subgraph S3["Stage 3: Pre-Populated Hand-Raiser Close (15% Budget)"]
        HR_LP["Dynamic Hand-Raiser LP:\n'Fix Your [Exact Gap] in 15 Mins'\n(Tokenized Pre-Fill + Live AE Slot)"]
        CRM_AE["CRM Record + Slack Alert\n(Full Calculator Inputs + Score Band\nAuto-Attached to AE Briefing Card)"]
        OCT["sGTM / CAPI / OCT Feedback\n(Stage 2 SQO & Value-Weighted ARR\nBack to Google, Meta & LinkedIn)"]
        HR_LP --> CRM_AE
        CRM_AE --> OCT
    end

    TOOL --> CALC
    BAND_A --> EM_SEQ
    BAND_B --> EM_SEQ
    BAND_C --> EM_SEQ
    BAND_A --> RT_LI
    BAND_B --> RT_LI
    BAND_C --> RT_LI
    BAND_A --> RT_YT_M
    BAND_B --> RT_YT_M
    BAND_C --> RT_YT_M
    BAND_A --> RT_RLSA
    BAND_B --> RT_RLSA
    BAND_C --> RT_RLSA
    EM_SEQ --> HR_LP
    RT_LI --> HR_LP
    RT_YT_M --> HR_LP
    RT_RLSA --> HR_LP
    HR_LP -. "SUPPRESS All Stage 1-2 Ads\nUpon Demo Booked / Open Opp" .-> GATE
```

---

## 3. Canonical YAML Agent Execution Spec

```yaml
playbook_id: "PB-02"
name: "Interactive Tool / Grader Magnet to Score-Segmented Retargeting & Email Blitz"
status: "PROVEN"
version: "2.0.0"
owner_role: "Growth Engineering / Demand Gen Lead"
autonomy_tier: "L3_SUPERVISED_CLOSED_LOOP"

budget_allocation:
  min_monthly_usd: 8000
  stage_split_pct:
    stage_1_cold_tool_acquisition: 55
    stage_2_score_segmented_retargeting: 30
    stage_3_handraiser_conversion_push: 15
  non_icp_retargeting_spend_cap_usd: 0
  daily_pacing_tolerance_pct: 15

icp_and_triggers:
  target_segments: ["PLG/PLS", "High-Velocity SMB", "Mid-Market Sales-Led", "B2B Advisory"]
  ingress_channels:
    - channel: "google_search"
      query_clusters: ["[category] calculator", "[problem] benchmark", "[compliance/workflow] grader", "[metric] roi calculator"]
      match_types: ["exact", "tight_phrase"]
    - channel: "youtube_and_meta_cold"
      creative_format: "15_to_30s_live_screen_recording_of_tool_producing_instant_score"
      meta_audience_network: false
    - channel: "organic_and_programmatic_seo"
      canonical_hub: "/tools/[grader-slug]"

interactive_tool_contract:
  first_screen_policy: "STRICTLY_UNGATED_INTERACTIVE_START"
  max_input_steps: 6
  median_completion_time_sec: 90
  value_reveal_pattern: "show_headline_score_and_1_finding_immediately_unlock_full_breakdown_via_work_email"
  free_email_domain_handling: "allow_preview_suppress_from_paid_retargeting_and_ae_routing"

behavioral_gate:
  enrichment_provider: ["Clearbit", "Apollo", "ZoomInfo", "6sense"]
  enrichment_timeout_ms: 1200
  segmentation_matrix:
    - segment_id: "PB02_BAND_A_CRITICAL_ICP"
      rule: "diagnostic_score < 50 AND icp_tier IN ['Tier_1', 'Tier_2']"
      primary_angle: "Urgent risk/cost remediation & rapid 14-day stabilization"
      retargeting_window_days: 21
    - segment_id: "PB02_BAND_B_BOTTLENECK_ICP"
      rule: "diagnostic_score BETWEEN 50 AND 79 AND icp_tier IN ['Tier_1', 'Tier_2']"
      primary_angle: "Workflow automation, hours saved & team throughput"
      retargeting_window_days: 30
    - segment_id: "PB02_BAND_C_OPTIMIZE_ICP"
      rule: "diagnostic_score >= 80 AND icp_tier IN ['Tier_1', 'Tier_2']"
      primary_angle: "Enterprise governance, margin optimization & TCO consolidation"
      retargeting_window_days: 30
    - segment_id: "PB02_NON_ICP_SUPPRESS"
      rule: "icp_tier IN ['Tier_3_Micro', 'Anti_ICP'] OR is_freemail == true"
      action: "DELIVER_AUTOMATED_REPORT_ONLY_EXCLUDE_FROM_ALL_PAID_AND_SDR"

stage_2_orchestration:
  email_sequences:
    cadence_days: [0, 2, 5, 9]
    variants_by_band:
      PB02_BAND_A_CRITICAL_ICP: "SEQ_PB02_CRITICAL_4PART"
      PB02_BAND_B_BOTTLENECK_ICP: "SEQ_PB02_BOTTLENECK_4PART"
      PB02_BAND_C_OPTIMIZE_ICP: "SEQ_PB02_OPTIMIZE_4PART"
    suppress_on: ["demo_booked", "open_opp", "email_reply", "unsubscribe"]
  paid_retargeting_channels:
    - platform: "linkedin"
      audience_sync: "CRM_Reverse_ETL_Score_Band_Lists"
      creative_rule: "Each Score Band receives ONLY case studies matching its exact diagnosed gap"
      frequency_cap: "4_impressions_per_7d"
    - platform: "youtube_and_meta"
      audience_sync: "sGTM_Server_Side_Custom_Event_Audiences"
      creative_format: "30s_annotated_UI_fix_for_exact_score_band"
      frequency_cap: "5_impressions_per_7d"
    - platform: "google_search_rlsa"
      bid_modifier_pct: "+50"
      target_audiences: ["PB02_BAND_A_CRITICAL_ICP", "PB02_BAND_B_BOTTLENECK_ICP", "PB02_BAND_C_OPTIMIZE_ICP"]

stage_3_handraiser:
  lp_route: "/lp/fix-gap"
  personalization_mechanism: "opaque_signed_session_token_NO_PII_IN_URL"
  dynamic_slots:
    hero_h1: "Fix Your {{primary_gap_label}} in 15 Minutes (Built for Your {{diagnostic_score}}/100 Profile)"
    pre_filled_context_card: ["diagnostic_score", "top_2_gap_drivers", "estimated_annual_impact_usd"]
  crm_payload_fields:
    - "pb02_diagnostic_score"
    - "pb02_score_band"
    - "pb02_primary_gap_tag"
    - "pb02_estimated_roi_usd"
    - "pb02_raw_inputs_json"
  instant_scheduler: true
  slack_ae_alert_on_booking: true

full_stack_contract:
  design_and_tone_tokens:
    palette_contract_ref: "Methodology_10_Color_Token_Contract"
    primary_cta_isolation: true
    wcag_min_contrast: 4.5
    semantic_score_colors:
      critical_gap: "#DC2626"
      scaling_bottleneck: "#D97706"
      advanced_optimize: "#059669"
  tracking_contract:
    architecture: "sGTM_First_Party_Subdomain"
    micro_events: ["tool_step_1_started", "tool_completed_ungated", "tool_report_unlocked_icp", "handraiser_lp_viewed", "handraiser_slot_booked"]
    pii_security_rule: "NEVER pass email, name, or raw company revenue in URL query parameters; use signed opaque token lookup"
    offline_conversion_loop:
      fast_loop: "Tool_Unlocked_Tier12_ICP (micro-value weight 0.15) + HandRaiser_Booked_ICP (weight 0.50)"
      revenue_loop: "Stage_2_SQO (weight 1.00) & Closed_Won_ARR (exact value)"

global_exclusions:
  always_exclude_every_stage:
    - "CRM_Active_Customers"
    - "CRM_Open_Opportunities_Stage_1_Plus"
    - "PB02_NON_ICP_SUPPRESS"
    - "Competitor_And_Employee_Domains"

decision_engine:
  kill_rules:
    - metric: "tool_start_rate_from_paid_clicks"
      condition: "< 25% after 400 clicks"
      action: "DIAGNOSE_LP_ABOVE_THE_FOLD_INTERACTIVITY_AND_AD_SCENT"
    - metric: "tool_completion_to_work_email_unlock_rate"
      condition: "< 12% after 300 completions"
      action: "AUDIT_VALUE_REVEAL_AND_STEP_FRICTION_BEFORE_TOUCHING_BIDS"
    - metric: "icp_tier12_share_of_unlocks"
      condition: "< 40% after 200 unlocks"
      action: "TIGHTEN_STAGE_1_KEYWORDS_AND_EXCLUDE_CONSUMER_INTENT_QUERIES"
  iterate_rules:
    - trigger: "tool_step_dropoff_gt_35pct_on_single_question"
      layer_to_mutate: "Layer_4_Tool_UX_Simplify_Or_Add_Default_Benchmark_Preset"
      do_not_mutate: ["ad_bids", "channel_budget"]
    - trigger: "band_a_booking_rate >= 2x band_b_booking_rate"
      layer_to_mutate: "Layer_1_And_8_Shift_Retargeting_Weight_And_Rewrite_Band_B_Offer"
    - trigger: "high_email_open_gt_50pct_low_click_lt_3pct"
      layer_to_mutate: "Layer_2_Email_Copy_Make_Gap_CTA_More_Concrete"
  scale_rules:
    - condition: "verified_cp_sqo <= 1.0x target AND icp_tier12_share >= 55% AND stage_3_show_rate >= 75%"
      action: "SCALE_STAGE_1_BUDGET_BY_25PCT_AND_LAUNCH_VERTICAL_TOOL_CLONES"
```

---

## 4. Stage-by-Stage Execution Blueprint

### Stage 1: Cold High-Volume Ingress → Ungated-First-Screen Diagnostic Tool (55% Paid Budget)
- **What Makes a B2B Tool Actually Convert (Not a Toy):**
  - *Bad Tool:* A generic 15-question marketing quiz with arbitrary points (*"You are a Digital Trailblazer!"*). B2B buyers bounce in 8 seconds.
  - *Proven Tool:* A **hard operational grader or financial model** using 3–6 inputs buyers already know (e.g., *Cloud Spend Grader, SOC 2 Readiness Estimator, SDR Pipeline Coverage Calculator, Warehouse Query Cost Grader*).
- **Ungated-First-Screen Architecture:**
  - The very first viewport (`1440px` desktop and `390px` mobile) MUST render **Question 1 or Interactive Sliders immediately above the fold**—zero wall of intro paragraphs, zero *"Fill out this form to access the calculator"* gate.
  - Include a `"Use Industry Median"` quick-fill pill next to any input buyers might hesitate on (e.g., current churn rate or cloud compute ratio) so step-by-step completion stays `>= 50%`.
  - **The Progressive Value Reveal:** On the final click, immediately display the **headline Diagnostic Score (`42 / 100 — Critical Gap`)** and **1 high-value finding** ungated. Place a clean **1-field Work Email box** directly below to unlock the full itemized remediation roadmap, peer percentile chart, and shareable CFO PDF.
- **Stage 1 Paid Traffic Channels:**
  - **Google Search:** Bid exact/phrase on explicit tool/benchmark/ROI intent (`"[category] calculator"`, `"[problem] benchmark"`, `"[workflow] audit checklist"`), where CPCs are typically 40%–60% cheaper than pure software-demo keywords.
  - **YouTube & Meta Cold:** 15–30 second real screen-capture ads showing sliders moving and the live score card updating in real time (*"See how much your Snowflake warehouse is overpaying in 60 seconds—no sales call required"*).
  - **Organic / Programmatic SEO:** Build verticalized tool landing pages (`/tools/cloud-cost-grader/fintech`, `/tools/cloud-cost-grader/healthtech`) that feed the exact same sGTM behavioral gate at `$0` marginal click cost.

### Behavioral Gate: Score Band × ICP Fit Matrix (sGTM + CRM Payload)
When the buyer unlocks the full report (or interacts on-page via known session), sGTM fires `tool_report_unlocked` carrying **zero raw PII in query params** and sends a structured payload to the MAP/CRM + enrichment waterfall:
- **Axis 1 — Diagnostic Score Band:**
  - **`Critical Gap` (`0–49`):** Severe operational bleeding, compliance exposure, or acute cost leak. Messaging emphasizes *fast risk elimination and 14-day stabilization*.
  - **`Scaling Bottleneck` (`50–79`):** Working today, but manual toil will snap at next headcount/volume milestone. Messaging emphasizes *automation ROI and hours reclaimed*.
  - **`Advanced / Optimize` (`80–100`):** Mature team seeking marginal efficiency, consolidation, or board-level visibility. Messaging emphasizes *TCO reduction and enterprise governance*.
- **Axis 2 — ICP Fit Tier (Mandatory Cost Shield):**
  - **Tier 1 & Tier 2 ICP Accounts:** Promoted immediately into Score-Segmented Paid Retargeting + 4-Email Blitz + RLSA Boost.
  - **Tier 3 / Micro-SMB / Freemail (`gmail.com`, students):** Receive the automated diagnostic report email cleanly, but are **strictly suppressed from LinkedIn/YouTube/Meta retargeting and AE calendars** (`$0` wasted remarketing spend).

### Stage 2: Score-Segmented 4-Email Blitz & Synchronized Multi-Channel Retargeting (30% Budget)
- **Score-Specific 4-Email Diagnostic Sequence (Days 0, 2, 5, 9):**
  - **Email 1 (Immediate, Day 0):** Subject: `Your [Tool Name] Report: {{diagnostic_score}}/100 ({{primary_gap_label}})`. Delivers the full breakdown + top 3 self-serve fixes. Zero calendar push.
  - **Email 2 (Day 2):** Matches their *exact* gap to a named peer customer (*"How [Peer Co] eliminated [Exact Gap] in 21 days — cutting [Metric] by 44%"*).
  - **Email 3 (Day 5):** Links a 90-second annotated UI clip showing the exact automated fix for their lowest-scoring sub-dimension.
  - **Email 4 (Day 9):** Direct contextual Hand-Raiser invite linking to their **pre-populated Stage 3 LP** (*"Want our Solutions Architect to walk through a 15-minute fix plan for your {{primary_gap_label}}? Your benchmark inputs are already loaded."*).
- **Synchronized Paid Retargeting (3 Distinct Audience Buckets):**
  - **LinkedIn:** Sync `PB02_BAND_A`, `PB02_BAND_B`, and `PB02_BAND_C` via CRM Reverse-ETL (plus buying-committee job-title expansion inside Tier 1/2 accounts!). Each bucket sees **only** case studies and proof cards matching that exact score band's bottleneck.
  - **YouTube & Meta:** Serve 20–30 second product-UI proof clips anchored to the exact gap (`Critical Gap` sees risk/cost stop-bleed; `Scaling Bottleneck` sees workflow automation; `Advanced` sees TCO consolidation).
  - **Google Search RLSA:** Apply a **`+50%` bid modifier** across all Tier 1 Non-Brand & Competitor Search campaigns for all three ICP Score Bands so when they return to Google to shortlist vendors, you dominate Position #1.

### Stage 3: Pre-Populated `"Fix Your [Exact Gap] in 15 Mins"` Hand-Raiser LP (15% Budget)
- **Zero-Friction Tokenized Continuity:** Every Stage 2 email link and retargeting CTA passes a signed opaque session token (`?diag_ref=tok_9a82f...`, **never raw PII in the URL**) that hydrates the Stage 3 booking page dynamically:
  - **Hero H1:** `"Fix Your [Exact Gap] in 15 Minutes"`
  - **Left Column Summary Card:** Displays their exact diagnostic score, top 2 bottlenecks, and estimated dollar/hour impact—proving this will be a bespoke working session, not an SDR interrogation.
  - **Right Column Instant Booking:** Work Email + Name pre-filled if known, mandatory open-text SRA field, and an **instant live AE/SE calendar widget**.
- **AE CRM Briefing Auto-Population:** Upon booking, the webhook writes `pb02_diagnostic_score`, `pb02_score_band`, `pb02_primary_gap_tag`, `pb02_estimated_roi_usd`, and the structured `pb02_raw_inputs_json` directly onto the CRM Opportunity + posts a formatted briefing card in `#sales-hot-handraisers`. The AE opens the call with: *"I reviewed your 42/100 diagnostic—specifically the manual reconciliation lag across your 14 entities—let's jump straight into fixing that."*

---

## 5. Full-Stack LP, Design, Tone & Server-Side Tracking Contract

| Full-Stack Layer | Non-Negotiable Specification for PB-02 |
| :--- | :--- |
| **Message-Match & Scent Continuity** | Cold ads MUST display the actual tool UI (sliders/scorecard), never abstract illustrations. The Stage 1 Tool page opens directly into interactive inputs. Stage 2 ads and Stage 3 Booking LP mirror the exact `primary_gap_label` and semantic score color token (`Red / Amber / Emerald`) from the user's report. |
| **Visual Design & Color Token Isolation** | Use neutral canvas (`#FFFFFF` / `#F8FAFC` or `#0B1020` for technical tools) so semantic score gauges (`#DC2626` Critical, `#D97706` Bottleneck, `#059669` Advanced) read cleanly without clashing with the **1 isolated primary CTA token** (`1%–3%` screen share) reserved strictly for `"Calculate Score"`, `"Unlock Full Roadmap"`, and `"Book 15-Min Fix Session"`. |
| **Tone & Copy Discipline** | Analytical, transparent, benchmark-backed tone. Always display calculation assumptions in a collapsible `"How we calculate this"` drawer—hidden black-box math erodes CFO/technical buyer trust immediately. |
| **Server-Side Tracking & Privacy** | Fire `tool_step_1_started`, `tool_completed_ungated`, and `tool_report_unlocked_icp` via first-party sGTM. **Strict Privacy Rule:** Hash email with SHA-256 for CAPI/Enhanced Conversions; NEVER embed plaintext email, name, or revenue figures in URL query strings (use server-side signed token lookup for Stage 3 LP pre-fill). |
| **CRM Value-Weighted OCT Loop** | Never optimize Google/Meta bidding on raw `tool_report_unlocked` (floods you with students and micro-SMBs). Pass a **tiered offline conversion signal**: `Tool_Unlocked_Tier12_ICP` (0.15x micro-value for cold pacing), `HandRaiser_Booked_ICP` (0.50x), and `Stage_2_SQO` / `Closed_Won_ARR` (1.0x primary tROAS anchor). |

---

## 6. Performance Benchmarks & Unit Economics Targets

| Funnel Metric | Poor (Diagnose Layer) | Healthy Target Band | Top-Decile Benchmark |
| :--- | :---: | :---: | :---: |
| **Paid Click → Tool Step 1 Start Rate** | `< 25%` | **`40% – 65%`** | `70%+` |
| **Step 1 Start → Full Tool Completion** | `< 30%` | **`45% – 65%`** | `72%+` |
| **Tool Completion → Work Email Unlock** | `< 12%` | **`20% – 35%`** | `42%+` |
| **ICP Tier 1/2 Share of Unlocks** | `< 40%` | **`55% – 75%`** | `80%+` |
| **ICP Unlock → Stage 3 Hand-Raiser Book (30d)** | `< 5%` | **`10% – 18%`** | `24%+` |
| **Hand-Raiser Demo Show Rate** | `< 65%` | **`80% – 90%`** | `93%+` |
| **Demo → Stage 2 SQO Rate** | `< 40%` | **`55% – 70%`** | `78%+` |
| **Blended Pipeline-to-Spend Ratio (90d)** | `< 3.5x` | **`5.0x – 9.0x`** | `12.0x+` |

---

## 7. Agent Kill / Iterate / Scale Decision Matrix

| Observed Signal | Probable Root Cause Layer | Mandatory Agent Diagnostic & Mutation | Forbidden Mutation |
| :--- | :--- | :--- | :--- |
| **Tool Start Rate `< 25%` from Paid Clicks** | Layer 4 (Above-the-Fold UX / Load Speed) or Layer 3 (Ad Scent) | Check mobile LCP (`< 2.0s`); ensure Question 1 renders above the fold without scrolling; verify ad shows actual tool UI. | Do NOT raise bids or swap Google Search match types. |
| **Drop-off `> 35%` on One Specific Question** | Layer 4 (Input Cognitive Friction) | Add `"Use Industry Median"` one-click preset or replace free-text input with 4 clickable range pills. | Do NOT pause Stage 1 campaigns before fixing the leaky question. |
| **High Completions + `< 12%` Email Unlock** | Layer 1/2 (Weak Value Reveal or Distrust) | Show 1 concrete teaser finding ungated + visual blur preview of the itemized PDF roadmap; add `"Zero spam — instant report"` microcopy. | Do NOT move the email gate to Step 1 (destroys total volume). |
| **High Unlocks + `< 40%` Tier 1/2 ICP Fit** | Layer 8 (Query/Targeting Dilution) | Mine Search Terms Report for student/consumer/micro-SMB modifiers; add negatives (`free`, `excel template`, `homework`, `small business`) and tighten paid social job/company filters. | Do NOT spend Stage 2 retargeting dollars on Non-ICP buckets. |
| **High Band A Bookings, Low Band B/C Bookings** | Layer 1/2 (Weak Offer Fit for Mid/High Scorers) | Rewrite Band B/C Stage 3 offer from *"Fix Your Gap"* to *"Peer Benchmark & TCO Consolidation Review"*—high scorers do not want to be told they are broken. | Do NOT flatten all 3 bands back into one generic retargeting campaign. |
| **CP-SQO `<= 1.0x` Target & ICP Share `>= 55%`** | Proven Scaling Equilibrium | Increase Stage 1 Search/YouTube/Meta budget `+25%` and clone verticalized tool variants (e.g., FinTech, Healthcare, Enterprise SaaS). | Do NOT scale without verifying sGTM ICP-filtered OCT signal health. |

---

## 8. Common Failure Modes & Anti-Patterns

1. **Gating Screen 1 Before Delivering Any Value:** Turning an interactive calculator into a dead 6-field form ahead of the first slider collapses start rates by 70%+ and removes the entire psychological advantage of PB-02.
2. **Retargeting Free-Email & Non-ICP Tool Users:** Free calculators naturally attract students, agencies, and 3-person startups. If you omit the **ICP Fit Tier suppression gate**, LinkedIn and Meta will happily burn 50% of Stage 2 budget retargeting people who can never buy.
3. **Feeding Raw Tool Unlocks to Automated Bidding (`tCPA`):** Telling Google or Meta that every raw calculator submit equals a `$100` conversion trains the algorithm to hunt the cheapest clickers on earth. Always gate optimization events on **Tier 1/2 ICP-verified unlocks** and **CRM Stage 2 SQOs**.
4. **Leaking PII in Stage 3 Pre-Fill URLs:** Passing `?email=jane@acme.com&revenue=50M` in email or ad redirect URLs leaks sensitive customer data to browser history, proxy logs, and third-party scripts (violating GDPR/SOC 2). Always use an **opaque signed session token**.
5. **AEs Ignoring the Calculator Payload on the Call:** If a buyer spends 3 minutes entering stack metrics and the AE opens with *"So, what does your company do?"*, trust evaporates instantly. Enforce mandatory CRM briefing card display + 15-minute speed-to-lead QA.

---

## Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nSimple calculator + email"]
    L2["Level 2: Advanced\nScore bands + retargeting"]
    L3["Level 3: Expert\nPre-filled demo + PB-23 scores"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | One ungated calculator with an emailed result and a simple next step. | Calculator build; email. | Tool use and email capture measurable. |
| **2. Advanced** | Score bands mapped to gap-matched email and retargeting; pre-filled demo page. | Score logic; retargeting audiences. | Score bands differ in SQO rate. |
| **3. Expert** | Scores feed account scoring (PB-23) and personalized follow-up; benchmark comparison (PB-45). | Scoring pipeline. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

---

## Related Playbooks & Templates

- **Schema & Lifecycle Governance:** [PB-00: Agent Playbook Schema, Autonomy Contracts & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md)
- **Adjacent Agent Playbooks:** [PB-01: YouTube Video Waterfall → Multi-Channel Hand-Raiser](./01-youtube-video-waterfall-to-handraiser.md) · [PB-03: Competitor Displacement Surround-Sound](./03-competitor-displacement-surround-sound.md)
- **Core Methodologies:** [06. CRO & Split-Funnel Conversion Architecture](../03-core-methodologies/06-cro-and-conversion-architecture.md) · [07. Full-Stack Agentic Demand Systems](../03-core-methodologies/07-full-stack-agentic-demand-systems.md) · [09. High-Traffic B2B Acquisition Engines](../03-core-methodologies/09-high-traffic-b2b-acquisition-engines.md) · [10. End-to-End Conversion Engineering](../03-core-methodologies/10-landing-pages-tracking-and-message-match.md)
- **Execution SOPs & Templates:** [SOP 05: Lead Routing & Speed-to-Lead](../05-sops/05-lead-routing-and-speed-to-lead-sop.md) · [SOP 06: Full-Funnel Google Ads & Multi-Channel Setup](../05-sops/06-full-funnel-google-multichannel-setup-sop.md) · [Template 08: Multi-Channel Funnel & LP Blueprint](../06-templates/08-multichannel-funnel-and-lp-blueprint.md)
- **Foundations:** [04. Unit Economics & Reverse Funnel Math](../01-foundations/04-unit-economics-funnel-math.md)
