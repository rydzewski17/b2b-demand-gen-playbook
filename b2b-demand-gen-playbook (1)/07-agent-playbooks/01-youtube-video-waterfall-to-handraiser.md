# `[PROVEN]` PB-01: YouTube Video Waterfall → 50% View Segmentation → Multi-Channel Hand-Raiser Engine

> **Playbook ID:** `PB-01` | **Lifecycle Status:** `PROVEN` (Core 80% Budget Eligible) | **Best Fit Motions:** Mid-Market Sales-Led ($15K–$100K ACV), High-Velocity SMB ($8K–$25K ACV), PLG/PLS, B2B Advisory | **Autonomy Tier:** `L3` (Autonomous Pacing, Audience Hygiene, Negative Placements & Diagnostic Routing; HITL Approval on New Video Scripts & Offer Changes) | **Minimum Viable Budget:** $12,000–$15,000/mo across Google/YouTube + LinkedIn + Meta

---

## 1. Executive Thesis & Why the 50% Video Waterfall Works

Cold LinkedIn feeds charge $9–$18+ per click to interrupt out-of-market B2B buyers with a single static ad, and cold Google Search hits a hard ceiling once bottom-of-funnel keyword volume saturates. **PB-01 flips the unit economics of B2B demand creation** by using **YouTube as a $0.03–$0.08/view intent-filtering engine** before spending a single dollar of expensive LinkedIn, Meta, RLSA, or SDR capacity.

Instead of asking a cold viewer to book a demo from Video #1, the agent orchestrates a **4-stage progressive behavioral waterfall**:
1. **Stage 1 (Cheap Broad Filtering):** A sharp 60–120s problem-reframing or contrarian teardown video targets Custom Intent Search Keywords + Competitor URLs + ICP Topics. Anyone uninterested skips in 5 seconds (costing $0 on TrueView In-Stream). Engaged viewers (`>= 30%` watch or engaged view) automatically enter `YT_Stage1_Viewers_30d`.
2. **Stage 2 (Authority & Mechanism Proof):** Exclusively inside YouTube Remarketing, `YT_Stage1_Viewers_30d` receives Asset #2—a 2–4 minute deep mechanism walkthrough or real customer outcome teardown.
3. **The Behavioral Gate (`>= 50%` View Completion):** Watching 60–120+ seconds of a technical B2B walkthrough is one of the highest-signal self-selection behaviors on the open web. Crossing **`>= 50%` of Video #2** (or visiting a Stage 1/2 landing page) promotes the viewer into `YT_50Pct_HighIntent_30d`, **immediately suppresses Stage 1 & Stage 2 ads**, and triggers a synchronized multi-channel surround-sound push.
4. **Stages 3 & 4 (Mid-Step Escalation → Hand-Raiser Close):** `YT_50Pct_HighIntent_30d` plus matched site/CRM identities fan out across **LinkedIn**, **Meta**, **Google RLSA (+50%)**, and **YouTube Shorts** into a **message-matched Mid-Step Asset** (Interactive Product Tour, Custom Benchmark/Audit, or Live Workshop). Mid-Step engagers enter a tight **14-day Hand-Raiser Retargeting Sprint** paired with a **5-part behavioral email sequence** and real-time **Slack AE/SDR alerts** for Tier 1/2 ICP accounts.

---

## 2. Multi-Stage Waterfall & Behavioral Gate Architecture

```mermaid
flowchart LR
    subgraph S1["Stage 1: Cold YouTube Attraction (50% Budget)"]
        T1["Targeting: Custom Intent Keywords\n+ Competitor URLs + ICP Topics"]
        V1["Asset #1: Problem-Reframing /\nContrarian Teardown (60-120s)\nGoal: $0.03-$0.08 CPV"]
        T1 --> V1
    end

    G1{"Gate 1:\n>= 30% View or\nEngaged View?"}
    X1["Drop / No Remarketing Spend\n(Zero Waste on Skips)"]

    subgraph S2["Stage 2: YouTube Authority Remarketing (20% Budget)"]
        P1["Pool: YT_Stage1_Viewers_30d\n(Exclude Converters & Customers)"]
        V2["Asset #2: Deep Mechanism Walkthrough\n/ Customer Outcome Teardown (2-4 min)"]
        P1 --> V2
    end

    G2{"Behavioral Gate 2:\n>= 50% View of Asset #2\nOR Stage 1/2 Site Visit?"}
    X2["Cap at 3 Imp/Wk ->\nExpire After 30 Days"]

    subgraph S3["Stage 3: Multi-Channel Mid-Step Escalation (18% Budget)"]
        P2["Pool: YT_50Pct_HighIntent_30d\n+ Site/CRM Match Sync"]
        MC_LI["LinkedIn: Thought Leader\n& Proof Ads (Matched ICP)"]
        MC_META["Meta: Retargeting Carousels\n& 20s Proof Clips"]
        MC_RLSA["Google Search RLSA\n(+50% Bid Modifier)"]
        MC_SHORTS["YouTube Shorts:\n15-30s Next-Step Hooks"]
        MID_LP["Message-Matched Mid-Step LP:\nInteractive Product Tour /\nCustom Audit / Live Workshop"]
        P2 --> MC_LI
        P2 --> MC_META
        P2 --> MC_RLSA
        P2 --> MC_SHORTS
        MC_LI --> MID_LP
        MC_META --> MID_LP
        MC_RLSA --> MID_LP
        MC_SHORTS --> MID_LP
    end

    G3{"Gate 3:\nMid-Step Engaged\nor Stage 3 Ad Click?"}

    subgraph S4["Stage 4: 14-Day Hand-Raiser & Email/SDR Sync (12% Budget)"]
        HR_ADS["14-Day Hand-Raiser Retargeting\n(YT + LI + Meta + RLSA)\nOffer: Book Strategy / Arch Demo"]
        EMAIL["5-Part Behavioral Email Sequence\n(Synced to Exact Video #2 Topic)"]
        SLACK["Tier 1/2 ICP Slack Alert\n-> Contextual AE/SDR Follow-Up"]
        BOOK["Hand-Raiser Booking LP\n-> Instant AE Calendar +\nsGTM/OCT Stage-2 SQO Loop"]
        HR_ADS --> BOOK
        EMAIL --> BOOK
        SLACK --> BOOK
    end

    V1 --> G1
    G1 -- "No (<30%)" --> X1
    G1 -- "Yes (>=30%)" --> P1
    V2 --> G2
    G2 -- "No (<50%)" --> X2
    G2 -- "Yes (>=50%)" --> P2
    P2 -. "SUPPRESS Stage 1 & Stage 2 Ads\nImmediately Upon Entry" .-> S1
    P2 -. "SUPPRESS Stage 2 Ads" .-> S2
    MID_LP --> G3
    G3 -- "Yes" --> HR_ADS
    G3 -- "Yes (Known Email / Enriched)" --> EMAIL
    G3 -- "Yes (Tier 1/2 ICP)" --> SLACK
    BOOK -. "SUPPRESS All Stage 1-4 Acquisition Ads\nUpon Demo Booked / Open Opp" .-> P2
```

---

## 3. Canonical YAML Agent Execution Spec

Agents ingest this manifest directly to provision audiences, enforce suppressions, verify landing page scent and sGTM tracking before launch, and execute closed-loop mutations.

```yaml
playbook_id: "PB-01"
name: "YouTube Video Waterfall to Multi-Channel Hand-Raiser Engine"
status: "PROVEN"
version: "2.1.0"
owner_role: "Paid Media Lead / GTM Engineering"
autonomy_tier: "L3_SUPERVISED_CLOSED_LOOP"

budget_allocation:
  min_monthly_usd: 12000
  stage_split_pct:
    stage_1_cold_youtube: 50
    stage_2_yt_mechanism_remarketing: 20
    stage_3_multichannel_midstep: 18
    stage_4_handraiser_14d_sprint: 12
  daily_pacing_tolerance_pct: 15
  hard_monthly_cap_enforced: true

icp_and_triggers:
  target_segments: ["Mid-Market ($15K-$100K ACV)", "High-Velocity SMB ($8K-$25K ACV)", "PLG/PLS"]
  geos: ["US", "CA", "UK", "AU", "DACH"]
  stage_1_targeting:
    custom_intent_search_terms_min: 40
    competitor_domain_urls_min: 10
    in_market_and_topic_overlays: true
    placement_exclusions:
      - "mobile_app_categories_all"
      - "kids_and_gaming_channels"
      - "tv_screens_device_bid_minus_100pct"

stages:
  - stage_id: "S1_ATTRACTION"
    channel: "youtube_instream_and_shorts"
    asset_spec:
      type: "problem_reframing_or_contrarian_teardown_video"
      duration_sec: [60, 120]
      hook_window_sec: 5
      required_elements: ["status_quo_cost_hook", "pattern_interrupt_ui_or_diagram", "soft_cta_to_lp_or_watch"]
    bidding: "target_cpv_or_maximize_engaged_views"
    kpi_guardrails:
      cpv_usd_target: [0.03, 0.08]
      view_rate_pct_min: 22.0
    frequency_cap: "2_impressions_per_7d"
    audience_output: "YT_Stage1_Viewers_30d"

  - stage_id: "S2_AUTHORITY_MECHANISM"
    channel: "youtube_in_stream_and_in_feed_remarketing"
    audience_input: ["YT_Stage1_Viewers_30d"]
    exclusions: ["YT_50Pct_HighIntent_30d", "All_Site_Converters_180d", "CRM_Customers_And_Open_Opps"]
    asset_spec:
      type: "deep_mechanism_walkthrough_or_customer_teardown"
      duration_sec: [120, 240]
      required_elements: ["annotated_real_product_ui", "cited_customer_metric_claim_id", "visual_color_bridge_to_midstep_lp"]
    frequency_cap: "3_impressions_per_7d"
    behavioral_gate:
      condition: "video_2_view_completion_pct >= 50 OR stage_1_2_lp_session >= 30s"
      output_pool: "YT_50Pct_HighIntent_30d"
      immediate_suppression_targets: ["S1_ATTRACTION", "S2_AUTHORITY_MECHANISM"]

  - stage_id: "S3_MULTICHANNEL_MIDSTEP"
    audience_input: ["YT_50Pct_HighIntent_30d", "Matched_Site_Visitors_30d", "CRM_Account_Match_From_YT_LP"]
    channels:
      - platform: "linkedin"
        format: ["thought_leader_ad", "single_image_proof_card"]
        overlay: "ICP_Title_And_Company_Size_Filter"
        frequency_cap: "4_impressions_per_7d"
      - platform: "meta"
        format: ["retargeting_carousel", "20s_proof_clip"]
        placements: ["feed", "reels", "stories"]
        audience_network: false
        frequency_cap: "5_impressions_per_7d"
      - platform: "google_search_rlsa"
        bid_modifier_pct: "+50"
        scope: "Tier_1_NonBrand_And_Competitor_Search"
      - platform: "youtube_shorts"
        format: "15_to_30s_midstep_offer_hook"
        frequency_cap: "3_impressions_per_7d"
    destination_offer:
      type: "message_matched_midstep_asset"
      options: ["interactive_product_tour", "custom_benchmark_audit", "live_technical_workshop"]
      form_friction: "0_to_2_fields_work_email_only"

  - stage_id: "S4_HANDRAISER_AND_EMAIL_SDR_SYNC"
    trigger_gate: "midstep_asset_completed OR midstep_lp_engaged_45s OR stage_3_ad_click"
    window_days: 14
    paid_channels: ["youtube_shorts_and_instream", "linkedin_proof_cta", "meta_direct_offer", "google_rlsa_plus_75pct"]
    offer: "Book Custom Strategy / Architecture Demo (20 Min Live Stack Walkthrough)"
    email_sync:
      sequence_id: "SEQ_PB01_YT_WATERFALL_5PART"
      cadence_days: [0, 2, 5, 9, 13]
      suppress_on: ["demo_booked", "ae_reply", "unsubscribed"]
    sales_alert:
      condition: "icp_tier IN ['Tier_1', 'Tier_2'] AND (midstep_completed OR pricing_page_viewed)"
      channel: "slack_revops_hot_signals"
      sla_minutes: 15

full_stack_contract:
  message_match_rules:
    - "Video #2 thumbnail/diagram color tokens and headline phrase MUST mirror Mid-Step LP Hero H1 verbatim"
    - "Stage 3 LinkedIn/Meta ads MUST cite the same named customer metric introduced in Video #2"
    - "Stage 4 Hand-Raiser LP MUST echo the Mid-Step asset title and pre-populate known email/company fields"
  design_and_tone_tokens:
    palette_contract_ref: "Methodology_10_Color_Token_Contract"
    primary_cta_isolation: true
    wcag_min_contrast: 4.5
    voice: "Pragmatic senior operator; zero hype; claim-evidence citation required"
    banned_stock_imagery: true
  tracking_contract:
    architecture: "sGTM_First_Party_Subdomain"
    required_click_ids: ["gclid", "gbraid", "wbraid", "li_fat_id", "fbclid", "_fbc", "_fbp"]
    micro_events: ["yt_lp_engaged_30s", "midstep_tour_started", "midstep_tour_completed", "demo_form_submitted", "calendar_slot_booked"]
    offline_conversion_loop:
      fast_loop: "Demo_Booked_ICP_Qualified (within 2 hrs via sGTM/CAPI/OCT)"
      revenue_loop: "Stage_2_SQO_Value_Weighted & Closed_Won_ARR (daily CRM sync)"
    synthetic_qa_check_interval_hours: 6

global_exclusions:
  always_exclude_every_stage:
    - "CRM_Active_Customers"
    - "CRM_Open_Opportunities_Stage_1_Plus"
    - "CRM_Demo_Booked_Last_30d"
    - "Employees_And_Agencies_IP_And_Domain_List"
    - "Disqualified_Anti_ICP_Domains"

decision_engine:
  kill_rules:
    - metric: "stage_1_cpv_usd"
      condition: "> 0.14 after $1,500 spend"
      action: "PAUSE_VIDEO_VARIANT_AND_ROTATE_HOOK"
    - metric: "stage_2_to_50pct_completion_rate"
      condition: "< 12% after 3,000 impressions"
      action: "DIAGNOSE_VIDEO_2_PACING_AND_STAGE1_AUDIENCE_RELEVANCE"
    - metric: "stage_3_midstep_lp_cvr"
      condition: "< 4% after 250 clicks"
      action: "AUDIT_MESSAGE_MATCH_AND_LP_FRICTION_BEFORE_BID_CHANGE"
    - metric: "blended_cp_sqo_usd"
      condition: "> 1.5x target CP-SQO at Day 60 (with >= $15K spend and verified OCT)"
      action: "HALT_SCALE_ESCALATE_TO_HUMAN_OFFER_AUDIT"
  iterate_rules:
    - trigger: "stage_1_view_rate_pct < 20% OR hook_3sec_hold_pct < 32%"
      layer_to_mutate: "Layer_3_Creative_Hook_First_5_Seconds"
      do_not_mutate: ["bidding_strategy", "daily_budget"]
    - trigger: "stage_3_ctr >= 1.2% AND midstep_lp_cvr < 6%"
      layer_to_mutate: "Layer_4_Landing_Page_Hero_Scent_And_Friction"
      do_not_mutate: ["linkedin_or_meta_bids"]
    - trigger: "midstep_completed >= 40 AND handraiser_booking_rate < 8%"
      layer_to_mutate: "Layer_1_Stage4_Offer_And_Email_Sequence_Angles"
  scale_rules:
    - condition: "verified_sra_plus_oct_cp_sqo <= 1.0x target AND icp_match_rate >= 65% AND stage_2_50pct_pool_size >= 1500/mo"
      action: "INCREASE_STAGE_1_BUDGET_BY_20PCT_EVERY_14D_AND_PROPORTIONALLY_EXPAND_STAGES_2_TO_4"
```

---

## 4. Stage-by-Stage Execution Blueprint

### Stage 1: Cold YouTube Attraction Asset (50% of Playbook Budget)
- **Strategic Objective:** Purchase attention from verified in-category B2B researchers at `$0.03–$0.08` per engaged view while letting out-of-market viewers self-filter out for free inside the first 5 seconds.
- **Targeting Stack (Never Run Broad Open Targeting):**
  1. **Custom Intent Segments (Search Terms):** Build 2–3 tight Custom Segments containing 40–80 high-intent Google Search keywords your ICP actively types (pain queries, category tools, workflow bottlenecks, competitor pricing/alternatives). Google serves your YouTube ad to people who searched those exact terms on Google Search in the past 7–30 days.
  2. **Competitor & Ecosystem URL Custom Segments:** Add 10–25 competitor domains, category review directories (e.g., G2 category pages), and niche technical documentation hubs.
  3. **Hard Hygiene Exclusions (Enforced Day 1):** Exclude all 140+ mobile app categories, kids/gaming/music-video placements via curated exclusion lists, and apply a `-100%` device bid adjustment on **Connected TV screens** (non-clickable, poor B2B session handoff).
- **Asset #1 Creative Architecture (60–120 Seconds, Skippable In-Stream + 45s Shorts Cut):**
  - **0:00–0:05 (ICP Qualifier + Pattern Interrupt):** Call out the exact role and broken status quo immediately (*"If your RevOps team is still reconciling attribution across four spreadsheets every Monday..."*). This intentionally repels non-ICP viewers so they click *Skip* and save your budget.
  - **0:05–0:45 (Contrarian Reframe + Visual Proof):** Dismantle the common legacy approach using a crisp annotated diagram or real screen recording—never talking-head fluff or stock footage.
  - **0:45–1:15 (Tease the Mechanism + Soft CTA):** Introduce the core architectural shift and invite viewers to inspect the interactive breakdown (companion banner + video CTA card), while knowing 90%+ will advance via **video view completion** rather than an immediate click.
- **Audience Capture Rule:** Create Google Ads YouTube audience `YT_Stage1_Viewers_30d` capturing users who watched `>= 30%` (or recorded a 30s engaged view) of Asset #1 within 30 days.

### Stage 2: Authority & Mechanism Video Remarketing (20% of Playbook Budget)
- **Strategic Objective:** Deepen belief among self-selected Stage 1 viewers and isolate the highest-intent 15%–25% who willingly watch half or more of a technical B2B teardown.
- **Audience & Suppression Discipline:**
  - **Include ONLY:** `YT_Stage1_Viewers_30d`.
  - **Exclude Strictly:** `YT_50Pct_HighIntent_30d`, all site converters (`180d`), CRM open opportunities, and active customers.
  - **Frequency Cap:** Hard cap at **3 impressions per user per 7 days** (and 6 per 30 days) so viewers never experience remarketing fatigue.
- **Asset #2 Creative Architecture (2–4 Minutes, In-Stream + In-Feed Video):**
  - **0:00–0:15 (Continuity Callback):** Reference the Stage 1 problem explicitly (*"You saw why manual multi-region sync breaks at 50 accounts—here is the exact 3-step architecture Acme used to cut sync lag by 74%."*).
  - **0:15–2:30 (Deep Product Mechanism + Named Customer Outcome):** Walk through real cropped UI screens, workflow architecture, and verified before/after numbers. Display a **distinct visual motif** (e.g., a signature dark-slate architecture blueprint with an isolated emerald accent) that will be mirrored identically on the Stage 3 Mid-Step Landing Page.
  - **2:30–3:30 (Mid-Step Invitation):** Invite viewers to try the exact Interactive Tour / Benchmark Audit shown in the video.
- **The Behavioral Gate (`>= 50%` View Completion):**
  - Configure Google Ads Video View segment `YT_Asset2_50Pct_30d` (watched `>= 50%` of Asset #2).
  - Combine with `YT_Stage1_2_LP_Engaged_30d` (clicked Stage 1/2 companion CTA and spent `>= 30s` on site) into master cohort **`YT_50Pct_HighIntent_30d`**.
  - **Automated Exclusion Trigger:** The moment a cookie/user joins `YT_50Pct_HighIntent_30d`, Stage 1 and Stage 2 campaigns immediately exclude them so 100% of subsequent impressions graduate to Stage 3.

### Stage 3: Multi-Channel Mid-Step Escalation (18% of Playbook Budget)
- **Strategic Objective:** Surround `YT_50Pct_HighIntent_30d` buyers across the channels where they evaluate vendors and convert passive video viewers into **active, identified Mid-Step asset engagers**.
- **How Cross-Channel Signal Bridging Works (Solving the YouTube-to-LinkedIn/Meta Identity Gap):**
  - *Direct Inside Google Ecosystem:* `YT_50Pct_HighIntent_30d` natively powers **YouTube Shorts Stage 3 retargeting** AND **Google Search RLSA (`+50%` bid modifier)** on all non-brand & competitor BOFU keywords without requiring a prior site click!
  - *Bridging to LinkedIn & Meta:* Two parallel pipes feed LinkedIn Matched Audiences and Meta Custom Audiences:
    1. **Site-Click Bridge:** Every viewer who clicks through from Video #1 or Video #2 lands on a dedicated UTM-tagged route (`/yt-teardown/*`) where first-party sGTM fires LinkedIn Insight Tag + Meta CAPI + company-level IP/deanonymization (e.g., Clearbit/Vector/RB2B/6sense) into `Stage3_YT_Warm_30d`.
    2. **CRM & Account-Match Bridge:** Matched Tier 1/2 ICP accounts visiting `/yt-teardown/*` automatically sync via Reverse-ETL into a **LinkedIn Account + Buying-Committee Audience** (targeting the VP/Director Champion + Technical Evaluator + CFO inside those exact warming accounts).
- **Channel Execution Matrix (Stage 3):**
  - **LinkedIn (45% of Stage 3 spend):** Thought Leader Ads (founder/VP Solutions Engineer breaking down the exact customer metric from Video #2) + Single-Image Proof Cards driving to the Mid-Step Asset.
  - **Google Search RLSA (25% of Stage 3 spend):** `+50%` bid modifier on `YT_50Pct_HighIntent_30d` across all Tier 1 BOFU & Competitor Search campaigns so when these primed buyers search your category or brand, you own Position #1.
  - **Meta Retargeting (15% of Stage 3 spend):** 4-card Proof Carousels and 20-second vertical UI clips (`Audience Network = OFF`) driving to the Mid-Step Asset.
  - **YouTube Shorts (15% of Stage 3 spend):** Crisp 15–30s vertical reminder hooks explicitly saying *"Ready to test the exact workflow from our teardown? Run the 3-minute interactive tour—no sales call required."*
- **Message-Matched Mid-Step Asset Options (Pick One Core Offer):**
  - *SaaS / Technical Product:* **Ungated-First-Screen Interactive Product Tour** (Navattic / Storylane; gate optional custom PDF summary at Step 5 with Work Email only).
  - *Complex Enterprise / Advisory:* **Custom Benchmark / Stack Audit** or **Live 30-Min Technical Architecture Workshop**.

### Stage 4: 14-Day Hand-Raiser Retargeting & Synchronized Email/SDR Sprint (12% of Playbook Budget)
- **Entry Gate:** Viewer completes `>= 60%` of the Interactive Tour, submits work email for the Mid-Step Audit/Workshop, OR clicks a Stage 3 ad and visits `/pricing` or `/tour`.
- **14-Day Paid Hand-Raiser Blitz:** High-conviction, zero-fluff direct-response ads across YouTube, LinkedIn, Meta, and RLSA (`+75%` modifier) offering a **Concrete Commercial Next Step** (*"Book a 20-Min Custom Architecture Demo — Live Stack Mapping, Zero Generic Decks"*). Hard auto-expiry at Day 14 (dropping non-converters cleanly into a low-frequency 45-day nurture pool).
- **Synchronized 5-Part Behavioral Email Sequence (`SEQ_PB01_YT_WATERFALL_5PART`):**
  - **Day 0 (Within 5 mins of Mid-Step engagement):** Delivers the exact Mid-Step asset/summary + echoes the Video #2 mechanism in plain text. Zero pushy pitch.
  - **Day 2:** Named peer case study matching the exact workflow bottleneck shown in Video #2 + 3-bullet operational delta.
  - **Day 5:** 90-second Loom/UI clip answering the #1 implementation/InfoSec objection (*"How teams connect read-only in under 30 minutes"*).
  - **Day 9:** Direct value-first Hand-Raiser offer (*"Want us to map this directly against your [Stack/Vertical] setup in 20 mins? Pick a slot directly with a Solutions Engineer."*).
  - **Day 13:** Clean breakup / open-door resource (*"Closing the loop—here's our internal ROI worksheet if you revisit next quarter."*).
- **Real-Time Slack AE/SDR Alert (Tier 1 & Tier 2 ICP Only):** Fires when an identified contact or matched Tier 1/2 account completes the Mid-Step Asset or views `/pricing` post-YouTube engagement. Payload includes: `Account Name`, `ICP Tier`, `Video #2 Topic Cluster`, `Mid-Step Asset Completed`, `Pages Viewed`, and a pre-drafted non-creepy opener (*never* say *"I saw you watched 50% of our YouTube video"*—reference the Mid-Step asset or industry pain!).

---

## 5. Full-Stack LP, Design, Tone & Server-Side Tracking Contract

| Full-Stack Layer | Non-Negotiable Specification for PB-01 |
| :--- | :--- |
| **Message-Match & Scent Continuity** | Stage 3 Mid-Step LP H1 MUST mirror the core mechanism phrase from Video #2 verbatim. The hero graphic MUST reuse the exact UI screenshot or schematic frame shown at `0:45–1:30` of Video #2 so the buyer experiences instant visual recognition in `< 2` seconds. |
| **Visual Design & Color Token Isolation** | Match canvas polarity to Video #2's visual grammar (e.g., Dark-Mode `#0B1020` for DevOps/Security/Data; Light-Mode `#FFFFFF` for Finance/RevOps/HR). Reserve **1 isolated primary CTA color (`1%–3%` screen share)** strictly for `"Start 3-Min Interactive Tour"` (Stage 3 LP) and `"Pick Live Architecture Slot"` (Stage 4 LP). Minimum `4.5:1` body contrast and `7.0:1` button label contrast. |
| **Tone & Copy Discipline** | Peer-to-peer senior practitioner tone matching the speaker in Videos #1 and #2. Ban AI-slop clichés (*"unlock"*, *"seamless"*, *"revolutionary"*). Every quantified metric must carry an approved `claim_id` from the Claim-Evidence Library. |
| **LP Wireframe Structure** | **Stage 3 Mid-Step LP:** Stripped top nav (logo + trust badge), 55/45 Hero with immediate interactive embed or 1-field work email unlock, 3 peer proof cards, zero competing nav links. **Stage 4 Hand-Raiser LP:** Z-pattern capture hero, pre-filled known fields + mandatory open-text SRA (`"How did you hear about us?"`), instant live AE calendar modal on submit. |
| **Server-Side Tracking (sGTM / CAPI / OCT)** | First-party sGTM container on custom subdomain (`metrics.yourdomain.com`). Persist `gclid`, `gbraid`, `wbraid`, `li_fat_id`, `fbclid`, and `utm_content=pb01_s{1-4}_v{x}` in first-party cookies/localStorage across sessions. Fire **Fast-Loop CAPI/OCT** on `Demo_Booked_ICP_Qualified` (within 2 hrs) and **Value-Weighted Revenue OCT** on `Stage_2_SQO` and `Closed_Won_ARR` (daily CRM sync). |
| **Attribution Triangulation** | Because YouTube Stage 1/2 generates heavy **view-through & dark-funnel branded search lift**, never evaluate PB-01 on last-click Google Ads ROAS alone. Triangulate: **(1)** Self-Reported Attribution mentions (`"YouTube"`, `"saw your breakdown video"`), **(2)** Google Ads View-Through + RLSA Assisted SQOs, and **(3)** Geo-holdout or Branded Search lift during active flights. |

---

## 6. Performance Benchmarks & Unit Economics Targets

| Stage / Metric | Poor (Trigger Diagnosis) | Healthy Target Band | Top-Decile Benchmark |
| :--- | :---: | :---: | :---: |
| **Stage 1 CPV (In-Stream Engaged View)** | `> $0.14` | **`$0.03 – $0.08`** | `< $0.03` |
| **Stage 1 View Rate (`>= 30s` or Full)** | `< 18%` | **`25% – 38%`** | `40%+` |
| **Stage 2 `>= 50%` View Completion Rate** | `< 12%` | **`18% – 30%`** | `35%+` |
| **Stage 3 Multi-Channel CTR (LI / Meta / Shorts)** | `< 0.6%` | **`1.1% – 2.2%`** | `2.5%+` |
| **Stage 3 Mid-Step LP Conversion Rate** | `< 4.0%` | **`8% – 18%`** | `22%+` |
| **Stage 4 Mid-Step → Hand-Raiser Demo Rate** | `< 6%` | **`10% – 18%`** | `22%+` |
| **Demo → Stage 2 SQO Qualification Rate** | `< 35%` | **`50% – 65%`** | `70%+` |
| **Blended Pipeline-to-Spend Ratio (90d)** | `< 3.0x` | **`4.5x – 8.0x`** | `10.0x+` |

---

## 7. Agent Kill / Iterate / Scale Decision Matrix

Agents must **never blindly tweak bids** when a downstream metric underperforms. Follow the exact root-cause layer mapping below:

| Observed Signal | Probable Root Cause Layer | Mandatory Agent Diagnostic & Mutation | Forbidden Mutation |
| :--- | :--- | :--- | :--- |
| **Stage 1 CPV > $0.12 & View Rate < 18%** | Layer 3 (First 5s Hook) or Layer 8 (Placement Pollution) | Inspect placement report first (purge kids/apps/TV); if placements are clean, rotate Asset #1 first 5-second hook variant. | Do NOT raise max CPV bids or broaden to open affinity audiences. |
| **Stage 2 `< 12%` reach 50% view** | Layer 1/2 (Stage 1→2 Narrative Disconnect) or Layer 3 (Slow Pacing) | Check retention drop-off curve in Google Ads/YouTube Studio. If drop occurs at `0:05–0:15`, tighten continuity callback to Video #1. | Do NOT lower the behavioral gate below 50% (dilutes Stage 3 quality). |
| **Stage 3 High CTR (`>1.2%`) + Low Mid-Step LP CVR (`<4%`)** | Layer 4 (LP Scent Break / High Friction) or Layer 5 (Slow Load) | Audit mobile LCP (`< 2.0s`), verify H1 lexical mirror to Video #2, remove forced form gate ahead of Interactive Tour. | Do NOT pause LinkedIn/Meta/Shorts ads or cut Stage 3 bids. |
| **High Mid-Step Volume + Low ICP Match (`<50%`)** | Layer 8 (Stage 1 Custom Intent Too Broad) | Audit Stage 1 Custom Intent search terms; remove generic educational terms (`"what is X"`) and keep operational pain + competitor terms. | Do NOT turn off Stage 3/4 retargeting without fixing Stage 1 ingress. |
| **SRA Mentions Rising + Zero Platform SQOs** | Layer 5 (Broken sGTM / OCT / GCLID Drop) | Run synthetic click-ID persistence test across `/yt-teardown/*` -> `/demo` -> CRM; repair sGTM/OCT pipeline immediately. | Do NOT kill PB-01 based on broken last-click dashboard data. |
| **Verified CP-SQO `<= 1.0x` Target & Pool `>= 1,500/mo`** | Healthy Scaling Equilibrium | Scale Stage 1 budget `+20%` every 14 days while proportionally expanding Stage 2/3/4 budgets to preserve the `50 / 20 / 30` ratio. | Do NOT scale Stage 1 alone without raising Stage 2–4 caps (creates waterfall bottleneck). |

---

## 8. Common Failure Modes & Anti-Patterns

1. **Letting Connected TV & Mobile Gaming Apps Eat 60% of Stage 1 Spend:** Left at Google's defaults, YouTube campaigns dump budget onto toddlers watching cartoons on iPads and living-room smart TVs—producing artificially cheap `$0.01` CPVs with zero B2B buyers. *Fix:* Enforce app-category exclusions and `-100%` TV screen adjustments in the YAML pre-launch validator.
2. **Skipping the `>= 50%` Behavioral Gate & Retargeting All Stage 1 Impressions:** Sending LinkedIn ($12 CPC) and RLSA (+50%) spend to someone who saw 6 seconds of Video #1 destroys unit economics. The **50% view gate on Video #2** is the entire margin engine of PB-01.
3. **Forgetting to Suppress Stage 1 & Stage 2 Ads After Promotion:** Showing Video #1 to a buyer already watching Video #2—or showing `"Explore Our Tour"` to a prospect who already booked an AE demo—burns budget and signals amateur marketing operations.
4. **Creepy SDR Outreach ("Saw You Watched Our YouTube Ad"):** Triggering Slack alerts on Tier 1/2 Mid-Step engagement is high-leverage *only* when the SDR anchors outreach to the Mid-Step asset or industry problem—never exposing surveillance telemetry.
5. **Evaluating PB-01 on 7-Day Last-Click ROAS:** Cold YouTube viewers rarely convert inside a 7-day click window. Always evaluate on a **45–90 day cohort window** using triangulated SRA + Assisted RLSA + OCT SQO data.

---

## Related Playbooks & Templates

- **Schema & Lifecycle Governance:** [PB-00: Agent Playbook Schema, Autonomy Contracts & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md)
- **Adjacent Agent Playbooks:** [PB-02: Interactive Tool / Grader Magnet → Retargeting Blitz](./02-interactive-tool-magnet-to-retargeting-blitz.md) · [PB-03: Competitor Displacement Surround-Sound](./03-competitor-displacement-surround-sound.md)
- **Core Methodologies:** [07. Full-Stack Agentic Demand Systems](../03-core-methodologies/07-full-stack-agentic-demand-systems.md) · [08. Multi-Channel Paid Funnels & Orchestration](../03-core-methodologies/08-multi-channel-paid-funnels-and-orchestration.md) · [09. High-Traffic B2B Acquisition Engines](../03-core-methodologies/09-high-traffic-b2b-acquisition-engines.md) · [10. End-to-End Conversion Engineering](../03-core-methodologies/10-landing-pages-tracking-and-message-match.md)
- **Execution SOPs & Templates:** [SOP 04: Paid Creative Testing](../05-sops/04-paid-creative-testing-sop.md) · [SOP 06: Full-Funnel Google Ads & Multi-Channel Setup](../05-sops/06-full-funnel-google-multichannel-setup-sop.md) · [Template 08: Multi-Channel Funnel & LP Blueprint](../06-templates/08-multichannel-funnel-and-lp-blueprint.md)
- **Measurement:** [01. Hybrid Attribution Framework](../04-measurement-and-analytics/01-hybrid-attribution-framework.md) · [02. Incrementality Testing & MMM](../04-measurement-and-analytics/02-incrementality-and-mmm.md)
