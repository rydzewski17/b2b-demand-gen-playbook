# `[PROVEN]` PB-06: Live Teardown Workshop → 4-Cohort Attendance Waterfall → Hand-Raiser Conversion

> **Status:** `[PROVEN]` | **Playbook ID:** `PB-06` | **GTM Motions:** Mid-Market Sales-Led, Enterprise ABM, B2B Advisory & Hybrid PLG/PLS (`$20K – $250K+ ACV`) | **Primary Owner:** Demand Gen / Field & Events Lead + Solutions Engineering + RevOps | **Recommended Autonomy:** `L3` Multi-Layer Supervised Orchestration | **Min Campaign Budget:** `$8K – $35K / workshop` (`1–2` Live Workshops/Month) | **Category:** Events & Field | **Entry Level:** Basic

---

## 1. Strategic Premise & Why Legacy "Pitch Webinars" Destroy Pipeline

Traditional B2B webinars are notorious MQL graveyards: marketing runs a 45-minute corporate slide deck titled *"The Future of Digital Transformation,"* collects `400` registrations (half non-ICP, `68%` no-shows), dumps all `400` names indiscriminately into an SDR sequence the next morning saying *"Thanks for registering—want 15 minutes?"*, and wonders why connect rates sit at `0.8%` while attendees unsubscribe.

**PB-06 replaces corporate webinars with an engineered Live Practitioner Teardown Waterfall** built on three behavioral realities:

1. **Practitioners Register for Live Teardowns, Never Pitch Decks:** Senior B2B buyers gladly block 45 minutes to watch a Principal Architect, VP, or recognizable peer customer **tear down real architectures, live dashboards, anonymized benchmarks, or broken workflows in real time**—especially when co-promoted via trusted industry newsletters and ecosystem partners.
2. **Registration Is Not Intent—Attendance Depth & Engagement Are:** A registrant who no-showed (`Cohort C`) has experienced **zero** minutes of your point of view; calling them with a hard demo ask immediately triggers spam complaints. Conversely, a buyer who stayed for `>= 60%` of the workshop and voted `"Evaluating within 90 days"` in the live poll (`Cohort A`) is `6x–12x` more likely to convert into a Stage 2 SQO if reached within `2 hours` with contextual follow-up.
3. **50%+ of Pipeline Comes From Post-Event On-Demand Graduations (`Cohort D`):** Busy VPs register specifically to get the recording, watch it on 1.5x speed two nights later, and drop off into a black hole unless your replay hub tracks watch depth (`>= 50%`) and **automatically graduates them into Cohort A's Hot Hand-Raiser track**.

### ACV & Motion Calibration

| ACV Band & Motion | Workshop Format & Cadence | Target ICP Registrations / Event | Live Attendance Target | Stage 3 Scarcity-Capped Offer |
| :--- | :--- | :---: | :---: | :--- |
| **Mid-Market (`$20K – $75K ACV`)** | `45-Min` Live Product & Architecture Teardown (`2x/mo`) | `250 – 600` ICP Registrants | `35% – 48%` Live | `"1-on-1 Live Implementation Teardown (12 Slots / Week)"` |
| **Enterprise (`$75K – $250K+ ACV`)** | `45-Min` Peer Customer + Principal Architect Deep-Dive (`1x/mo`) | `100 – 250` Tier 1/2 Registrants | `40% – 55%` Live | `"Private Team Implementation Teardown (6 SE Slots / Week)"` |
| **B2B Services / Advisory (`$50K+`)** | `60-Min` Partner-Led Live Audit & Benchmark Clinic (`1x/mo`) | `120 – 300` Exec Registrants | `42% – 55%` Live | `"1-on-1 Live Diagnostic Teardown (8 Partner Slots / Month)"` |

---

## 2. End-to-End Multi-Stage Architecture

```mermaid
flowchart LR
    subgraph S1["Stage 1: Multi-Channel ICP Workshop Acquisition"]
        DIST["LinkedIn + Meta + YouTube Ads\n+ Niche B2B Newsletters\n+ Ecosystem Partner Co-Promo"]
        REG["Event Registration LP\n(Practitioner Teardown Agenda +\n3-4 Enriched Fields + 1-Click Calendar Add)"]
        LIVE["Live 45-Min Teardown Workshop\n(Zoom / Goldcast: Real Stack Audit +\n2 Diagnostic Polls + Live Q&A)"]
    end

    subgraph GATE["Behavioral Gate: 4-Way Post-Event Split (Zoom/Goldcast -> Warehouse -> CRM)"]
        CA["Cohort A: HOT\n(Attended >= 60% +\nPoll or Q&A Engaged)"]
        CB["Cohort B: WARM\n(Attended < 60%\nPartial Drop-Off)"]
        CC["Cohort C: UNEXPOSED\n(Registered No-Show\n0% Live Exposure)"]
        CD["Cohort D: DELAYED HIGH INTENT\n(Watched On-Demand Replay >= 50%\nvia Wistia / Goldcast Webhook)"]
    end

    subgraph S2["Stage 2: Cohort-Specific Multi-Channel Orchestration"]
        HOT_TRK["Cohort A Hot Track:\nImmediate 1:1 AE/SDR Follow-Up (< 2h)\n+ 14-Day Direct Hand-Raiser Retargeting\n(LinkedIn + Meta + YouTube)"]
        CLIP_TRK["Cohort B & C Recovery Track:\n90s Highlight Clip Ads (YT/LI/Meta)\n+ Timestamped Chapter Replay Email\n(Drives Watch Completion)"]
    end

    subgraph S3["Stage 3: Scarcity-Capped Hand-Raiser Conversion"]
        LP3["Hand-Raiser LP:\n1-on-1 Live Implementation Teardown\n(Urgency-Capped Weekly SE Slots +\nInstant Calendar Routing)"]
        CRM["CRM Stage 2 SQO & Closed-Won ARR\n(LinkedIn CAPI + Meta CAPI + Google OCT\n+ Auto-Suppress Booked Leads)"]
    end

    DIST --> REG
    REG --> LIVE
    LIVE --> CA
    LIVE --> CB
    LIVE --> CC
    CA --> HOT_TRK
    CB --> CLIP_TRK
    CC --> CLIP_TRK
    CLIP_TRK -- "On-Demand Replay Hub\n(Tracks Watch Depth %)" --> CD
    CD -- "AUTO-GRADUATES\nINTO COHORT A TRACK" --> HOT_TRK
    HOT_TRK --> LP3
    LP3 --> CRM
    CRM -. "Suppress Booked Slots &\nOpen Opps Across All Ad Pools" .-> S2
    CRM -. "Offline Stage 2 SQO Value\nFeedback (CAPI / OCT)" .-> DIST
```

---

## 3. Machine-Readable Agent Execution Spec (`YAML`)

```yaml
playbook_id: "PB-06"
name: "Live Teardown Workshop to 4-Cohort Attendance Waterfall and Hand-Raiser Conversion"
status: "PROVEN"
version: "2.0"
autonomy_level: "L3_SUPERVISED_ORCHESTRATION"
gtm_motions: ["mid_market_sales_led", "enterprise_abm", "b2b_services_advisory", "hybrid_pls"]
acv_band_usd:
  min: 20000
  target: 65000
  max: 250000

targeting_invariants:
  min_icp_registrant_match_pct: 65
  linkedin_audience_network: false
  meta_audience_network: false
  hard_suppressions:
    - "SUPP_Active_Customers"
    - "SUPP_Open_Opportunities_Stage2Plus"
    - "SUPP_Competitors"
    - "SUPP_Internal_Employees"
    - "SUPP_Recent_Teardown_Booked_30d"

stages:
  stage_1_workshop_acquisition:
    promotion_window_days: 14
    channels:
      - channel: "linkedin_paid"
        formats: ["speaker_thought_leader_ad", "single_image_agenda_card", "30s_speaker_hook_video"]
        targeting: "named_tier1_tier2_accounts_and_icp_titles"
      - channel: "meta_paid"
        formats: ["9x16_speaker_teardown_preview", "4x5_contrast_agenda_card"]
        targeting: "crm_icp_lookalike_and_warm_site_visitors"
      - channel: "youtube_paid"
        formats: ["30s_skippable_in_stream_custom_intent"]
      - channel: "b2b_newsletters"
        placements: ["dedicated_or_primary_sponsor_slot_in_practitioner_newsletters"]
        lp_variant: "/lp/workshop-[slug]-partner"
      - channel: "partner_co_promotion"
        format: "co_hosted_speaker_and_mutual_email_swap"
        utm_tracking: "utm_source=partner&utm_medium=co-promo&utm_campaign=pb06-[slug]"
    registration_lp:
      url_pattern: "/lp/workshop-[slug]"
      visible_fields: ["work_email", "full_name", "role_or_stack_question", "sra_how_did_you_hear"]
      post_submit_mandatory: "1_click_calendar_add_google_outlook_ics"
      reminder_cadence: ["t_minus_48h_email_with_preread", "t_minus_24h_email", "t_minus_1h_email_and_optional_sms", "t_minus_10m_direct_join_link"]

  behavioral_gate_4_cohort_split:
    data_pipeline: "zoom_or_goldcast_webhook -> cloud_warehouse -> crm_and_reverse_etl_ad_platforms"
    sync_sla_hours_post_event: 2
    cohorts:
      cohort_a_hot:
        criteria: "live_attendance_pct >= 60 AND (poll_answered == true OR qa_submitted == true OR cta_clicked == true) AND icp_fit == true"
        crm_tag: "PB06_Cohort_A_Hot"
        ad_pool: "PB06_S2_CohortA_HandRaiser_14d"
      cohort_b_warm:
        criteria: "live_attendance_pct > 0 AND live_attendance_pct < 60 AND icp_fit == true"
        crm_tag: "PB06_Cohort_B_Warm"
        ad_pool: "PB06_S2_CohortBC_HighlightClips_21d"
      cohort_c_unexposed:
        criteria: "registered == true AND live_attendance_pct == 0 AND icp_fit == true"
        crm_tag: "PB06_Cohort_C_NoShow"
        ad_pool: "PB06_S2_CohortBC_HighlightClips_21d"
      cohort_d_delayed_high_intent:
        criteria: "on_demand_replay_watch_pct >= 50 AND icp_fit == true AND cohort != cohort_a_hot"
        tracking_source: "wistia_or_goldcast_or_vimeo_engagement_webhook"
        crm_tag: "PB06_Cohort_D_Replay_Graduated"
        auto_graduation_action: "IMMEDIATELY_PROMOTE_TO_COHORT_A_HOT_TRACK_AND_REMOVE_FROM_BC_POOL"

  stage_2_cohort_orchestration:
    cohort_a_and_graduated_d:
      sales_followup:
        sla_hours: 2
        channel: "1_to_1_ae_or_sdr_email_and_linkedin"
        mandatory_personalization: ["exact_poll_answer", "exact_qa_question_or_replay_chapter_watched", "workshop_deliverable_artifact"]
      paid_retargeting:
        window_days: 14
        channels: ["linkedin_single_image_and_video", "meta_feed_and_reels", "youtube_in_stream"]
        creative: "direct_1on1_implementation_teardown_invite_with_speaker_face"
        freq_cap_7d_per_channel: 3
        destination_lp: "/lp/1on1-implementation-teardown"
    cohort_b_and_c:
      email_sequence:
        trigger_delay_hours: 3
        touches:
          - day: 0
            content: "Timestamped chapterized replay links (e.g., 04:12 Bottleneck Audit, 18:40 Live Fix, 31:05 ROI Math) + 1-page PDF cheat sheet"
          - day: 4
            content: "90-second single-insight video clip answering top audience Q&A question + link to replay chapter"
          - day: 9
            content: "Final replay highlight + soft invitation to 1-on-1 Live Implementation Teardown"
      paid_retargeting:
        window_days: 21
        channels: ["youtube_in_stream_and_shorts", "linkedin_video", "meta_reels_and_feed"]
        creative: "90_second_highest_retention_teardown_highlight_clip"
        freq_cap_7d_per_channel: 2
        destination_lp: "/lp/workshop-[slug]-replay"
        exit_trigger: "replay_watch_pct >= 50 -> AUTO_GRADUATE_TO_COHORT_A"

  stage_3_hand_raiser_conversion:
    destination_lp: "/lp/1on1-implementation-teardown"
    lp_archetype: "high_intent_scarcity_hand_raiser"
    offer: "1-on-1 Live Implementation Teardown (25 Min with Solutions Engineer)"
    urgency_mechanism:
      type: "genuine_solutions_engineer_capacity_cap"
      weekly_slot_cap: 12
      live_remaining_counter: "synced_from_chili_piper_or_revenuehero_round_robin_availability"
      fake_countdown_timers_allowed: false
    form_fields_visible: ["work_email", "full_name", "current_stack_or_bottleneck", "sra_how_did_you_hear"]
    instant_calendar_modal: true

tracking_and_reward_loop:
  server_side_endpoint: "https://metrics.yourdomain.com"
  click_id_persistence_days: 90
  captured_ids: ["li_fat_id", "fbclid", "gclid", "gbraid", "wbraid", "utm_source", "utm_campaign", "partner_id"]
  offline_conversions:
    fast_loop: { event: "ICP_Qualified_Workshop_Reg_AND_CohortA_Graduate", platforms: ["linkedin_capi", "meta_capi", "google_oct"] }
    core_loop: { event: "Stage_2_SQO_From_Workshop_Cohort", platforms: ["linkedin_capi", "meta_capi", "google_oct"], value_formula: "expected_acv * segment_win_rate" }
    truth_loop: { event: "Closed_Won_ARR", platforms: ["linkedin_capi", "meta_capi", "google_oct"] }
  synthetic_qa_interval_minutes: 60

budget_split_pct:
  stage_1_linkedin_paid_registration: 35
  stage_1_meta_and_youtube_registration: 20
  stage_1_newsletter_sponsorships_and_partner_boost: 20
  stage_2_cohort_bc_90s_highlight_clip_retargeting: 15
  stage_2_and_3_cohort_ad_hand_raiser_retargeting: 10

circuit_breakers:
  - name: "icp_reg_quality_guard"
    condition: "icp_registrant_match_pct < 45% after 75 registrations on any channel"
    action: "auto_pause_non_icp_adset + tighten_title_or_work_email_gate"
  - name: "webhook_split_failure_halt"
    condition: "zoom_or_goldcast_warehouse_sync_delayed > 4h post_event"
    action: "hold_automated_cohort_emails + alert_revops_p1"
  - name: "se_calendar_overflow"
    condition: "available_weekly_teardown_slots == 0"
    action: "switch_lp_cta_to_next_week_priority_waitlist + throttle_stage3_retargeting"

hitl_approval_gates:
  - "Workshop technical teardown agenda, live poll questions, and guest speaker approval"
  - "Newsletter sponsorship insertions and partner co-promo copy"
  - "Cutting 90-second highlight clips within 24 hours post-event"
```

---

## 4. Stage-by-Stage Execution Playbook

### Stage 1: Multi-Channel High-Intent ICP Registration (`75%` of Campaign Budget)

**1. Engineer a "No-Pitch" Practitioner Teardown Format:**
- **Title Formula:** *"Live Teardown: How [Peer Company / Principal Architect] Fixed [Specific Bottleneck] in [Timeframe] (Real Stack, Zero Slides)"* — never *"Best Practices for Modern Digital Transformation."*
- **Run-of-Show (`45` Minutes Sharp):**
  - `00–05m`: Quantify the exact broken workflow + fire **Live Poll #1** (*"Which bottleneck hurts your team most right now?"* — tags CRM pain theme).
  - `05–30m`: Live screen-share teardown of real architecture, anonymized configs, failure points, and exact fix.
  - `30–35m`: Fire **Live Poll #2 (Buying Readiness Signal)** (*"Would you like our Solutions Engineer to run this exact 25-minute teardown on your stack?"* — options: `Yes, this week` / `Maybe next quarter` / `Just learning today`).
  - `35–45m`: Unscripted live Q&A + direct pinned link to the **1-on-1 Live Implementation Teardown** LP.

**2. Five-Channel ICP Acquisition Mix (`14-Day` Promotion Sprint):**
- **LinkedIn (`35%`):** Boost a speaker Thought Leader Ad announcing the live teardown + high-contrast agenda card targeting Tier 1/2 accounts and exact practitioner titles (`LAN = OFF`, `Audience Expansion = OFF`).
- **Meta & YouTube (`20%`):** `30s` vertical/in-stream video of the speaker showing a 5-second glimpse of the broken architecture being fixed (`"Stop guessing—watch us tear down a live production setup Thursday at 11am ET"`).
- **Niche B2B Newsletters (`20%`):** Sponsor 1–2 trusted practitioner newsletters read by your exact ICP (e.g., DevOps, FinOps, CISO, RevOps briefings) pointing to a co-branded registration LP (`/lp/workshop-[slug]-partner`).
- **Partner Co-Promotion (`0%` Media / Shared Lift):** Co-host with a complementary non-competing ecosystem vendor (e.g., Snowflake partner, AWS SI, or adjacent SaaS) who emails their ICP list and brings a technical co-speaker—splitting co-registrants cleanly via opt-in checkbox.

**3. Event Registration LP & Attendance Lift Engineering:**
- Keep the registration form to `3–4` visible fields (`Work Email`, `Full Name`, `1 Stack/Bottleneck Dropdown`, mandatory SRA) — block freemail domains (`gmail.com`, `yahoo.com`) softly with *"Please use your work email to receive the workshop architecture templates."*
- **Mandatory 1-Click Calendar Add (Increases Live Attendance by `+12%–18%`):** Immediately on confirmation (and in the `T+1 min` email), display prominent **1-Click Add to Google Calendar / Outlook / Apple `.ics`** buttons pre-populated with the unique Zoom/Goldcast join URL. Follow with a crisp 4-touch reminder sequence (`T-48h`, `T-24h`, `T-1h`, `T-10m`).

---

### Behavioral Gate: The 4-Way Post-Event Attendance & Replay Split

Within **2 hours** of workshop end, ingest attendance logs, duration minutes, poll votes, and Q&A transcripts from **Zoom or Goldcast** into your **Cloud Warehouse** (Snowflake/BigQuery via Fivetran/Census/native webhook), enrich ICP fit, and execute a deterministic **4-Way Split** to CRM and Ad Platforms:

| Cohort | Exact Qualification Logic | Buyer Psychology State | Immediate Routing & Sync Action |
| :--- | :--- | :--- | :--- |
| **Cohort A — Hot** | Attended `>= 60%` (`>= 27` of `45m`) **AND** engaged in Poll, Q&A, or in-session CTA (`ICP Fit = True`) | **High Conviction / Active Pain** — experienced full mechanism and signaled live engagement | Push to `PB06_Cohort_A_Hot` in CRM + P1 Slack alert (`< 2h` AE/SDR follow-up) + sync to **14-Day Hand-Raiser Ad Pool**. |
| **Cohort B — Warm** | Attended `> 0%` and `< 60%` (`ICP Fit = True`) | **Curious, Pulled Into a Meeting** — saw hook but missed live teardown payoff & ROI | Push to `PB06_Cohort_B_Warm` + send timestamped replay email starting at minute `15:00` + sync to **21-Day 90s Highlight Clip Ad Pool**. |
| **Cohort C — Unexposed** | Registered (`0%` live attendance, `ICP Fit = True`) | **Interested in Topic, Zero Exposure** — never heard your POV; hard sales pitch will fail | Push to `PB06_Cohort_C_NoShow` + **BLOCK SDR outbound** + send chapterized replay email + sync to **21-Day 90s Highlight Clip Ad Pool**. |
| **Cohort D — Delayed High Intent** | Watched **On-Demand Replay `>= 50%`** on hosted replay hub (`Wistia / Goldcast / Vimeo` webhook + known email/cookie) | **High Self-Directed Intent** — chose to spend `22+` minutes watching your teardown on their own time | **AUTO-GRADUATE INTO COHORT A:** Remove from `B/C` clip pool -> immediately promote to **Cohort A's 1:1 AE/SDR Follow-Up + 14-Day Hand-Raiser Ad Track**. |

---

### Stage 2: Cohort-Specific Multi-Channel Orchestration (`25%` of Budget)

**Track 1 — Cohort A (Hot) & Auto-Graduated Cohort D (Delayed High Intent):**
- **Immediate 1:1 AE/SDR Contextual Follow-Up (`< 2h` SLA):** Reference their **exact poll answer, Q&A question, or the replay chapter they watched**—and deliver the promised teardown template/checklist immediately. Never send a generic *"How did you like our webinar?"* blast.

> **Example Cohort A / Graduated Cohort D Outreach:**
> **Subject:** `Your Q&A on [Exact Topic] + the teardown template`
>
> *[First Name] — thanks for joining the live teardown (and for dropping that question on [Exact Q&A / Poll Bottleneck]). Attached is the exact [Architecture Checklist / Cost Model] our Principal Engineer walked through at minute 22.*
>
> *Since you flagged [Poll Bottleneck], we reserved 12 private 1-on-1 implementation teardown slots this week where [Engineer Name] maps that exact fix onto your stack in 25 minutes—zero slide decks. Happy to grab you one of the remaining Thursday slots here: [Direct Link to `/lp/1on1-implementation-teardown`].*

- **14-Day Direct Hand-Raiser Retargeting (`LinkedIn + Meta + YouTube`):** Serve high-frequency (`<= 3 imp/wk/channel`), speaker-fronted ads exclusively to `Cohort A + D` inviting them straight to the **1-on-1 Live Implementation Teardown** LP.

**Track 2 — Cohort B (Partial Attendee) & Cohort C (Registered No-Show):**
- **Timestamped Chapterized Replay Email (`T+3h`, `Day 4`, `Day 9`):** Do not send a lazy *"Watch the 45-minute recording"* link. Break the replay into **clickable 3-minute chapter timestamps** hosted on your Wistia/Goldcast replay hub (e.g., `04:12 — The 3 Hidden Config Errors`, `18:40 — Live Fix Demo`, `31:05 — Real Customer Payback Math`) with a known-visitor email token (`?wemail={{email}}`) so watch depth triggers **Cohort D auto-graduation** cleanly.
- **90-Second Highlight Clip Ads (`YouTube + LinkedIn + Meta`, `21 Days`):** Within 24 hours of the live session, clip the **single sharpest 90-second aha-moment** from the teardown (with burned-in captions and live UI zoom) and run it across YouTube Shorts/In-Stream, LinkedIn Video, and Meta Reels exclusively to `Cohort B & C`. Every click routes to the chapterized replay hub—converting cold no-shows into **Cohort D** graduates.

---

### Stage 3: Scarcity-Capped "1-on-1 Live Implementation Teardown" LP

All Cohort A/D emails, 14-day Hand-Raiser ads, and in-replay CTAs drive to `/lp/1on1-implementation-teardown`:
- **Offer Specificity:** Positions the call as a **working technical session with a Solutions Engineer / Principal Architect**, not a generic SDR qualification script.
- **Authentic Urgency-Capped Slots:** Display real weekly Solutions Engineer capacity (e.g., *"12 Live Implementation Teardown Slots / Week — 4 Remaining for [Current Week]"*) synced directly to your Chili Piper / RevenueHero round-robin pool. **Never use fake ticking countdown timers**—when weekly capacity hits `0`, automatically flip the CTA to *"Reserve Next Week's Priority Teardown Slot"* and throttle Stage 3 ad spend.

---

## 5. Full-Stack Landing Page, Design, Tone & Tracking Contract

### A. Three-Page Scent Continuity Chain

| Page & URL | Traffic Source | Mandatory Scent Continuity Elements | Conversion Mechanism |
| :--- | :--- | :--- | :--- |
| **1. Event Registration LP** (`/lp/workshop-[slug]`) | LinkedIn, Meta, YouTube, Newsletters, Partners | Mirrors exact teardown title, shows **real speaker headshots + credentials**, concrete timestamped 45-min agenda (zero vague fluff), and redacted preview of the artifact attendees get. | `3–4` visible fields + Mandatory SRA -> Confirmation page with **1-Click Google/Outlook/`.ics` Calendar Add**. |
| **2. Chapterized On-Demand Replay Hub** (`/lp/workshop-[slug]-replay`) | Cohort B/C Replay Emails + 90s Highlight Clip Ads | Same visual banner & speaker framing; interactive clickable chapter timeline beneath Wistia/Goldcast player; persistent sticky CTA bar (`"Want Us to Run This Teardown on Your Stack?"`). | Known-visitor webhook tracks watch `%` -> auto-fires **`Cohort D` Graduation** at `>= 50%` watch depth. |
| **3. 1-on-1 Teardown Hand-Raiser LP** (`/lp/1on1-implementation-teardown`) | Cohort A/D 1:1 Follow-Up + 14-Day Hand-Raiser Ads | Features the **exact workshop speaker/SE** pictured on the page (*"Book Your 25-Min 1-on-1 Teardown With [Speaker]'s Engineering Team"*), real weekly slot availability pill, and 3-artifact walk-away checklist. | Pre-filled/shortened `3-field` form + Instant SE/AE Calendar Modal. |

### B. Stage 3 Hand-Raiser LP Wireframe (`/lp/1on1-implementation-teardown`)

1. **Block 1 — Speaker-Continuity Capture Hero (Z-Pattern):** Stripped header (Logo + live slot badge `"4 of 12 Teardown Slots Open This Week"`). Left column: H1 `"Get a Private 1-on-1 Live Implementation Teardown"`, speaker portrait + role badge, 3 concrete takeaways (*1. Live diagnostic of your stack; 2. Bottleneck fix blueprint; 3. Written 30-day rollout plan*). Right column: Elevated form card (`Work Email`, `Full Name`, `Current Stack/Bottleneck`, SRA) + Isolated Primary CTA `"Claim Your Teardown Slot"`.
2. **Block 2 — Micro-Trust & Workshop Social Proof:** 5–6 monochrome ICP logos + `2` crisp verbatim quotes from recent workshop attendees (`"Most practical 45 minutes I've attended all year — VP Engineering, Acme"`).
3. **Block 3 — Deliverable Artifact Preview:** High-DPI redacted screenshot of the actual 1-page architecture roadmap delivered after the 1-on-1 teardown.
4. **Block 4 — Short Objection FAQ (`4` Items):** *Do I need to grant system access? (No—screen-share or anonymized schema)*; *Who runs the session? (Solutions Engineer + Account Lead)*; *Is there any cost or obligation? (Free, no commitment)*; *What if this week's slots are full? (Auto-books next week)*.

### C. Design, Color & Tone Token Contract

| Token Dimension | Enforced Specification |
| :--- | :--- |
| **Visual Polarity & Contrast** | Clean neutral canvas (`#FFFFFF` / `#F8FAFC` light or `#0B1220` / `#131C31` dark for Dev/Infra); Primary ink `>= 7.0:1`, body/muted ink `>= 4.5:1` WCAG AA; `1.5px` visible input borders. |
| **Isolated Primary CTA Token** | Reserve **1 high-contrast action hex** (`1%–3%` screen share, `>= 7.0:1` text contrast) exclusively for `"Save My Live Seat"`, `"Add to Calendar"`, and `"Claim Your Teardown Slot"`. Never paint agenda icons or badges in CTA color. |
| **Real Human + Real UI Visuals** | Real high-res portraits of the actual practitioner speakers + real cropped UI / architecture schematics. Zero stock-photo "webinar host with headset" imagery. |
| **Practitioner Tone & Anti-Slop** | Specific, workshop-grade, zero hype. Ban `"thought leadership webinar"`, `"unlock next-gen value"`, `"exclusive secrets"`. State concrete minute-by-minute deliverables and honest prerequisites. |

### D. Server-Side Tracking, Replay Webhooks & Attribution Contract

- **Click-ID & Partner Persistence (`sGTM`):** Capture `li_fat_id`, `fbclid`, `gclid`, `gbraid`, `wbraid`, `utm_source`, `utm_campaign`, and `partner_id` into first-party `90-day` cookies -> hidden registration form fields -> CRM Campaign Member record.
- **Event & Replay Plumbing:**
  - Zoom/Goldcast API -> Warehouse (`raw_workshop_attendance`) within `2 hours` post-event.
  - Wistia/Goldcast/Vimeo player webhook (`percent_watched >= 50`) -> Warehouse (`raw_replay_engagement`) -> Reverse-ETL updates CRM Campaign Member status to `Cohort_D_Graduated` and triggers instant Slack/CRM routing + swaps ad platform Custom Audiences (`remove B/C`, `add A/D`).
- **Offline Conversion Feedback:** Fire deduplicated `ICP_Qualified_Workshop_Reg` (Fast Loop) and value-weighted **`Stage_2_SQO_From_Workshop_Cohort`** + **`Closed_Won_ARR`** (Core/Truth Loop) back to LinkedIn CAPI, Meta CAPI, and Google OCT so acquisition algorithms learn to find **attendees who buy**, not cheap serial webinar collectors.

---

## 6. Budget Split & Directional Benchmarks

### Per-Workshop Campaign Budget Allocation Blueprint

| Stage & Channel | Budget Share | Lean Workshop (`$10K`) | Scale Workshop (`$30K`) | Primary KPI |
| :--- | :---: | :---: | :---: | :--- |
| **Stage 1: LinkedIn Paid Registration (TLA + Agenda Cards)** | `35%` | `$3,500` | `$10,500` | Cost per ICP Registrant (`CP-ICP-Reg`) |
| **Stage 1: Meta & YouTube Video Teardown Promo** | `20%` | `$2,000` | `$6,000` | Cost per ICP Registrant & Incremental Reach |
| **Stage 1: Niche B2B Newsletter Sponsorships + Partner Boost** | `20%` | `$2,000` | `$6,000` | High-Attendance ICP Registrations & Borrowed Trust |
| **Stage 2: Cohort B & C `90s` Highlight Clip Ads (`YT/LI/Meta`)** | `15%` | `$1,500` | `$4,500` | On-Demand Replay `>= 50%` Graduation Rate (`Cohort D`) |
| **Stage 2 & 3: Cohort A & D 14-Day Hand-Raiser Retargeting** | `10%` | `$1,000` | `$3,000` | 1-on-1 Teardown Bookings & Stage 2 CP-SQO |

### Directional Performance Benchmarks

| Stage & Metric | Underperforming (Fix Now) | Healthy Target Range | Top-Quartile Benchmark |
| :--- | :---: | :---: | :---: |
| **Stage 1: Event Registration LP Conversion Rate** | `< 14%` | `22% – 38%` | `40% – 55%` |
| **Stage 1: Cost per Verified ICP Registrant (Blended)** | `> $95` | `$35 – $75` | `$18 – $35` (w/ Partner Co-Promo) |
| **Stage 1: ICP Fit Match Rate of Registrants** | `< 50%` | `65% – 82%` | `85%+` |
| **Live Workshop: Live Attendance Rate (`%` of Registrants)** | `< 28%` | `36% – 48%` | `50% – 62%` |
| **Behavioral Gate: Cohort A (`>= 60%` + Poll/Q&A) Share of Attendees** | `< 25%` | `35% – 55%` | `60%+` |
| **Stage 2: Cohort B & C -> Cohort D Replay Graduation (`>= 50%` Watch)** | `< 8%` | `14% – 24%` | `28%+` |
| **Stage 3: Cohort A & Graduated D -> 1-on-1 Teardown Book Rate** | `< 8%` | `15% – 28%` | `32% – 45%` |
| **Stage 3: 1-on-1 Teardown -> Stage 2 SQO Qualification Rate** | `< 40%` | `55% – 72%` | `75%+` |
| **Full-Funnel: Workshop Sourced + Influenced Pipeline-to-Spend (90d)** | `< 3.5x` | `6.0x – 12.0x` | `15.0x+` |

---

## 7. Kill / Iterate / Scale Decision Rules

| Review Window | Condition / Trigger | Decision | Exact Action |
| :--- | :--- | :--- | :--- |
| **T-7 Days Pre-Event (Promo Pacing)** | Event Reg LP CVR `< 15%` OR Cost per ICP Registrant `> 1.5x` target OR ICP Match `< 50%` | **ITERATE PROMO / LP** | Swap generic title for sharper concrete teardown deliverable; cut underperforming Meta/YouTube broad ad sets; shift budget to Newsletter + Speaker TLA; enforce work-email filter. |
| **T+4 Hours Post-Event (Attendance Audit)** | Live attendance `< 28%` of registrants | **FIX ATTENDANCE ENGINE** | Audit `1-click calendar add` prominence on confirmation screen, shorten promo window from 28d to 14d (reduces forgetfulness), add `T-1h` & `T-10m` direct join-link reminders. |
| **T+7 Days Post-Event (Cohort A/D Conversion)** | Cohort A (`>= 60%` + Poll) books `< 8%` into 1-on-1 Teardowns | **ITERATE OFFER & FOLLOW-UP** | Audit live Poll #2 framing (make the 1-on-1 teardown explicitly visible during the workshop), verify `< 2h` AE/SDR follow-up actually referenced poll/Q&A responses, and audit LP slot clarity. |
| **T+14 Days Post-Event (Cohort B/C Recovery)** | `< 8%` of Cohort B/C graduate into Cohort D (`>= 50%` replay watch) | **ITERATE REPLAY & CLIPS** | Replace raw 45-minute recording link with 3-minute chapterized timestamps; re-cut the 90s highlight clip to start with the sharpest visual UI reveal in the first 3 seconds. |
| **T+45 Days (Scale Gate)** | Workshop generates `>= 6x` Stage 2 Pipeline-to-Spend, `>= 55%` Teardown-to-SQO rate, and `>= 65%` ICP Match | **SCALE CADENCE** | Productize into a **monthly recurring teardown series**, spin the top-performing recording into an evergreen on-demand replay funnel (`Cohort D` engine), and double partner co-promotions. |
| **After 2 Workshops (Hard Kill Gate)** | Blended Pipeline-to-Spend `< 2.5x` across 2 consecutive workshops despite `>= 35%` attendance and clean 4-cohort execution | **KILL TOPIC / PIVOT** | Re-validate whether the topic attracts learners rather than active buyers (e.g., too introductory); shift workshop focus strictly to bottom-of-funnel architecture/migration teardowns or reallocate to `PB-04`/`PB-05`. |

---

## 8. Failure Modes, Anti-Patterns & Remediations

1. **Treating No-Shows (`Cohort C`) Like Hot Hand-Raisers:** Pushing `250` registered no-shows straight into an aggressive SDR cold-call cadence the morning after the event triggers unsubscribe spikes, domain reputation damage, and `< 1%` meeting rates. *Fix:* Strictly **block SDR outbound on Cohort C**; nurture them exclusively with 90-second highlight clip ads and chapterized replay emails, unlocking 1:1 sales outreach *only* after they watch `>= 50%` and graduate into **Cohort D**.
2. **Running a Disguised 45-Minute Sales Pitch Deck:** Opening with 12 slides of company history and generic market trends causes `55%+` of live attendees to drop before minute 15—starving `Cohort A`. *Fix:* Enforce a **Zero-Corporate-Slides Rule** for the first 30 minutes; open directly on a live real-world teardown, anonymized customer benchmark, or real production config.
3. **Slow Post-Event Follow-Up (`48–72+` Hours Late):** Waiting 3 days to export Zoom CSVs manually, clean spreadsheets, and upload to CRM kills buyer momentum—conversion rates drop `60%+` after `24 hours`. *Fix:* Automate Zoom/Goldcast -> Warehouse -> CRM/Ad Platform cohort splitting via webhook/Reverse-ETL with a hard **`<= 2-hour` post-event SLA** and pre-drafted cohort templates ready before the webinar starts.
4. **Missing Replay Watch-Depth Tracking (Losing `Cohort D`):** Hosting the replay on an untracked YouTube Unlisted link where you have zero visibility into *who* watched `>= 50%`. You completely miss the `35%–50%` of buyers who consume the teardown asynchronously. *Fix:* Host every replay on **Wistia, Goldcast, or Vimeo Enterprise** with known-visitor email pass-through (`?wemail=`) wired directly to your Warehouse -> CRM auto-graduation webhook.
5. **Fake Scarcity Countdown Timers on the Stage 3 LP:** Slapping a counterfeit *"Offer expires in 04:59!"* JavaScript timer onto a B2B engineering teardown page destroys credibility with skeptical VP/Architect buyers. *Fix:* Tie the weekly slot counter (`"4 of 12 SE Teardown Slots Open This Week"`) to real Solutions Engineer round-robin calendar availability—genuine capacity constraint converts without eroding trust.
6. **Promoting 4–6 Weeks Too Early:** Driving paid registrations 35 days before the event yields cheap CPLs on paper but craters live attendance below `22%` because executives' calendars shift completely in a month. *Fix:* Concentrate `85%+` of paid acquisition spend inside a tight **`10–14 day` pre-event sprint**, peaking between `T-7` and `T-2` days.

---

## Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nLive session + replay"]
    L2["Level 2: Advanced\n4-cohort follow-up"]
    L3["Level 3: Expert\nSeries with account plans"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Monthly live teardown with replay email to all registrants. | Speaker; webinar tool. | Attendance and replay views measurable. |
| **2. Advanced** | Four-cohort split (high-intent live, passive live, replay, no-show) with distinct follow-up and clips. | Poll and attendance data in CRM. | Cohorts differ in SQO rate. |
| **3. Expert** | Series aligned to PB-23 account stages; Tier 1 attendees routed to PB-16 or PB-24. | Account stages. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

---

## Related Playbooks & Templates

- **Foundations:** [Demand Creation vs. Demand Capture](../01-foundations/01-demand-creation-vs-capture.md) | [Messaging, Positioning & Category Design](../01-foundations/03-messaging-category-design.md)
- **GTM Motions:** [Enterprise ABM & Sales-Led](../02-gtm-motions/01-enterprise-abm-sales-led.md) | [B2B Services & Advisory](../02-gtm-motions/04-b2b-services-and-advisory.md)
- **Core Methodologies:** [Dark Social & Zero-Click Distribution](../03-core-methodologies/01-dark-social-and-zero-click.md) | [Paid Media Architecture](../03-core-methodologies/04-paid-media-architecture.md) | [Full-Stack Agentic Demand Systems](../03-core-methodologies/07-full-stack-agentic-demand-systems.md) | [Multi-Channel Paid Funnels & Orchestration](../03-core-methodologies/08-multi-channel-paid-funnels-and-orchestration.md) | [High-Traffic B2B Acquisition Engines](../03-core-methodologies/09-high-traffic-b2b-acquisition-engines.md) | [Landing Pages, Design/Tone & Tracking](../03-core-methodologies/10-landing-pages-tracking-and-message-match.md)
- **Measurement & SOPs:** [Hybrid Attribution Framework](../04-measurement-and-analytics/01-hybrid-attribution-framework.md) | [Campaign Launch & QA SOP](../05-sops/02-campaign-launch-and-qa-sop.md) | [Lead Routing & Speed-to-Lead SOP](../05-sops/05-lead-routing-and-speed-to-lead-sop.md) | [Full-Funnel Google & Multi-Channel Setup SOP](../05-sops/06-full-funnel-google-multichannel-setup-sop.md)
- **Templates:** [UTM & Campaign Taxonomy](../06-templates/05-utm-and-campaign-taxonomy.md) | [Marketing-Sales SLA Agreement](../06-templates/06-marketing-sales-sla-agreement.md) | [Full-Stack Multi-Channel Funnel & LP Blueprint](../06-templates/08-multichannel-funnel-and-lp-blueprint.md)
- **Companion Agent Playbooks:** [PB-04: LinkedIn Thought Leader Waterfall & ABX Harvest](./04-linkedin-thought-leader-to-search-and-abx-harvest.md) | [PB-05: Google Search Intent Ladder & RLSA Loop](./05-google-search-intent-ladder-and-rlsa-loop.md)
