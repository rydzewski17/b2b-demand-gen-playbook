# Agent Playbook Schema, Autonomy Contracts & Proven vs. Experimental Lifecycle

> **Document ID:** `PB-00` | **Role:** Canonical Execution Specification & Governance Contract for `07-agent-playbooks/` | **Applies to:** All AI Demand Generation Agents, GTM Engineers, Paid Media Leads & RevOps | **Review Cadence:** Monthly (Graduation Gate Reviews & Kill/Scale Audits) / Quarterly (Schema & Token Contract Evolution)

---

## 1. Purpose: Turning Demand Gen Strategy Into Machine-Executable Multi-Stage Playbooks

Traditional marketing playbooks are static prose documents written for humans to skim once a quarter. **AI demand generation agents cannot safely execute prose.** When handed an ambiguous strategy doc and API keys to Google Ads, LinkedIn, Meta, HubSpot/Marketo, and a CMS, autonomous agents hallucinate targeting, skip customer exclusions, break landing page scent, and optimize toward cheap unqualified clicks.

The `07-agent-playbooks/` library solves this by encoding every multi-stage B2B demand funnel as a **dual-format executable artifact**:
1. **Human-Auditable Architecture & Strategic Rationale:** Visual Mermaid state diagrams, stage-by-stage buyer psychology, creative/LP contracts, benchmarks, and failure-mode guardrails.
2. **Machine-Ingestible YAML Execution Spec:** Strict structured contracts defining **Triggers → Behavioral Gates → Multi-Stage Assets → Full-Stack LP/Design/Tone/Tracking Contracts → Global Exclusions → Kill/Iterate/Scale Decision Engines**.

### How an AI Demand Gen Agent Operates on This Directory

```mermaid
flowchart LR
    INGEST["1. Ingest YAML Spec\n& Brand Token Contract\n(PB-01 to PB-10)"]
    PREFLIGHT["2. Pre-Flight CI Gate\n(Verify sGTM/OCT, LP Scent,\nContrast, Exclusions, Budget Cap)"]
    EXEC["3. Multi-Stage Execution\n(Provision Audiences, Gates,\nCross-Channel & Email Sync)"]
    MEASURE["4. Revenue Telemetry Loop\n(Fast Loop: ICP Demo/PQL;\nTruth Loop: Stage 2 SQO & ARR)"]
    DIAG["5. Root-Cause Diagnosis\n(Map Metric Deficit to\nExact Stack Layer 1-8)"]
    MUTATE["6. Bounded Mutation\n(Auto-Execute L3 Safe Rules;\nRoute L4/Strategic to HITL)"]

    INGEST --> PREFLIGHT
    PREFLIGHT -- "Fail Any Invariant" --> BLOCK["HALT LAUNCH\nAlert Human Owner"]
    PREFLIGHT -- "All Checks Pass" --> EXEC
    EXEC --> MEASURE
    MEASURE --> DIAG
    DIAG --> MUTATE
    MUTATE -. "Versioned Experiment Log\n& Playbook Evolution" .-> INGEST
```

**Core Agent Operating Rule:** An agent MAY NOT launch or scale any playbook unless **(a)** every required schema block validates cleanly, **(b)** synthetic sGTM/CAPI/OCT click-ID persistence passes end-to-end, and **(c)** the playbook's lifecycle badge (`PROVEN` vs. `EXPERIMENTAL`) matches the budget pool it is drawing from.

---

## 2. Proven vs. Experimental Playbook Lifecycle (80/20 Portfolio Discipline)

B2B demand generation requires simultaneously **compounding reliable pipeline** and **exploring emerging channels and agentic architectures** (such as AI Search/GEO capture or autonomous ad+LP co-evolution). Mixing unproven hypotheses into your core pipeline budget destroys quarterly predictability; refusing to test experimental plays guarantees long-term CAC decay as incumbent channels saturate.

Every playbook in `07-agent-playbooks/` carries an explicit lifecycle state governed by a strict **80/20 Capital Allocation Firewall**:

```mermaid
flowchart LR
    HYP["[HYPOTHESIS]\nProblem + Mechanism +\nUnit-Econ Model +\nPre-Registered MDE"]
    EXP["[EXPERIMENTAL\n(20% Sandbox Budget)]\nBounded Spend Cap +\nStrict Circuit Breakers +\nHITL Oversight"]
    GATE{"[VALIDATION GATE]\nStatistical or Directional\nSQO & Payback Proof?\n(60-90d Cohort Window)"}
    PROVEN["[PROVEN\n(Core 80% Budget)]\nL3 Autonomous Pacing +\nScalable Pipeline Engine +\nQuarterly Saturation Audit"]
    DEP["[DEPRECATED / ARCHIVED]\nKill Criteria Breached or\nChannel Saturated ->\nPost-Mortem Logged"]

    HYP -- "Schema Validated &\nTracking QA Passed" --> EXP
    EXP --> GATE
    GATE -- "PASS: Meets CP-SQO,\nPayback & Incrementality" --> PROVEN
    GATE -- "ITERATE: Fix Single\nDiagnosed Layer (Max 2 Cycles)" --> EXP
    GATE -- "FAIL: Breaches Kill Floor\nAfter 2 Iteration Cycles" --> DEP
    PROVEN -- "Marginal CP-SQO > 1.4x Target\nfor 2 Consecutive Quarters" --> DEP
    PROVEN -. "Quarterly New Variant\nForked to Sandbox" .-> HYP
```

### Mandatory Graduation & Demotion Criteria

| Transition Gate | Minimum Evidence & Quantitative Thresholds | Required Sign-Off |
| :--- | :--- | :--- |
| **`HYPOTHESIS` → `EXPERIMENTAL`** | Complete YAML schema passes CI validator; Brand/Design Token Contract attached; synthetic sGTM + CRM OCT test passes 100%; bounded sandbox budget (`<= 5%–10%` of monthly media per experiment, total experimental pool `<= 20%`). | Demand Gen Lead + RevOps |
| **`EXPERIMENTAL` → `PROVEN`** | Minimum **60–90 days live**; `>= $15K–$30K` media spend (or `>= 25` ICP Hand-Raisers / `>= 12` Stage-2 SQOs); verified **CP-SQO `<= 1.0x` target**; projected **CAC Payback `<= 12–18 months`** (motion-adjusted); **ICP Match Rate `>= 60%`**; directional or statistical incrementality proof (SRA + holdout/lift); **zero** brand, privacy, or tracking compliance breaches. | VP Demand Gen + Finance / RevOps |
| **`PROVEN` → `DEPRECATED`** | Marginal CP-SQO exceeds **`1.4x` target** across 2 consecutive quarters despite documented creative/LP/offer refreshes, OR channel/platform policy change structurally breaks behavioral gating, OR competitive win rate collapses below `< 12%`. Full post-mortem archived in `06-templates/04-experiment-brief-and-log.md`. | VP Demand Gen |

---

## 3. Canonical YAML Playbook Schema Specification

Every executable playbook (`PB-01` through `PB-10`) conforms to the canonical 7-block schema below. Agents parse this YAML deterministically to construct audiences, enforce exclusions, validate landing page contracts, and run closed-loop Kill/Iterate/Scale logic.

```yaml
# ==============================================================================
# CANONICAL B2B AGENT PLAYBOOK SCHEMA (v2.0)
# ==============================================================================
schema_version: "2.0"

# 1. METADATA & AUTONOMY CONTRACT
playbook_id: "PB-XX"                          # Unique identifier (PB-01 .. PB-10)
name: "<Human-Readable Multi-Stage Funnel Name>"
status: "HYPOTHESIS | EXPERIMENTAL | PROVEN | DEPRECATED"
version: "1.0.0"
owner_role: "<DRI Role>"
autonomy_tier: "L2_DRAFT_ONLY | L3_SUPERVISED_CLOSED_LOOP | L4_BOUNDED_AUTONOMOUS"
budget_pool: "CORE_80_PCT | SANDBOX_20_PCT"

budget_allocation:
  min_monthly_usd: 10000
  max_sandbox_cap_usd: null                   # Required non-null if status == EXPERIMENTAL
  stage_split_pct:                            # Must sum strictly to 100
    stage_1: 50
    stage_2: 20
    stage_3: 30
  daily_pacing_tolerance_pct: 15              # Hard circuit breaker (+/- %)
  hard_monthly_cap_enforced: true

# 2. TRIGGERS & ICP QUALIFICATION
icp_and_triggers:
  target_motions: ["Mid-Market Sales-Led", "High-Velocity SMB", "PLG/PLS", "Enterprise ABM"]
  icp_tiers_allowed: ["Tier_1", "Tier_2"]
  geos: ["US", "CA", "UK", "AU", "DACH"]
  ingress_signals:                            # Search queries, YouTube intent, G2, LLM referral, etc.
    - signal_type: "<custom_intent | exact_search | technographic | tool_start | g2_surge>"
      source: "<platform_or_vendor>"
      minimum_threshold: "<quantitative_rule>"

# 3. BEHAVIORAL GATES & PROGRESSIVE SEGMENTATION
behavioral_gates:
  - gate_id: "GATE_1"
    from_stage: "S1"
    to_stage: "S2"
    condition: "<e.g., video_view_pct >= 50 OR diagnostic_score < 50 AND icp_tier IN ['Tier_1','Tier_2']>"
    output_audience: "<canonical_audience_slug>"
    immediate_suppression_targets: ["S1"]     # Always suppress prior stages on promotion!
    ttl_days: 30

# 4. MULTI-STAGE ASSETS & ORCHESTRATION
stages:
  - stage_id: "S1"
    objective: "<Attraction | Mechanism | Mid-Step | Hand-Raiser>"
    channels: ["youtube", "linkedin", "google_search", "meta", "email", "sdr_slack"]
    asset_spec:
      format: "<video_60_120s | interactive_tool | tla_post | comparison_lp>"
      required_claim_ids: ["CLM-001"]         # Must resolve in Brand Claim-Evidence Library
      frequency_cap: "<N>_impressions_per_7d"
    destination_offer: "<exact_offer_type_and_form_friction>"

# 5. FULL-STACK LP, DESIGN, TONE & TRACKING CONTRACT (NON-NEGOTIABLE)
full_stack_contract:
  message_match_rules:
    - "<Verbatim lexical & visual cue continuity requirement across ad -> LP -> email>"
  design_and_tone_tokens:
    palette_contract_ref: "Methodology_10_Color_Token_Contract"
    primary_cta_isolation: true               # 1%-3% screen share reserved exclusively for Primary CTA
    wcag_min_contrast: 4.5
    cta_label_min_contrast: 7.0
    voice_profile: "<Persona-calibrated pragmatic voice; zero banned AI-slop>"
    banned_stock_imagery: true
  tracking_contract:
    architecture: "sGTM_First_Party_Subdomain"
    required_click_ids: ["gclid", "gbraid", "wbraid", "li_fat_id", "fbclid"]
    pii_url_prohibition: true                 # Never pass plaintext PII in query strings
    micro_events: ["<stage_specific_engagement_events>"]
    offline_conversion_loop:
      fast_loop: "<ICP_Qualified_Demo_or_PQL within 2 hrs>"
      revenue_loop: "<Stage_2_SQO_Value_Weighted & Closed_Won_ARR daily>"
    synthetic_qa_check_interval_hours: 6

# 6. GLOBAL EXCLUSION & SUPPRESSION RULES
global_exclusions:
  always_exclude_every_stage:
    - "CRM_Active_Customers"
    - "CRM_Open_Opportunities_Stage_1_Plus"
    - "CRM_Demo_Booked_Last_30d"
    - "Disqualified_Anti_ICP_And_Freemail_From_Retargeting"
    - "Employees_Competitors_And_Agency_Domains"
  platform_hygiene_invariants:
    meta_audience_network: false
    linkedin_audience_expansion_abm: false
    youtube_mobile_apps_and_tv_excluded: true

# 7. KILL / ITERATE / SCALE DECISION ENGINE
decision_engine:
  kill_rules:
    - metric: "<leading_or_revenue_metric>"
      condition: "<threshold after minimum sample size>"
      action: "<PAUSE_VARIANT | HALT_STAGE | ESCALATE_TO_HUMAN>"
  iterate_rules:
    - trigger: "<diagnostic_metric_pattern>"
      layer_to_mutate: "<Layer_1_to_8_Exact_Target>"
      do_not_mutate: ["<explicit_forbidden_knee_jerk_levers>"]
  scale_rules:
    - condition: "<verified_cp_sqo AND icp_match_rate AND pool_size_or_incrementality>"
      action: "<bounded_budget_increase_and_proportional_downstream_expansion>"
```

### Autonomy Tiers & Human-in-the-Loop (HITL) Boundaries

| Autonomy Tier | Eligible Playbook Status | Autonomous Write Permissions | Mandatory Human Sign-Off |
| :--- | :---: | :--- | :--- |
| **`L2` Supervised Draft** | `HYPOTHESIS`, early `EXPERIMENTAL` | Read analytics, draft ad/LP variants, generate Search negative lists, run synthetic tracking QA, propose budget shifts. | All live campaign publishes, spend changes, audience edits, and outbound triggers. |
| **`L3` Supervised Closed-Loop** *(Default for Proven)* | Mature `EXPERIMENTAL`, all `PROVEN` | Auto-enforce CRM/customer suppressions, purge obvious Search/YouTube placement junk, pace daily budgets within `+/-15%`, rotate pre-approved creative/LP slot variants, fire automated Slack alerts & CAPI/OCT syncs, auto-pause broken tracking. | Net-new commercial offers, brand/color token changes, competitive legal claims, total monthly budget increases `> 15%`, and lifecycle promotions (`EXPERIMENTAL` → `PROVEN`). |
| **`L4` Bounded Autonomous** | High-volume `PROVEN` (`>= 100` SQOs/mo) or `PB-07` Sandbox | Multi-armed bandit allocation across pre-linted Demand Bundles (ad + modular LP slot + email match) bound strictly by Token Contracts and hard spend/DQ circuit breakers. | Core positioning, pricing tiers, offer architecture, and quarterly incrementality holdouts. |

---

## 4. Diagnostic Root-Cause Matrix (Preventing Blind Bid Tweaking)

The single deadliest mistake an AI demand agent makes is **mutating Layer 8 (Bids & Budgets)** when the true failure sits in **Layers 1–7** (Offer, Tone, Creative, Landing Page, Server-Side Tracking, Attribution, or CRM Qualification). Every agent executing `07-agent-playbooks/` MUST traverse this diagnostic table before issuing any write API call:

| Observed Funnel Symptom | True Root-Cause Layer | Mandatory Agent Diagnostic & Mutation | Strictly Forbidden Agent Action |
| :--- | :--- | :--- | :--- |
| **Platform Conversions Drop `> 40%` Overnight While CRM Demos Stay Flat** | **Layer 5:** Server-Side Tracking / sGTM / CAPI Break | Trigger immediate synthetic form & click-ID test; verify sGTM container status, cookie persistence, and CAPI HTTP 200 responses; pause automated bidding updates until repaired. | **NEVER** pause campaigns, cut budgets, or reset bidding strategies on broken telemetry! |
| **Low Ad CTR (`< 0.5%` Social / `< 3%` Search) or High YouTube CPV (`> $0.14`)** | **Layer 3:** Creative Hook / Visual Pattern Interrupt *(or Layer 8 Placement Pollution)* | First purge junk placements/search terms; next mutate **first 5-second video hook**, thumbnail/UI contrast, or headline angle using approved Claim-Evidence IDs. | **NEVER** raise CPC/CPV bids or turn on broad Audience Expansion to force delivery. |
| **Strong Ad CTR + High LP Bounce (`> 75%`) or Low LP CVR (`< 3.5%`)** | **Layer 4:** Landing Page Scent Break, Speed (`LCP > 2.5s`), or Form Friction | Verify verbatim H1-to-Ad lexical mirror, check mobile above-the-fold CTA visibility & CTA color isolation, test page load speed, and reduce form fields / move gate behind interactive preview. | **NEVER** cut ad bids or blame the ad channel when clicks are qualified but the LP leaks. |
| **High LP Dwell (`> 90s`) + Zero Form Submits** | **Layer 1 & 2:** Weak Commercial Offer, High Perceived Risk, or Skeptical Tone | Audit Claim-to-Proof proximity; swap generic `"Request Demo"` for concrete value wedge (*Interactive Tour, Migration Blueprint, Diagnostic Score*); add Honest Trade-Off / InfoSec micro-trust. | **NEVER** tweak ad creative or bid modifiers when buyers are reading the page and choosing not to convert. |
| **High Form / Tool Volume + Low ICP Match Rate (`< 50%`)** | **Layer 8:** Audience / Keyword Ingress Pollution *(or Layer 1 Freebie Bait)* | Audit Search Terms Report for student/free/support queries; tighten LinkedIn company-size/title overlays; add ICP qualifier verbatim into ad headline (*"For 200+ Seat Security Teams"*); exclude freemail from retargeting & OCT. | **NEVER** scale spend or feed raw unqualified submits back into Google/Meta tCPA bidding. |
| **High ICP Hand-Raisers + Low Demo Show Rate (`< 65%`) or Low SQO Rate (`< 40%`)** | **Layer 7:** Speed-to-Lead / Instant Scheduler / AE Context Handoff | Audit Instant Scheduler embed rate, confirm `< 5 min` routing SLA, verify CRM payload (`score_band`, `competitor_evaluated`, `asset_engaged`) renders on AE card, inspect Sales DQ reason codes. | **NEVER** kill a high-ICP-intent campaign before auditing post-submit routing and SDR/AE follow-up. |
| **Strong SRA Mentions & Branded Search Lift + Weak Last-Click Platform ROAS** | **Layer 6:** Attribution Window & Dark-Funnel Measurement Blindness | Triangulate open-text SRA, View-Through/RLSA Assisted SQOs, and 60–90d holdout cohort lift before evaluating efficiency. | **NEVER** starve upper-funnel Demand Creation (PB-01, PB-04) based on 7-day last-click ROAS. |
| **Verified CP-SQO Rising Gradually (`+30%` over 60d) With Stable LP CVR & Tracking** | **Layer 3 (Creative Fatigue) or Layer 8 (Audience Saturation)** | Inspect 7-day frequency (`> 4–5x` signals fatigue). Rotate net-new creative angles first; if frequency remains high and marginal CP-SQO stays `> 1.3x`, cap spend at marginal efficiency elbow and shift surplus to adjacent playbook. | **NEVER** brute-force scale a saturated channel past its marginal CAC elbow. |

---

## 5. Master Index of Executable Agent Playbooks (`PB-01` – `PB-10`)

Use this portfolio index to select the right mix of **`[PROVEN]` Core (80% Budget)** and **`[EXPERIMENTAL]` Sandbox (20% Budget)** playbooks for your GTM motion, ACV band, and operational maturity.

| ID | Playbook & File Link | Lifecycle Status | Multi-Stage Architecture Summary | Best-Fit GTM Motions | Autonomy Tier | Min Monthly Budget |
| :---: | :--- | :---: | :--- | :--- | :---: | :---: |
| **`PB-01`** | [YouTube Video Waterfall → 50% View Segmentation → Multi-Channel Hand-Raiser](./01-youtube-video-waterfall-to-handraiser.md) | **`[PROVEN]`** | Cold YT Attraction (`>=30%`) → Authority Video (`>=50%` Gate) → LinkedIn/Meta/RLSA/Shorts Mid-Step → 14d Hand-Raiser + 5-Email/SDR Sync | Mid-Market, SMB, PLG/PLS, Advisory | `L3` | `$12K–$15K` |
| **`PB-02`** | [Interactive Tool / Grader Magnet → Score-Segmented Retargeting & Email Blitz](./02-interactive-tool-magnet-to-retargeting-blitz.md) | **`[PROVEN]`** | Cold Search/YT/Meta/SEO → Ungated-First-Screen Tool → Score Band × ICP Gate → Gap-Matched 4-Email + Retargeting → Pre-Filled Hand-Raiser LP | PLG/PLS, SMB, Mid-Market, Advisory | `L3` | `$8K–$12K` |
| **`PB-03`** | [Competitor Displacement Surround-Sound Funnel](./03-competitor-displacement-surround-sound.md) | **`[PROVEN]`** | Search + YT Teardown + G2 + Technographics → Strict Incumbent Tag (`comp_A/B`) → 30d Surround Sound + Comparison LP → Migration Blueprint + Renewal SDR | Mid-Market, Enterprise ABM, SMB | `L3` | `$10K–$15K` |
| **`PB-04`** | [LinkedIn Thought Leader Waterfall → Buying-Committee Saturation → Hand-Raiser Harvest](./04-linkedin-thought-leader-to-search-and-abx-harvest.md) | **`[PROVEN]`** | Executive TLA Zero-Click Warming → Account Engagement Threshold Gate → Multi-Role Buying-Committee Saturation → RLSA + ABX Hand-Raiser Harvest | Enterprise ABM, Mid-Market Sales-Led, ABX | `L3` | `$15K–$60K+` |
| **`PB-05`** | [Google Search Intent Ladder → Engaged-Scroll Segmentation → RLSA & Multi-Channel Closure](./05-google-search-intent-ladder-and-rlsa-loop.md) | **`[PROVEN]`** | Tiered Exact/Phrase Search Capture → Engaged-Scroll & `/pricing` Behavioral Gate → 14/45d Cross-Channel Proof Retargeting + RLSA Loop → Value-Weighted OCT | Mid-Market, High-Velocity SMB, PLG/PLS | `L3` (`L4` at 100+ SQO/mo) | `$12K–$80K+` |
| **`PB-06`** | [Live Teardown Workshop → 4-Cohort Attendance Waterfall → Hand-Raiser Conversion](./06-webinar-and-live-workshop-conversion-waterfall.md) | **`[PROVEN]`** | Multi-Channel Registration → 4-Cohort Attendance & Poll-Intent Gate (High-Intent Live / Passive Live / Replay / No-Show) → Split Retargeting + Custom Audit Hand-Raiser | Mid-Market, Enterprise ABM, Advisory, PLG/PLS | `L3` | `$8K–$35K/event` |
| **`PB-07`** | [Autonomous Full-Stack Ad + Landing Page + Design/Tone Co-Evolution Loop](./07-exp-autonomous-full-stack-lp-and-ad-co-evolution.md) | **`[EXPERIMENTAL]`** | Weekly VoC/Telemetry Synthesis → Token-Contract Linted Atomic Demand Bundles (Ad + Modular LP + Email) → Synthetic Canary QA → SQO-Weighted Bandit Allocation | Mid-Market, SMB, PLG (`$50K+/mo` spend) | `L3 → L4` | `$10K–$25K` *(Sandbox)* |
| **`PB-08`** | [AI Search (GEO/LLM Referral) → Dedicated Proof Retargeting & Capture Flywheel](./08-exp-ai-search-geo-to-paid-capture-flywheel.md) | **`[EXPERIMENTAL]`** | Commercial GEO Citation Engineering → sGTM LLM Referrer + Deep-URL Detection → Shortlist Proof LP + Neutral Retargeting Surround → SRA + Holdout Validation | All B2B SaaS, DevTools, Category Challengers | `L2–L3` | `$5K–$15K` *(Sandbox)* |
| **`PB-09`** | [AI-Generated Micro-Vertical Programmatic Funnels (1:Few at 1:Many Scale)](./09-exp-micro-vertical-programmatic-abx-pods.md) | **`[EXPERIMENTAL]`** | Niche Vertical Pod Selection → Evidence-Gated Micro-LP + Vertical Creative + Outbound Kit Generation → 30-Day Signal-Gated Sprint → Graduation vs. Sunset Pruning | Horizontal/Multi-Vertical Mid-Market & Enterprise ABX | `L3` | `$6K–$15K` *(Sandbox)* |
| **`PB-10`** | [Real-Time Buying-Signal Spike → 72-Hour Multi-Channel Surround-Sound Blitz](./10-exp-dark-funnel-trigger-to-instant-surround-sound.md) | **`[EXPERIMENTAL]`** | Real-Time Dark-Funnel & Intent Signal Spike → Automated 72-Hour Multi-Channel Air-Cover (LinkedIn + YouTube + RLSA) → HITL Day-3 Buying-Committee Outreach → Holdout Lift | Mid-Market & Enterprise Sales-Led / Hybrid ABX (`$30K–$300K+ ACV`) | `L3` | `$10K–$25K` *(Sandbox)* |

---

## 6. Playbook Portfolio Sequencing by Company Stage

Do not deploy all 10 playbooks simultaneously. Agents and GTM leaders should stack playbooks sequentially according to capture maturity and monthly media capacity:

1. **Stage A — Capture & High-Intent Foundation (`$15K–$30K/mo`):** Deploy **`PB-05` (Search Intent Ladder)** + **`PB-03` (Competitor Displacement)** first to lock down existing in-market demand with sGTM/OCT verified cleanly.
2. **Stage B — Scalable Demand Creation & Mid-Funnel Engines (`$30K–$75K/mo`):** Layer **`PB-01` (YouTube 50% Video Waterfall)** and **`PB-02` (Interactive Tool Grader Blitz)**—or **`PB-04` (LinkedIn TLA → ABX Harvest)** + **`PB-06` (Live Teardown Workshop)** for ACVs `> $50K`—to build self-filling warm pools that supercharge RLSA and direct pipeline.
3. **Stage C — Experimental Frontier Allocation (`$75K+/mo`, Strict 20% Sandbox):** Allocate up to 20% of spend across 1–2 **`[EXPERIMENTAL]`** playbooks (`PB-07`–`PB-10`) at a time, enforcing strict 60–90 day validation gates before graduating any winner into the Core 80% portfolio.

---

## Related Playbooks & Templates

- **Core Agentic & Full-Stack Methodologies:** [07. Full-Stack Agentic Demand Systems](../03-core-methodologies/07-full-stack-agentic-demand-systems.md) · [08. Multi-Channel Paid Funnels & Orchestration](../03-core-methodologies/08-multi-channel-paid-funnels-and-orchestration.md) · [09. High-Traffic B2B Acquisition Engines](../03-core-methodologies/09-high-traffic-b2b-acquisition-engines.md) · [10. End-to-End Conversion Engineering](../03-core-methodologies/10-landing-pages-tracking-and-message-match.md)
- **Measurement & Experimentation:** [01. Hybrid Attribution Framework](../04-measurement-and-analytics/01-hybrid-attribution-framework.md) · [02. Incrementality Testing & MMM](../04-measurement-and-analytics/02-incrementality-and-mmm.md) · [04. Growth Experimentation & Compounding Loops](../04-measurement-and-analytics/04-experimentation-and-growth-loops.md)
- **SOPs & Operational Templates:** [SOP 02: Campaign Launch & QA](../05-sops/02-campaign-launch-and-qa-sop.md) · [SOP 06: Full-Funnel Google Ads & Multi-Channel Setup](../05-sops/06-full-funnel-google-multichannel-setup-sop.md) · [Template 04: Growth Experiment Brief & Master Log](../06-templates/04-experiment-brief-and-log.md) · [Template 08: Multi-Channel Funnel & LP Blueprint](../06-templates/08-multichannel-funnel-and-lp-blueprint.md)
- **GTM Motion Selection:** [05. Cross-Motion Selection & Hybrid Transition Matrix](../02-gtm-motions/05-motion-selection-matrix.md)
