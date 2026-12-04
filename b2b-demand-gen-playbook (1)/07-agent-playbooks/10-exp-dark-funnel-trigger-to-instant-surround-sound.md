# `[EXPERIMENTAL]` PB-10: Real-Time Buying-Signal Spike -> 72-Hour Multi-Channel Surround-Sound Blitz

> **Status:** `[EXPERIMENTAL]` — Frontier Agentic Playbook (Real-Time Signal-to-Surround-Sound ABX) | **Applies to:** Mid-Market & Enterprise Sales-Led / Hybrid ABX (`$30K–$300K+ ACV`, Tier 1 & Tier 2 Named Account Lists) | **Primary Owner:** ABX / RevOps Lead + Paid Media Lead + SDR Manager | **Autonomy Tier:** `L3 Automated Signal-to-Air-Cover + HITL Day-3 Outreach` | **Review Cadence:** Weekly (Trigger Hygiene, Delivery Latency & SDR SLA Compliance) / Monthly (Holdout Meeting-Velocity & SQO Lift) | **Category:** Signal-Based Outbound | **Entry Level:** Expert

---

## 1. Strategic Premise & Core Hypothesis

### Why Cold Single-Signal SDR Outreach Fails
When a single anonymous intent signal fires (e.g., one website visit or a generic 3rd-party topic surge), most B2B teams immediately trigger an automated SDR email sequence to a cold prospect who has never heard of the vendor—producing sub-1% reply rates, spam complaints, and burned Tier 1 accounts. Worse, when an account *does* enter an active 2-week buying window, disconnected teams take 10–14 days to notice, build ads, brief sales, and coordinate outreach—missing the shortlist window entirely.

### Core Hypothesis
> **Hypothesis (`PB-10`):** When a Tier 1 or Tier 2 target account fires a **multi-category composite buying-signal stack (`Score >= 80`)** — such as a new VP hire + G2 category comparison + 2 pricing-page visits within 7 days — launching an automated **72-hour synchronized surround-sound blitz** (LinkedIn Matched Audience surge + YouTube/Programmatic air cover + token-safe personalized micro-LP + Day-3 value-first SDR/executive outreach) compresses **time-to-meeting by 50%+** and lifts account-to-meeting conversion **2x–3x** vs. SDR outreach without surround-sound air cover.

---

## 2. Real-Time Signal-to-Surround-Sound Architecture

```mermaid
flowchart LR
    subgraph S1["Stage 1: Real-Time Signal Stack (Warehouse)"]
        SIG1["1st-Party Web & Product\n(2+ Pricing/Compare Visits,\nInteractive Tour, Docs Depth)"]
        SIG2["2nd/3rd-Party Intent\n(G2 Comparison, Past Champion\nJob Change, New VP Hire)"]
        SCORE["Composite Scoring Engine\n(Score >= 80 AND >= 2 Distinct\nSignal Categories + Decay)"]
    end

    subgraph S2["Stage 2: Suppression & Capacity Gate"]
        SUP{"Mandatory Suppression Gate\n(Not Customer | No Open Opp\nNot Blitzed <60d | SDR Cap OK)"}
        DROP["Suppress & Log\n(No Blitz Triggered)"]
    end

    subgraph S3["Stage 3: Hour 0-4 Automated Injection"]
        HOLD["25% Control Holdout\n(SDR Only, No Paid Blitz)"]
        AUD["Reverse-ETL Audience Push\n(LinkedIn Rolling Shell +\nYouTube/Programmatic + Meta)"]
        MLP["Token-Safe Micro-LP\n(/for/vertical-stack-token\nZero Creepy Surveillance Copy)"]
    end

    subgraph S4["Stage 4: Hours 4-72 Surround-Sound Air Cover"]
        AIR["Buying Committee Priming\n(Economic Buyer, Champion,\nTechnical Evaluator: Proof & TLA)"]
    end

    subgraph S5["Stage 5: Day-3 Multi-Channel Strike"]
        SDR["Value-First SDR & Exec Strike\n(Grounded Signal Brief + Role\nMessages Linking to Micro-LP)"]
    end

    subgraph S6["Stage 6: Deterministic Exit Router"]
        EXIT{"State Transition Router\n(Continuous CRM Webhook)"}
        DEAL["Meeting Booked ->\nINSTANT Stop Blitz Ads &\nShift to Deal Acceleration"]
        AUTO["Day 14 No Response ->\nAuto-Exit Surge Pools +\n60d Cooldown + Evergreen"]
    end

    SIG1 --> SCORE
    SIG2 --> SCORE
    SCORE --> SUP
    SUP -- "Blocked" --> DROP
    SUP -- "Eligible" --> HOLD
    HOLD -- "75% Treatment" --> AUD
    HOLD -- "75% Treatment" --> MLP
    HOLD -- "25% Control" --> SDR
    AUD --> AIR
    MLP --> AIR
    AIR -- "Hour 72 Timer" --> SDR
    SDR --> EXIT
    EXIT -- "Meeting Booked" --> DEAL
    EXIT -- "Day 14 Timeout" --> AUTO
    DEAL -. "Time-to-Meeting &\nSQO Lift Feedback" .-> SCORE
    AUTO -. "Signal Weight\nCalibration" .-> SCORE
```

---

## 3. Executable Multi-Stage Playbook

### Stage 1: Warehouse Real-Time Composite Signal Stack (`Score >= 80`)
Single signals produce high false-positive rates (bots, curious analysts, accidental clicks). `PB-10` requires **both** a composite decayed score `>= 80` **AND** signals from **at least 2 distinct signal categories** within the rolling window:

| Signal Category | Specific Verified Event | Points | Decay Half-Life | Anti-Noise Rule |
| :--- | :--- | :---: | :---: | :--- |
| **A. 1st-Party High-Intent Web** | `>= 2` sessions on `/pricing`, `/compare/*`, or `/security` within 7 days (de-anonymized via firmographic match or known cookie) | `+35` | `7 days` | Exclude datacenter/VPN/bot ASNs; require `dwell >= 30s` |
| **A. 1st-Party Product/Asset** | Interactive product tour completion (`>= 4` steps) OR ROI calculator completion | `+30` | `10 days` | Work email or verified Tier 1/2 company IP required |
| **B. 2nd-Party Review Intent** | G2 / TrustRadius category comparison OR competitor profile + your brand profile viewed | `+25` | `10 days` | Minimum `>= 2` active buyer signals in 14d |
| **C. Champion & Org Trigger** | Past Closed-Won Champion / Power User joins target account in Director+ role | `+40` | `30 days` | Verified via enrichment waterfall |
| **C. Executive Hiring Trigger** | New VP / C-Level Economic Buyer hired in `< 90` days OR `>= 2` open job requisitions mentioning competitor/category pain | `+25` | `21 days` | Must match target buying-committee department |
| **D. Technographic Shift** | Newly detected complementary stack adoption OR incumbent competitor renewal window (`90–120d` prior) | `+20` | `30 days` | Verified via technographic feed / CRM history |

*Example Trigger:* Target Tier 1 FinTech account shows **New VP Security hired (`+25`, Cat C)** + **G2 Competitor Comparison (`+25`, Cat B)** + **2 `/pricing` visits in 5 days (`+35`, Cat A)** -> **Composite Score = `85` across 3 categories -> Blitz Triggered.**

### Stage 2: Mandatory Suppression, Compliance & Bandwidth Gate
Before a single dollar or API call executes, the orchestrator runs a deterministic SQL gate (SLA `< 5 minutes`):
1. **Account Tier Gate:** Account must be verified **Tier 1 or Tier 2 ICP** (`Anti-ICP` and `Tier 3` hard-blocked).
2. **Commercial Exclusion Gate:** Exclude any account with `account_status == "Customer"`, `open_opportunity_count > 0`, `closed_lost_reason == "No Fit"` in last 180 days, or active legal/DNC opt-out.
3. **Cooldown Lock:** Exclude any account that completed a `PB-10` blitz within the last **60 days** (prevents annoying high-traffic target accounts with perpetual surge ads).
4. **Buying-Committee Readiness:** Require `>= 4` verified buying-committee contacts enriched via waterfall (Economic Buyer + Champion + Technical Evaluator) so multi-channel air cover and Day-3 outreach actually land.
5. **SDR Bandwidth Throttle:** Cap new blitz enrollments at **`<= 5` new accounts per SDR per week** so Sales executes every Day-3 strike at 100% quality instead of ignoring automated alerts.

### Stage 3: Hour 0–4 Automated Audience Injection & Token-Safe Micro-LP
- **Solving the LinkedIn Match-Latency Constraint (Rolling Shell Architecture):**
  - Spinning up a brand-new LinkedIn campaign for a single account fails because LinkedIn requires 24–48h ad review and `>= 300` matched members to serve.
  - **Architectural Fix:** Maintain an **always-on pre-approved "Rolling Blitz Shell" campaign** across LinkedIn (`Blitz_Active_Surge_Pool`), YouTube/Google Customer Match, and Programmatic/Display (e.g., Demandbase/6sense/Metadata/RollWorks) holding a rolling active cohort of 25–50 currently-blitzed Tier 1/2 accounts (`>= 400` active contacts at all times).
  - Within **Hour 0–4**, Reverse-ETL injects the triggered account's domain + 5–12 enriched buying-committee contacts into the active shell pools (Programmatic & YouTube begin serving within **2–6 hours**; LinkedIn Rolling Shell begins serving within **12–24 hours**).
- **Token-Safe Dynamic Micro-LP Provisioning (`/for/[opaque-token]`):**
  - Provisions a clean, non-indexed micro-LP customized to the account's **sub-vertical, complementary tech stack, and relevant peer case studies** (e.g., *"How Scaling FinTech Security Teams Automate AWS SOC 2 Compliance in 14 Days"*).
  - **Strict Anti-Creepiness & Privacy Rule:** Never put the buyer's personal name in the URL, never print *"We noticed your team visited pricing twice"*, and never reveal proprietary intent-vendor data. Use opaque tokens (`?ref=t8k92`) and value-first industry/stack relevance only.

### Stage 4: Hours 4–72 Synchronized Surround-Sound Air Cover
For 72 hours **prior** to SDR outreach, the account's buying committee experiences coordinated, high-trust brand presence across 3 surfaces:
- **LinkedIn Rolling Shell (Cap `5–6 imp/person/wk`):** Thought Leader Ads from your exec/SME + 1 peer customer ROI card matched to the account's vertical.
- **YouTube / Programmatic Display (Cap `6–8 imp/person/wk`):** 45-second product workflow teardown showing real UI + interactive tour offer.
- **Role Alignment:** Economic Buyers (CFO/VP) see TCO/payback proof; Technical Evaluators see architecture/integration proof.

### Stage 5: Day-3 Value-First SDR & Executive Multi-Channel Strike
At **Hour 72** (after the buying committee has absorbed 3–6 visual proof touches), the orchestrator fires a structured **Slack + CRM Action Card** to the assigned SDR and AE containing:
- **Grounded Account Signal Summary** (internal eyes only: exact composite score breakdown, which pages/G2 categories sparked, new exec hire details).
- **Pre-Drafted Value-First Messages (HITL Review & Send within 4 Business Hours):**
  - **Touch 1 (Day 3 — Champion Email + LinkedIn):** Anchored strictly to a *publicly observable business trigger* (new VP hire, open hiring req, industry benchmark) + link to the ungated interactive sandbox / token-safe vertical micro-LP. Zero mention of web tracking or G2 clicks.
  - **Touch 2 (Day 5 — Technical Evaluator):** Shares architecture spec / native stack integration walkthrough.
  - **Touch 3 (Day 7 — Tier 1 Exec-to-Exec Note, `$100K+` ACV only):** Concise 4-sentence peer note from your VP/Founder to their newly hired VP offering a peer benchmark session, zero hard pitch.
  - **Touch 4 (Day 10 — Multi-Channel Follow-Up):** Short voicemail + 60-second custom Loom walking through a peer vertical workflow.

### Stage 6: Deterministic Exit Router (Two Hard Exits — Zero Zombie Spend)
- **Exit A — Instant Transition on Meeting Booked (`SLA < 1 Hour`):** The moment a CRM webhook records `Meeting_Booked == True` or `Stage_1_Opp_Created == True`, the orchestrator **immediately evicts** the account from `Blitz_Active_Surge_Pool` (stopping acquisition surge spend) and enrolls the buying committee into `Deal_Acceleration_Proof` (security, procurement, implementation roadmap, peer CFO validation).
- **Exit B — Hard Auto-Exit at Day 14:** If no meeting is booked and no active two-way email/LinkedIn thread exists by **Day 14**, the orchestrator automatically evicts the account from all surge paid audiences, expires the blitz micro-LP token (graceful fallback to standard vertical LP), writes a **60-day cooldown lock** in the warehouse, and returns the account to low-cost evergreen Demand Creation.

---

## 4. Machine-Readable YAML Agent Specification

```yaml
agent_playbook_spec:
  playbook_id: "PB-10"
  name: "Real-Time Buying-Signal Spike -> 72-Hour Multi-Channel Surround-Sound Blitz"
  status: "experimental"
  version: "0.9.0"
  autonomy_level: "L3_automated_aircover_hitl_day3_outreach"
  owner_roles:
    primary: "ABX & RevOps Lead"
    paid_media: "Paid Media Lead"
    sales_execution: "SDR Manager & Enterprise AE Lead"

  triggers:
    - type: "streaming_warehouse_score"
      table: "warehouse.account_realtime_signal_scores"
      condition: "icp_tier IN ('Tier_1', 'Tier_2') AND composite_score >= 80 AND distinct_signal_categories >= 2"

  signal_stack_weights:
    pricing_or_compare_repeat_visit_7d: { category: "web_1p", points: 35, half_life_days: 7 }
    interactive_tour_or_calc_complete: { category: "product_1p", points: 30, half_life_days: 10 }
    g2_category_or_competitor_intent: { category: "review_2p", points: 25, half_life_days: 10 }
    past_champion_job_change: { category: "org_trigger", points: 40, half_life_days: 30 }
    new_vp_hire_or_pain_job_reqs: { category: "org_trigger", points: 25, half_life_days: 21 }
    technographic_or_renewal_window: { category: "tech_3p", points: 20, half_life_days: 30 }

  suppression_gates:
    exclude_existing_customers: true
    exclude_open_opportunities: true
    exclude_closed_lost_no_fit_days: 180
    exclude_dnc_and_legal_opt_out: true
    blitz_cooldown_lock_days: 60
    min_enriched_buying_committee_contacts: 4
    max_new_blitz_accounts_per_sdr_per_week: 5

  experiment_holdout:
    enabled: true
    control_holdout_pct: 0.25 # Control gets Day-3 SDR strike ONLY without 72h paid/LP blitz
    treatment_pct: 0.75

  blitz_execution:
    injection_sla_hours: 4
    paid_channels:
      linkedin_rolling_shell:
        audience_name: "Blitz_Active_Surge_Pool"
        min_shell_active_members: 300
        weekly_freq_cap: 6
      youtube_and_programmatic:
        audience_name: "Blitz_Active_AirCover_72h"
        weekly_freq_cap: 8
    micro_lp:
      url_pattern: "/for/{opaque_account_token}"
      robots_meta: "noindex, nofollow"
      personalization_scope: ["vertical_terminology", "stack_integrations", "peer_case_studies"]
      anti_creepiness_banned_patterns:
        - "saw you visited"
        - "noticed you were on our pricing"
        - "saw you researching on G2"
        - "tracked your team"
    day3_outreach_trigger:
      delay_hours: 72
      hitl_review_required: true
      sdr_action_sla_business_hours: 4
      exec_note_enabled_min_acv_usd: 100000

  exit_router:
    on_meeting_booked:
      eviction_sla_minutes: 60
      remove_from: ["Blitz_Active_Surge_Pool", "Blitz_Active_AirCover_72h"]
      enroll_into: "Deal_Acceleration_Proof_Pool"
    on_day14_no_response:
      auto_evict_day: 14
      remove_from: ["Blitz_Active_Surge_Pool", "Blitz_Active_AirCover_72h"]
      apply_cooldown_days: 60
      fallback_micro_lp_to: "standard_vertical_hub"

  budget_and_circuit_breakers:
    max_media_spend_per_account_usd:
      tier_1: 900
      tier_2: 350
    circuit_breakers:
      - id: "CB-01-CREEPY-REPLY-SPIKE"
        trigger: "negative_privacy_or_spam_reply_rate_14d > 0.015"
        action: "pause_all_outreach_templates_immediately AND escalate_to_abx_lead"
      - id: "CB-02-BOT-SIGNAL-FLOOD"
        trigger: "daily_triggered_accounts > rolling_30d_daily_avg * 3.0"
        action: "hold_new_injections_in_quarantine AND alert_revops_for_bot_audit"
      - id: "CB-03-SDR-SLA-BREACH"
        trigger: "sdr_day3_execution_rate_7d < 0.80"
        action: "throttle_paid_blitz_intake_to_match_sdr_capacity AND notify_sdr_manager"
      - id: "CB-04-ZOMBIE-BLITZ-LEAK"
        trigger: "any_account_in_surge_pool_days > 14 OR open_opp_in_surge_pool == true"
        action: "force_evict_immediately AND page_revops_p2"
```

---

## 5. Graduation Criteria (`[EXPERIMENTAL]` -> `[PROVEN]`)

`PB-10` graduates from `[EXPERIMENTAL]` to `[PROVEN]` ABX standard operating procedure when **all five criteria** are satisfied over a 60–90 day randomized holdout test (`>= 40` triggered Tier 1/2 accounts):

| Dimension | Graduation Threshold | Verification Method |
| :--- | :--- | :--- |
| **Time-to-Meeting Compression** | Median days from Signal Trigger -> Booked Meeting compressed by `>= 50%` vs. 25% SDR-Only Control Holdout | CRM timestamp diff (`signal_trigger_at` -> `meeting_booked_at`) |
| **Account-to-SQO Conversion Lift** | Treatment accounts achieve `>= +40%` higher conversion to Stage-2 SQO within 45 days than Control Holdout | Randomized 75/25 account holdout readout |
| **Incremental Pipeline ROI** | Incremental Stage-2 Pipeline generated `>= 8x` total Blitz Media + Enrichment/Ops Cost | Warehouse incremental pipeline accounting |
| **Brand & Privacy Safety** | `< 1.5%` negative/spam/privacy-complaint reply rate; **zero** confirmed "creepy surveillance" escalations | Outreach sentiment classifier + SDR log audit |
| **Execution & Exit Discipline** | `>= 90%` SDR Day-3 strike SLA adherence; `100%` Day-14 auto-exit and `< 1 hour` Meeting-Booked eviction compliance | RevOps webhook & audience sync audit |

---

## 6. Guardrails & Hard Circuit Breakers

1. **Multi-Category Signal Quorum:** No single signal—no matter how high its weight—can trigger a paid blitz on its own. Requiring `>= 2` distinct signal categories eliminates 90%+ of bot-crawl and proxy-IP false positives.
2. **Strict Anti-Creepiness Policy (`CB-01`):** Hard-coded linter blocks any outbound copy or micro-LP headline containing surveillance giveaways (*"saw you visited"*, *"noticed you on G2"*, *"tracked your clicks"*). Relevance must feel *timely and insightful*, never *invasive*.
3. **Hard Per-Account Spend Caps & Day-14 Auto-Exit (`CB-04`):** Tier 1 accounts cap at `$900` and Tier 2 at `$350` over the 14-day maximum window, with automated webhook eviction preventing zombie spend.
4. **SDR Capacity Synchronization (`CB-03`):** Paid air cover without timely Day-3 Sales follow-up evaporates within 7 days. If SDR Day-3 execution dips below `80%`, the orchestrator automatically throttles paid blitz intake until bandwidth recovers.
5. **Anomaly Quarantine (`CB-02`):** If a G2 data sync glitch or scraper surge triggers `3x` the normal daily volume of `Score >= 80` accounts, the system quarantines new enrollments automatically rather than draining monthly paid media budget in 6 hours.

---

## 7. Failure Modes & Mitigations

| Failure Mode | Symptom | Root Cause | Concrete Mitigation |
| :--- | :--- | :--- | :--- |
| **1. LinkedIn 24–48h Match Latency Breaking the 72h Window** | Account triggers Monday morning, SDR emails Thursday morning, and LinkedIn has served zero impressions to that account. | Creating net-new per-account LinkedIn campaigns or letting the active blitz audience fall below 300 matched members. | Use an **always-on pre-approved Rolling Blitz Shell** (`>= 300` active contacts) paired with faster-serving YouTube/Programmatic air cover (2–6h delivery) and pre-seeded Tier 1/2 base lists. |
| **2. "Creepy Surveillance" Executive Backlash** | Target VP replies *"Stop stalking our website traffic"* and blocks your domain. | SDR copy explicitly referenced anonymous pricing visits or G2 intent alerts. | Separate **Internal Signal Context** from **External Public-Trigger Copy**; enforce automated anti-creepiness regex linter (`CB-01`) before any email sends. |
| **3. Bot/VPN/Proxy Traffic Triggering Fake Spikes** | Account scores 85 in 4 minutes from a corporate VPN exit node or security crawler, wasting `$500` in surge spend. | Scoring model lacked bot ASN filtering and allowed a single category to cross 80 points. | Exclude cloud/VPN/crawler ASNs in Stage 1, require `>= 30s` dwell, and mandate `>= 2` distinct signal categories + `CB-02` volume spike quarantine. |
| **4. Unharvested Air Cover (SDR Drop-Off)** | Paid channels deliver 85% buying-committee reach by Hour 72, but SDRs take 6 days to follow up—missing the attention window. | SDRs overwhelmed by competing static cold-call lists. | Enforce `<= 5` blitz accounts/SDR/week cap, push instant 1-click Slack/CRM Action Cards with pre-drafted copy, and run `CB-03` intake throttling. |
| **5. Zombie Blitzes & Open-Opp Collision** | Account books a demo on Day 4 or hits Stage 3 procurement, yet keeps seeing top-of-funnel `"Explore Our Platform"` blitz ads for 3 weeks. | Batch weekly CSV audience uploads instead of real-time webhook eviction. | Wire event-driven CRM webhooks for `< 1 hour` eviction on `Meeting_Booked` -> `Deal_Acceleration_Proof` plus a nightly `CB-04` Day-14 sweep. |
| **6. No Control Holdout (Illusion of Causality)** | Team celebrates 28% meeting rate on `Score >= 80` accounts without realizing high-intent accounts already book at 22% with SDR outreach alone. | Measuring raw conversion rate without an un-blitzed control slice. | Maintain a mandatory **25% randomized control holdout** (receiving identical Day-3 SDR outreach without 72h paid/LP blitz) until graduation proves true incremental speed and SQO lift. |

---

## Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nNot applicable"]
    L2["Level 2: Advanced\nManual 72h blitz on spikes"]
    L3["Level 3: Expert\nAutomated blitz with holdout"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Not applicable at Basic; use single signals (PB-63 to PB-66). | n/a | Composite signal score exists. |
| **2. Advanced** | Human-triggered 72-hour multichannel blitz on validated spikes; Day-3 outreach. | Signal stack; channel coordination. | Spiking accounts show lift vs holdout. |
| **3. Expert** | Automated blitz launch within caps; holdout maintained; signal weights from PB-67 lift results. | Rules engine; holdout. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

---

## 8. Related Playbooks & Templates

- [Signal-Based GTM, Intent Orchestration & Modern ABX](../03-core-methodologies/02-signal-based-gtm-and-abx.md) — First/second/third-party signal taxonomy, stacking, decay models, and buying-group orchestration.
- [AI-Native Outbound, Enrichment & RevOps Automation](../03-core-methodologies/05-ai-native-outbound-and-revops.md) — Waterfall enrichment, LLM signal synthesis, and deliverability guardrails.
- [Multi-Channel Paid Funnels & Orchestration](../03-core-methodologies/08-multi-channel-paid-funnels-and-orchestration.md) — Cross-channel audience sync, SDR paid primers, and Deal Acceleration transitions.
- [Signal-to-Outbound Workflow SOP](../05-sops/03-signal-to-outbound-workflow-sop.md) — Step-by-step operational handoff from signal triggers to QA'd multi-channel SDR plays.
- [Lead Routing & Speed-to-Lead SOP](../05-sops/05-lead-routing-and-speed-to-lead-sop.md) — Account matching, routing waterfalls, and SLA enforcement.
- [Marketing-Sales SLA Agreement](../06-templates/06-marketing-sales-sla-agreement.md) — Formalizing Day-3 SDR strike SLAs and disqualification feedback loops.
- [ABX Account Research & Play Brief Template](../06-templates/03-abx-account-play-brief.md) — Blueprint for the automated Account Signal Brief delivered to Sales at Hour 72.
- [PB-09: AI-Generated Micro-Vertical Programmatic Funnels](./09-exp-micro-vertical-programmatic-abx-pods.md) — Feeds engaged micro-vertical accounts directly into `PB-10` when composite buying signals spike.
