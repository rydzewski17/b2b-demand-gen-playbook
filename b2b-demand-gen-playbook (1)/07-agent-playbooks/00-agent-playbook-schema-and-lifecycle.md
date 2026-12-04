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

### Evidence Labels: `ESTABLISHED` vs. `PROVEN`

Two labels describe a playbook that is not experimental. They must not be used interchangeably.

- **`ESTABLISHED`:** The mechanics are documented by platforms or are standard, well-known practice (for example, sequencing ads by viewer behavior, frequency caps, suppression of earlier stages). The numeric thresholds are **planning defaults** and have not been validated by live spend in this organization. Agents may run an `ESTABLISHED` play in the core budget, but they must label every threshold as an assumption and calibrate it within 30–60 days.
- **`PROVEN`:** Requires **live evidence** that meets the gate in the table below: 60–90 days of spend, verified SQO and payback results, and incrementality evidence. A playbook may not be labelled `PROVEN` on the basis of this repository's text alone.

**Repository note (current state):** This repository contains no case data, experiment logs, or source citations for the numeric thresholds in `PB-02` through `PB-06`. Under this rule, those playbooks are `PROVEN` only in name. Each should be re-labelled `ESTABLISHED` until a team with live data promotes it. `PB-01` has already been re-labelled, and its Tier A premium is the subject of `PB-11`. Re-labelling is tracked as an open decision in the review log, not applied silently.

### Maturity Levels (Basic / Advanced / Expert)

Evidence labels say **how well established** a playbook is. Maturity levels say **how much capability it needs**. Every playbook declares an entry level and describes Level 1 (Basic), Level 2 (Advanced), and Level 3 (Expert) execution, with requirements and a move-up condition. An agent must check the account's actual capabilities against the level's requirements before choosing a level, and must not skip levels. Definitions and the full level matrix are in the [Visual Playbook Map](../PLAYBOOK-MAP.md).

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
status: "HYPOTHESIS | EXPERIMENTAL | ESTABLISHED | PROVEN | DEPRECATED"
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

## 5. Master Index of Executable Agent Playbooks (`PB-01` – `PB-113`)

For a visual funnel map, a selection decision tree, and handoffs between plays, see the [Visual Playbook Map](../PLAYBOOK-MAP.md).

Use this portfolio index to select the right mix of **`[PROVEN]` Core (80% Budget)** and **`[EXPERIMENTAL]` Sandbox (20% Budget)** playbooks for your GTM motion, ACV band, and operational maturity.

| ID | Playbook & File Link | Lifecycle Status | Multi-Stage Architecture Summary | Best-Fit GTM Motions | Autonomy Tier | Min Monthly Budget |
| :---: | :--- | :---: | :--- | :--- | :---: | :---: |
| **`PB-01`** | [YouTube Video Waterfall → 50% View Segmentation → Multi-Channel Hand-Raiser](./01-youtube-video-waterfall-to-handraiser.md) | **`[ESTABLISHED]`** | Video 1 counted view → Video 2 `>=50%` Gate (Tier A) → LinkedIn/Meta/RLSA/Shorts Mid-Step (Tier B: limited) → 14d Hand-Raiser + 5-Email/SDR Sync; Tier A premium is validated by PB-11 | Mid-Market, SMB, PLG/PLS, Advisory | `L3` | `$12K–$15K` |
| **`PB-02`** | [Interactive Tool / Grader Magnet → Score-Segmented Retargeting & Email Blitz](./02-interactive-tool-magnet-to-retargeting-blitz.md) | **`[PROVEN]`** | Cold Search/YT/Meta/SEO → Ungated-First-Screen Tool → Score Band × ICP Gate → Gap-Matched 4-Email + Retargeting → Pre-Filled Hand-Raiser LP | PLG/PLS, SMB, Mid-Market, Advisory | `L3` | `$8K–$12K` |
| **`PB-03`** | [Competitor Displacement Surround-Sound Funnel](./03-competitor-displacement-surround-sound.md) | **`[PROVEN]`** | Search + YT Teardown + G2 + Technographics → Strict Incumbent Tag (`comp_A/B`) → 30d Surround Sound + Comparison LP → Migration Blueprint + Renewal SDR | Mid-Market, Enterprise ABM, SMB | `L3` | `$10K–$15K` |
| **`PB-04`** | [LinkedIn Thought Leader Waterfall → Buying-Committee Saturation → Hand-Raiser Harvest](./04-linkedin-thought-leader-to-search-and-abx-harvest.md) | **`[PROVEN]`** | Executive TLA Zero-Click Warming → Account Engagement Threshold Gate → Multi-Role Buying-Committee Saturation → RLSA + ABX Hand-Raiser Harvest | Enterprise ABM, Mid-Market Sales-Led, ABX | `L3` | `$15K–$60K+` |
| **`PB-05`** | [Google Search Intent Ladder → Engaged-Scroll Segmentation → RLSA & Multi-Channel Closure](./05-google-search-intent-ladder-and-rlsa-loop.md) | **`[PROVEN]`** | Tiered Exact/Phrase Search Capture → Engaged-Scroll & `/pricing` Behavioral Gate → 14/45d Cross-Channel Proof Retargeting + RLSA Loop → Value-Weighted OCT | Mid-Market, High-Velocity SMB, PLG/PLS | `L3` (`L4` at 100+ SQO/mo) | `$12K–$80K+` |
| **`PB-06`** | [Live Teardown Workshop → 4-Cohort Attendance Waterfall → Hand-Raiser Conversion](./06-webinar-and-live-workshop-conversion-waterfall.md) | **`[PROVEN]`** | Multi-Channel Registration → 4-Cohort Attendance & Poll-Intent Gate (High-Intent Live / Passive Live / Replay / No-Show) → Split Retargeting + Custom Audit Hand-Raiser | Mid-Market, Enterprise ABM, Advisory, PLG/PLS | `L3` | `$8K–$35K/event` |
| **`PB-07`** | [Autonomous Full-Stack Ad + Landing Page + Design/Tone Co-Evolution Loop](./07-exp-autonomous-full-stack-lp-and-ad-co-evolution.md) | **`[EXPERIMENTAL]`** | Weekly VoC/Telemetry Synthesis → Token-Contract Linted Atomic Demand Bundles (Ad + Modular LP + Email) → Synthetic Canary QA → SQO-Weighted Bandit Allocation | Mid-Market, SMB, PLG (`$50K+/mo` spend) | `L3 → L4` | `$10K–$25K` *(Sandbox)* |
| **`PB-08`** | [AI Search (GEO/LLM Referral) → Dedicated Proof Retargeting & Capture Flywheel](./08-exp-ai-search-geo-to-paid-capture-flywheel.md) | **`[EXPERIMENTAL]`** | Commercial GEO Citation Engineering → sGTM LLM Referrer + Deep-URL Detection → Shortlist Proof LP + Neutral Retargeting Surround → SRA + Holdout Validation | All B2B SaaS, DevTools, Category Challengers | `L2–L3` | `$5K–$15K` *(Sandbox)* |
| **`PB-09`** | [AI-Generated Micro-Vertical Programmatic Funnels (1:Few at 1:Many Scale)](./09-exp-micro-vertical-programmatic-abx-pods.md) | **`[EXPERIMENTAL]`** | Niche Vertical Pod Selection → Evidence-Gated Micro-LP + Vertical Creative + Outbound Kit Generation → 30-Day Signal-Gated Sprint → Graduation vs. Sunset Pruning | Horizontal/Multi-Vertical Mid-Market & Enterprise ABX | `L3` | `$6K–$15K` *(Sandbox)* |
| **`PB-10`** | [Real-Time Buying-Signal Spike → 72-Hour Multi-Channel Surround-Sound Blitz](./10-exp-dark-funnel-trigger-to-instant-surround-sound.md) | **`[EXPERIMENTAL]`** | Real-Time Dark-Funnel & Intent Signal Spike → Automated 72-Hour Multi-Channel Air-Cover (LinkedIn + YouTube + RLSA) → HITL Day-3 Buying-Committee Outreach → Holdout Lift | Mid-Market & Enterprise Sales-Led / Hybrid ABX (`$30K–$300K+ ACV`) | `L3` | `$10K–$25K` *(Sandbox)* |
| **`PB-11`** | [YouTube 50% Viewer Holdout Validation](./11-exp-youtube-50pct-viewer-holdout-validation.md) | **`[EXPERIMENTAL]`** | Tier A (50%-viewer) users randomly split into mid-step treatment and holdout → SQO-per-1,000 comparison at 60–90 days → pass / fail / inconclusive gate for PB-01 Stages 3–4 | Any motion running PB-01 (Mid-Market, SMB, PLG/PLS, Advisory) | `L2` | Set by sample-size rule *(Sandbox)* |
| **`PB-12`** | [High-Intent Page Abandonment → Objection-Matched Recovery](./12-high-intent-page-abandonment-recovery.md) | **`[ESTABLISHED]`** | Pricing/demo/compare abandon → identity split (known, account-only, anonymous) → objection-matched 14d recovery → page-specific hand-raiser | Mid-Market, SMB, PLG/PLS | `L3` | Set by audience size |
| **`PB-13`** | [Closed-Lost & Stalled-Opportunity Re-Engagement](./13-closed-lost-and-stalled-opportunity-reengagement.md) | **`[ESTABLISHED]`** | Segment by loss reason → wait for the trigger that removes it → AE what-changed note + 21d air cover → linked new opp | Mid-Market & Enterprise Sales-Led, Advisory | `L2` | Mostly AE time |
| **`PB-14`** | [Customer Expansion & Cross-Sell (Health-Gated)](./14-customer-expansion-and-cross-sell-waterfall.md) | **`[ESTABLISHED]`** | Health gate → renewal window check → adoption or signal-matched expansion offer → CSM-owned expansion opp | PLG/PLS, Mid-Market, Enterprise | `L2` | Mostly CS time |
| **`PB-15`** | [Customer Advocacy → Referral & Peer-Proof Flywheel](./15-customer-advocacy-referral-flywheel.md) | **`[ESTABLISHED]`** | Success moment → 6-rung ask ladder → claim-evidence library feeds all plays → advocate-sent referral intro | All | `L2` | Program cost |
| **`PB-16`** | [Executive Dinner & Field Event Waterfall](./16-executive-dinner-and-field-event-waterfall.md) | **`[ESTABLISHED]`** | Account warm-up → personal invites → vendor-light event → 5-cohort follow-up → 1:1 working session | Enterprise ABM, Mid-Market Tier 1, Advisory | `L2` | Per event |
| **`PB-17`** | [Free Trial Activation → PQL Hand-Raiser](./17-free-trial-activation-to-pql-handraiser.md) | **`[ESTABLISHED]`** | Signup → data-chosen activation milestone → fit + team signal = PQL → in-app expert offer + sales-assist | PLG, PLS, SMB with trial | `L3` | Product + sales-assist time |
| **`PB-18`** | [Integration Partner & Marketplace Co-Marketing](./18-integration-partner-and-marketplace-co-marketing.md) | **`[ESTABLISHED]`** | Joint use case + listing → borrowed reach → account mapping → reciprocal co-sell intros | PLG/PLS, Mid-Market, Enterprise ecosystems | `L2` | Program cost |
| **`PB-19`** | [Tier 1 Direct Mail + Digital Surround](./19-tier1-direct-mail-and-digital-surround.md) | **`[ESTABLISHED]`** | 2-week account warm-up → recipient-confirmed offer mailer → delivery-triggered SDR follow-up + ads | Enterprise ABM, Mid-Market Tier 1 | `L2` | Per account |
| **`PB-20`** | [LinkedIn Native Video Quartile Waterfall](./20-exp-linkedin-video-quartile-waterfall.md) | **`[EXPERIMENTAL]`** | Video A 50% → Video B 75% → lead gen form + form-abandon retarget; randomized account-split test vs current LinkedIn play | Mid-Market & Enterprise, title-defined ICP | `L2` | Fixed sandbox cap |
| **`PB-21`** | [AI Chat Concierge on High-Intent Pages](./21-exp-ai-chat-concierge-inbound-qualification.md) | **`[EXPERIMENTAL]`** | Randomized session split → grounded AI answers + light qualification → instant booking or human handoff; audited guardrails | Mid-Market, SMB, PLG/PLS | `L2` | Fixed sandbox cap |
| **`PB-22`** | [Private Peer Roundtable Series](./22-exp-private-peer-roundtable-series.md) | **`[EXPERIMENTAL]`** | Randomized account invite vs control → 3 moderated vendor-light sessions → separate 1:1 offer | Enterprise ABM, Advisory | `L2` | Fixed sandbox cap |
| **`PB-23`** | [Tiered ABM Orchestration (1:1 / 1:Few / 1:Many)](./23-tiered-abm-orchestration-1to1-1tofew-1tomany.md) | **`[ESTABLISHED]`** | Shared TAL → tiers → account engagement score → stage (unaware to MQA) → tier-and-stage play matrix → weekly pod decisions | Enterprise ABM, Mid-Market Sales-Led | `L3` Tier 3 / `L2` Tier 1-2 | Program budget |
| **`PB-24`** | [In-Pipeline Deal Acceleration & Multithreading](./24-in-pipeline-deal-acceleration-and-multithreading.md) | **`[ESTABLISHED]`** | Open deal → gap diagnosis (role, value, risk, proof, momentum) → AE-approved asset or air cover → stage movement | Enterprise & Mid-Market Sales-Led | `L2` | Mostly enablement time |
| **`PB-25`** | [Quality-Gated Content Syndication](./25-quality-gated-content-syndication.md) | **`[ESTABLISHED]`** | Vendor-distributed asset → pre-CRM validation gate → separate nurture lane → routed only on the contact's own later intent | Mid-Market & Enterprise with TAL | `L3` validation / `L2` vendor | Capped trial per vendor |
| **`PB-26`** | [Rented Community Expert Participation](./26-rented-community-expert-participation.md) | **`[ESTABLISHED]`** | Agent finds and researches threads → named experts answer with disclosure → theme mining → SRA-measured demand | All; DevTools, RevOps, Advisory | `L2` (humans post) | Expert time |
| **`PB-27`** | [Owned Community → Consented Account Signals](./27-exp-owned-community-to-account-signal-pipeline.md) | **`[EXPERIMENTAL]`** | Opt-in company sharing → aggregate account activity → PB-23 score; members reach sales only by asking; trust guardrail | PLG/PLS, DevTools, Mid-Market | `L2` | Community program *(Sandbox)* |
| **`PB-100`** | [Open-Source or Free-Tool Community-Led Growth](./100-open-source-and-free-tool-community-growth.md) | **`[ESTABLISHED]`** | Grow adoption through an open-source project or free tool with an active community, converting organizations that need enterprise features. | DevTools, Data, Infrastructure | `L2` | See playbook |
| **`PB-101`** | [Self-Reported Attribution (SRA) Rollout & Coding](./101-self-reported-attribution-rollout.md) | **`[ESTABLISHED]`** | Add an open-text 'How did you hear about us?' field to hand-raiser forms, code responses monthly, and use them alongside software attribution. | All | `L3` | See playbook |
| **`PB-102`** | [Paid Social Geo-Holdout Lift Test](./102-paid-social-geo-holdout-lift-test.md) | **`[ESTABLISHED]`** | Turn a paid channel off in matched regions to measure its incremental pipeline, instead of trusting platform attribution. | Mid-Market, SMB, PLG | `L2` | See playbook |
| **`PB-103`** | [Branded Search Pause Test & Brand-Lift Tracking](./103-branded-search-pause-and-lift-test.md) | **`[ESTABLISHED]`** | Measure what branded search ads add over organic results, and track branded search volume as a health metric for creation channels. | All | `L2` | See playbook |
| **`PB-104`** | [Lead Scoring → Account Scoring Migration](./104-lead-to-account-scoring-migration.md) | **`[ESTABLISHED]`** | Move from individual lead scores to account-level engagement and fit scores, validated against past opportunities. | Mid-Market, Enterprise | `L2` | See playbook |
| **`PB-105`** | [Monthly Marginal-CPA Budget Reallocation Loop](./105-monthly-marginal-cpa-budget-reallocation.md) | **`[ESTABLISHED]`** | Move budget each month toward the playbooks whose next dollar buys the most qualified pipeline, using triangulated measurement. | All with multiple paid playbooks | `L2` | See playbook |
| **`PB-106`** | [Lightweight Marketing Mix Model for B2B](./106-exp-lightweight-mmm.md) | **`[EXPERIMENTAL]`** | Build a simple, regularly updated mix model calibrated with incrementality tests, and test whether it improves budget decisions. | Mid-Market, SMB, PLG with multiple channels | `L2` | See playbook |
| **`PB-107`** | [Waterfall Enrichment & CRM Data Hygiene](./107-waterfall-enrichment-and-crm-data-hygiene.md) | **`[ESTABLISHED]`** | Keep account and contact data accurate with multi-source enrichment, deduplication, and decay checks, because every playbook depends on it. | All | `L3` | See playbook |
| **`PB-108`** | [Creative Fatigue Monitoring & Refresh Loop](./108-creative-fatigue-monitoring-loop.md) | **`[ESTABLISHED]`** | Watch frequency, engagement decay, and cost trends per creative, and refresh before performance drops, using a library of tested hooks. | All paid | `L3` | See playbook |
| **`PB-109`** | [Synthetic Buyer Panel for Message Pre-Testing](./109-exp-synthetic-buyer-panel-message-pretest.md) | **`[EXPERIMENTAL]`** | Use AI-simulated buyer personas, grounded in real interview data, to screen message variants before testing the survivors with real buyers. | All | `L2` | See playbook |
| **`PB-110`** | [AI-Generated Account Research Brief as an Offer](./110-exp-ai-generated-account-research-brief-offer.md) | **`[EXPERIMENTAL]`** | Offer target accounts a personalized, human-verified research brief (benchmarks, peer moves, options) and test whether it opens more meetings than standard outreach. | Mid-Market, Enterprise, Advisory | `L2` | See playbook |
| **`PB-111`** | [Consented Voice-AI Callback for Inbound Requests](./111-exp-consented-voice-ai-inbound-callback.md) | **`[EXPERIMENTAL]`** | Test an AI voice assistant that calls back inbound requesters who explicitly asked for a call, to qualify and book within minutes, with full disclosure and legal review. | SMB, Mid-Market (high inbound volume) | `L2` | See playbook |
| **`PB-112`** | [AI Pre-Publish Claim & Brand Compliance Checker](./112-exp-ai-claim-compliance-checker.md) | **`[EXPERIMENTAL]`** | An agent checks every ad, page, and email against the claim-evidence library and brand rules before publishing, and the test measures errors caught versus human review alone. | All | `L2` | See playbook |
| **`PB-113`** | [Build-in-Public Founder Narrative](./113-exp-build-in-public-founder-narrative.md) | **`[EXPERIMENTAL]`** | Share real metrics, decisions, and lessons openly as you build, and test whether transparency creates more qualified demand than standard founder content. | PLG, SMB, early-stage startups | `L2` | See playbook |
| **`PB-28`** | [Branded Search Defense & Competitor Conquest Policy](./28-branded-search-defense-and-competitor-conquest.md) | **`[ESTABLISHED]`** | Decide brand and competitor bidding from data: protect brand terms where rivals bid, test brand pause where they do not, and run competitor terms only with an honest comparison page. | All | `L3` | See playbook |
| **`PB-29`** | [Microsoft Ads Search with LinkedIn Profile Targeting](./29-microsoft-ads-linkedin-profile-targeting-search.md) | **`[ESTABLISHED]`** | Layer LinkedIn company, industry, and job-function data onto Microsoft Ads search to bid up for ICP searchers on proven keywords. | Mid-Market, Enterprise, SMB with defined ICP | `L3` | See playbook |
| **`PB-30`** | [Performance Max for B2B Trained on Qualified-Lead Values](./30-performance-max-for-b2b-with-qualified-values.md) | **`[ESTABLISHED]`** | Run Google Performance Max only when it learns from CRM-qualified outcomes with values, behind brand and placement guardrails. | Mid-Market, SMB, PLG | `L3` | See playbook |
| **`PB-31`** | [Google Demand Gen Campaigns Seeded with Customer Match & Qualified Converters](./31-google-demand-gen-campaigns-with-customer-match-seeds.md) | **`[ESTABLISHED]`** | Use Google Demand Gen (YouTube, Discover, Gmail) with first-party seed lists of best customers and SQOs to find similar buyers, gated by qualified-value bidding. | Mid-Market, SMB, PLG | `L3` | See playbook |
| **`PB-32`** | [Review-Site Category Capture & Buyer-Intent Retargeting](./32-review-site-category-capture-and-intent-retargeting.md) | **`[ESTABLISHED]`** | Win the review-site category page with verified reviews and a complete profile, then use the site's buyer-intent data (where licensed) for account-level follow-up. | SMB, Mid-Market, PLG | `L2` | See playbook |
| **`PB-33`** | [Cross-Channel Retargeting Recency Ladder (0–7 / 8–30 / 31–90 Days)](./33-cross-channel-retargeting-recency-ladder.md) | **`[ESTABLISHED]`** | Retarget site visitors by recency and intent with different messages and caps per window, so recent high-intent visitors see offers and older visitors see proof. | All | `L3` | See playbook |
| **`PB-34`** | [LinkedIn Document Ads with Preview-Gated Lead Gen](./34-linkedin-document-ads-preview-gated.md) | **`[ESTABLISHED]`** | Let buyers read a useful preview in the feed, gate the rest with a Lead Gen Form, and retarget readers who did not unlock. | Mid-Market, Enterprise, Advisory | `L3` | See playbook |
| **`PB-35`** | [LinkedIn Message & Conversation Ads to Warm Audiences Only](./35-linkedin-conversation-ads-to-warm-audiences.md) | **`[ESTABLISHED]`** | Send sponsored messages only to people who already engaged (event registrants, document readers, video viewers) with choose-your-path options, never to cold lists. | Mid-Market, Enterprise | `L2` | See playbook |
| **`PB-36`** | [Meta & Instagram Retargeting for SMB and Owner-Operator Buyers](./36-meta-and-instagram-b2b-retargeting-for-smb.md) | **`[ESTABLISHED]`** | Use Meta mainly for retargeting and lookalikes of qualified customers when buyers are owner-operators or small teams who live on Facebook and Instagram. | High-Velocity SMB, PLG, Services | `L3` | See playbook |
| **`PB-37`** | [Reddit Ads + Community Listening for Technical Buyers](./37-exp-reddit-ads-for-technical-buyers.md) | **`[EXPERIMENTAL]`** | Test whether Reddit's community and keyword targeting reaches technical evaluators more cheaply than LinkedIn, with community-native creative. | DevTools, IT, Security, Data | `L2` | See playbook |
| **`PB-38`** | [Connected TV for B2B Account-Based Awareness](./38-exp-connected-tv-for-b2b-abm.md) | **`[EXPERIMENTAL]`** | Test household/IP-level CTV ads to target-account employees as an awareness layer, measured by account engagement lift against control accounts. | Enterprise ABM | `L2` | See playbook |
| **`PB-39`** | [Programmatic Account-Based Display (ABM DSP) with Control Accounts](./39-programmatic-account-based-display.md) | **`[ESTABLISHED]`** | Serve display and native ads to target accounts through an ABM ad platform, judged on account engagement and opportunity lift against held-out accounts. | Enterprise ABM, Mid-Market TAL | `L3` | See playbook |
| **`PB-40`** | [Podcast Host-Read Ads with Vanity URLs & Self-Reported Attribution](./40-podcast-host-read-ads-with-vanity-url.md) | **`[ESTABLISHED]`** | Buy host-read spots on niche B2B podcasts the ICP trusts, with a dedicated offer page and SRA to measure what tracking cannot. | All, especially SMB, Mid-Market, Advisory | `L2` | See playbook |
| **`PB-41`** | [Niche Newsletter Sponsorship → Owned-List Capture](./41-newsletter-sponsorship-to-owned-list.md) | **`[ESTABLISHED]`** | Sponsor niche newsletters the ICP reads, offer something worth subscribing to, and convert rented attention into your owned list. | All | `L2` | See playbook |
| **`PB-42`** | [Bottom-of-Funnel Pain-Point SEO (Jobs-to-Be-Done Pages)](./42-bofu-pain-point-seo-pages.md) | **`[ESTABLISHED]`** | Publish pages that answer the specific problems buyers search when they are close to choosing a solution, each with a direct next step. | All | `L2` | See playbook |
| **`PB-43`** | [Programmatic SEO for Integrations & Use Cases (With a Quality Gate)](./43-programmatic-seo-integrations-and-use-cases.md) | **`[ESTABLISHED]`** | Generate templated pages for real integration and use-case combinations only where each page carries unique, useful data, avoiding scaled-content abuse. | PLG, SMB, Mid-Market | `L2` | See playbook |
| **`PB-44`** | [Original Research Report as a 6-Month Content Tentpole](./44-original-research-report-tentpole.md) | **`[ESTABLISHED]`** | Run a credible survey or data study once, then turn it into months of content, PR, sales assets, and events. | Mid-Market, Enterprise, Advisory | `L2` | See playbook |
| **`PB-45`** | [Live Benchmark Data Product from Anonymized Customer Data](./45-exp-live-benchmark-data-product.md) | **`[EXPERIMENTAL]`** | Publish a continuously updated benchmark built from anonymized, aggregated product data, letting buyers compare themselves and request a personal readout. | PLG, SaaS with usage data | `L2` | See playbook |
| **`PB-46`** | [Template & Resource Library Engine](./46-template-and-resource-library-engine.md) | **`[ESTABLISHED]`** | Publish genuinely useful templates (checklists, calculators, plans) that solve a job today, with a natural path to the product that automates it. | PLG, SMB, Mid-Market | `L2` | See playbook |
| **`PB-47`** | [YouTube Search Channel: How-To Videos That Rank](./47-youtube-search-channel-how-to-videos.md) | **`[ESTABLISHED]`** | Build an organic YouTube library answering practical how-to questions in your category, feeding PB-01 audiences and branded search. | All, especially technical and PLG | `L2` | See playbook |
| **`PB-48`** | [Developer Documentation as an Acquisition Channel](./48-developer-docs-as-acquisition.md) | **`[ESTABLISHED]`** | Treat public docs, API references, and quickstarts as search-ranking, trust-building pages with a path to a free tier or sandbox. | DevTools, APIs, Data/IT products | `L2` | See playbook |
| **`PB-49`** | [Interactive Demo Gallery (Self-Serve Product Tours)](./49-interactive-demo-gallery.md) | **`[ESTABLISHED]`** | Publish a gallery of short, ungated product tours by use case and role, so buyers can see the product before talking to sales. | SMB, Mid-Market, PLG | `L3` | See playbook |
| **`PB-50`** | [Content Upgrade: Ungated Article, Optional Gated Add-On](./50-content-upgrade-ungated-article-gated-template.md) | **`[ESTABLISHED]`** | Keep the main content fully open and offer a specific add-on (template, checklist, calculator) for an email, capturing intent without blocking reach. | All | `L3` | See playbook |
| **`PB-51`** | [AI Answer Share-of-Voice Monitoring & Content Gap Closing](./51-exp-ai-answer-share-of-voice-and-gap-closing.md) | **`[EXPERIMENTAL]`** | Track how AI assistants describe and recommend your category for a fixed prompt set, then close gaps with citable content and third-party presence. | All | `L2` | See playbook |
| **`PB-52`** | [Agent-Ready Website: Machine-Readable Pricing, Docs & Product Facts](./52-exp-agent-ready-website.md) | **`[EXPERIMENTAL]`** | Make product facts, pricing, security, and docs easy for AI agents and assistants to read accurately, and test whether that raises accurate AI recommendations and agent-sourced traffic. | All, especially PLG and technical | `L2` | See playbook |
| **`PB-53`** | [Category Point-of-View Launch (Name the Problem)](./53-category-point-of-view-launch.md) | **`[ESTABLISHED]`** | Publish a clear, opinionated point of view that names a problem buyers feel, then run it across every channel for two quarters. | Mid-Market, Enterprise, category challengers | `L2` | See playbook |
| **`PB-54`** | [Founder & Executive LinkedIn Content System](./54-founder-and-executive-linkedin-content-system.md) | **`[ESTABLISHED]`** | A repeatable system for executives to publish specific, experience-based posts weekly, with ghostwriting support and amplification into paid. | All | `L2` | See playbook |
| **`PB-55`** | [Employee Advocacy Program (Experts, Not Megaphones)](./55-employee-advocacy-program.md) | **`[ESTABLISHED]`** | Equip subject-matter experts and customer-facing staff to share their own expertise, with optional suggested content, never forced reposts. | All | `L2` | See playbook |
| **`PB-56`** | [B2B Creator Partnerships (LinkedIn, YouTube, Newsletter Creators)](./56-exp-b2b-creator-partnerships.md) | **`[EXPERIMENTAL]`** | Pay independent creators trusted by the ICP for disclosed, creator-voiced content and test whether it beats equivalent paid media on SQOs. | SMB, Mid-Market, PLG | `L2` | See playbook |
| **`PB-57`** | [Podcast Guest Tour](./57-podcast-guest-tour.md) | **`[ESTABLISHED]`** | Place executives and experts as guests on niche shows the ICP listens to, with a consistent story and a show-specific resource. | All | `L2` | See playbook |
| **`PB-58`** | [Prospect-as-Guest Podcast (ABM Media Play)](./58-prospect-as-guest-abm-podcast.md) | **`[ESTABLISHED]`** | Run your own interview show and invite target-account leaders as guests to share expertise, building relationships without a pitch. | Enterprise ABM, Advisory | `L2` | See playbook |
| **`PB-59`** | [Short-Form Clip Engine: Repurpose Long-Form Into Shorts](./59-short-form-clip-engine.md) | **`[ESTABLISHED]`** | Turn every webinar, podcast, and talk into short vertical clips for LinkedIn, YouTube Shorts, and paid tests. | All | `L3` | See playbook |
| **`PB-60`** | [Owned Newsletter as a Media Asset](./60-owned-newsletter-as-media-asset.md) | **`[ESTABLISHED]`** | Run a newsletter the ICP would pay attention to even if you sold nothing, and use it as the core of nurture and creation. | All | `L2` | See playbook |
| **`PB-61`** | [Data-Led PR & Earned Media](./61-data-led-pr-and-earned-media.md) | **`[ESTABLISHED]`** | Pitch journalists and newsletters with original data and a clear story, earning coverage and links that support search and AI-answer visibility. | Mid-Market, Enterprise | `L2` | See playbook |
| **`PB-62`** | [Analyst Relations → Shortlist Inclusion](./62-analyst-relations-to-shortlist.md) | **`[ESTABLISHED]`** | Brief the industry analysts enterprise buyers consult, so you appear on shortlists and are described accurately. | Enterprise | `L2` | See playbook |
| **`PB-63`** | [Champion Job-Change Follow (Former Users & Buyers)](./63-champion-job-change-follow.md) | **`[ESTABLISHED]`** | When a former champion or power user joins a new ICP company, reach out personally with congratulations first and a relevant offer later. | All B2B with named users | `L2` | See playbook |
| **`PB-64`** | [Hiring-Signal Outbound](./64-hiring-signal-outbound.md) | **`[ESTABLISHED]`** | Use job postings that reveal a relevant initiative (new team, tool mentioned, role you serve) as the reason for timely, specific outreach. | Mid-Market, Enterprise, SMB | `L2` | See playbook |
| **`PB-65`** | [Funding, Leadership Change & M&A Triggers](./65-funding-leadership-and-mna-triggers.md) | **`[ESTABLISHED]`** | Respond to funding rounds, new leaders in your buyer role, and mergers with timed, relevant outreach and account air cover. | All | `L2` | See playbook |
| **`PB-66`** | [Technographic Change Trigger (Tool Added, Removed, or Renewing)](./66-technographic-change-trigger.md) | **`[ESTABLISHED]`** | Act when an account adopts a complementary tool, drops a competitor, or approaches a competitor's renewal. | Mid-Market, Enterprise | `L2` | See playbook |
| **`PB-67`** | [Third-Party Intent Surge with Validation & Holdout](./67-third-party-intent-surge-with-validation.md) | **`[ESTABLISHED]`** | Use third-party intent surges only after validating them against first-party signals, and measure with a held-out set of surging accounts. | Mid-Market, Enterprise | `L3` | See playbook |
| **`PB-68`** | [Multichannel Sequence (Email + LinkedIn + Phone) with Deliverability Guardrails](./68-multichannel-sequence-with-deliverability-guardrails.md) | **`[ESTABLISHED]`** | A short, relevant multichannel sequence for signal-qualified accounts, run within sender rules and consent requirements. | All sales-led | `L2` | See playbook |
| **`PB-69`** | [Email Infrastructure & Deliverability Hygiene](./69-cold-email-infrastructure-and-deliverability.md) | **`[ESTABLISHED]`** | Set up and monitor authentication, unsubscribe handling, complaint rates, and list hygiene so outreach and nurture reach inboxes. | All | `L3` | See playbook |
| **`PB-70`** | [AI-Researched 1:1 Outbound with Human Review (AI SDR, Supervised)](./70-exp-ai-researched-outbound-with-human-review.md) | **`[EXPERIMENTAL]`** | Let an AI agent research accounts and draft personalized outreach, with a human approving every message, and test against human-only outreach. | Mid-Market, Enterprise | `L2` | See playbook |
| **`PB-71`** | [Personalized Video Prospecting (Recorded by a Real Person)](./71-personalized-video-prospecting.md) | **`[ESTABLISHED]`** | Send short recorded videos that walk through something specific to the account (their site, a benchmark), used for high-value accounts only. | Mid-Market, Enterprise, Advisory | `L2` | See playbook |
| **`PB-72`** | [Third-Party Conference Pre/Post Outreach (Attendee & Speaker Signals)](./72-third-party-event-attendee-outbound.md) | **`[ESTABLISHED]`** | Use public speaker lists and lawful attendee signals around industry conferences to book meetings before and follow up after. | All with conference-heavy markets | `L2` | See playbook |
| **`PB-73`** | [Buying-Committee Mapping & Role-Based Content Kit](./73-buying-committee-mapping-and-role-content-kit.md) | **`[ESTABLISHED]`** | Map each target account's buying committee and give every role a short asset answering its specific question, delivered by the right person. | Mid-Market, Enterprise | `L2` | See playbook |
| **`PB-74`** | [Account-Specific Microsite / Personalized Content Hub](./74-account-specific-microsite-hub.md) | **`[ESTABLISHED]`** | Build a private or personalized page per Tier 1 account with relevant proof, assets, and next steps that the champion can share internally. | Enterprise, Mid-Market Tier 1 | `L2` | See playbook |
| **`PB-75`** | [Executive Sponsor Program (Exec-to-Exec)](./75-executive-sponsor-program.md) | **`[ESTABLISHED]`** | Assign senior executives to Tier 1 accounts and deals for peer relationships, used sparingly at key moments. | Enterprise | `L2` | See playbook |
| **`PB-76`** | [Mutual Action Plan & Digital Sales Room](./76-mutual-action-plan-and-digital-sales-room.md) | **`[ESTABLISHED]`** | Agree a shared plan with the buyer (steps, owners, dates) in a shared space with all assets, reducing slippage in complex deals. | Mid-Market, Enterprise | `L2` | See playbook |
| **`PB-77`** | [Insight-Led Strategic Account Point of View](./77-insight-led-strategic-account-pov.md) | **`[ESTABLISHED]`** | Research one Tier 1 account deeply and present a specific point of view on its situation, opening an executive conversation. | Enterprise, Advisory | `L2` | See playbook |
| **`PB-78`** | [Trade Show Booth Waterfall (Pre / At / Post)](./78-trade-show-booth-waterfall.md) | **`[ESTABLISHED]`** | Treat a booth as a 6-week campaign: pre-booked meetings, a reason to stop by, qualified scans, and fast tiered follow-up. | All with trade-show markets | `L2` | See playbook |
| **`PB-79`** | [Conference Side Event (Breakfast, Happy Hour, Roundtable)](./79-conference-side-event.md) | **`[ESTABLISHED]`** | Host a small event next to a major conference where your ICP already is, without paying for a booth. | All | `L2` | See playbook |
| **`PB-80`** | [Hosted Virtual Summit (Multi-Speaker, Category-Level)](./80-hosted-virtual-summit.md) | **`[ESTABLISHED]`** | Host a half-day or full-day virtual event with outside speakers, building a category audience and content library. | Mid-Market, Enterprise, PLG | `L2` | See playbook |
| **`PB-81`** | [Customer Conference / User Summit (Customers + Prospects)](./81-customer-conference-user-summit.md) | **`[ESTABLISHED]`** | A flagship in-person event where customers teach, prospects meet peers, and expansion and advocacy accelerate. | Mid-Market, Enterprise, PLG at scale | `L2` | See playbook |
| **`PB-82`** | [Hands-On Workshop / Bootcamp](./82-hands-on-workshop-bootcamp.md) | **`[ESTABLISHED]`** | Teach a practical skill in a live, hands-on session (often with a free tier or sandbox), producing activated users and warm accounts. | PLG, DevTools, Mid-Market | `L2` | See playbook |
| **`PB-83`** | [Launch Week (Daily Releases + Coordinated Distribution)](./83-launch-week-campaign.md) | **`[ESTABLISHED]`** | Bundle several releases into a week of daily announcements with coordinated content, community, and sales enablement. | PLG, DevTools, SaaS | `L2` | See playbook |
| **`PB-84`** | [Reverse Trial (Full Features, Then Downgrade to Free)](./84-reverse-trial.md) | **`[ESTABLISHED]`** | Give new signups the paid tier for a limited period, then downgrade to free, so users experience premium value before deciding. | PLG with freemium | `L3` | See playbook |
| **`PB-85`** | [Invite & Collaboration Viral Loop](./85-invite-and-collaboration-viral-loop.md) | **`[ESTABLISHED]`** | Design the product so sharing and inviting colleagues is part of getting value, turning users into acquisition. | PLG | `L3` | See playbook |
| **`PB-86`** | [Self-Serve Pricing Page & Quote Builder](./86-self-serve-pricing-and-quote-builder.md) | **`[ESTABLISHED]`** | Let buyers configure and see a price (or a price range) without a call, with an easy path to talk to sales for complex needs. | SMB, Mid-Market, PLG/PLS | `L2` | See playbook |
| **`PB-87`** | [Demo Request Form + Instant Scheduler](./87-demo-request-form-and-instant-scheduler.md) | **`[ESTABLISHED]`** | Shorten the demo form, qualify with enrichment instead of fields, and let qualified buyers book a time instantly. | SMB, Mid-Market, Enterprise | `L3` | See playbook |
| **`PB-88`** | [Sandbox / Test-Drive Environment with Sample Data](./88-sandbox-test-drive-environment.md) | **`[ESTABLISHED]`** | Give evaluators a pre-loaded environment to try real workflows without setup, with a path to a guided session. | PLG/PLS, Mid-Market, DevTools | `L3` | See playbook |
| **`PB-89`** | [Upgrade-Moment (Paywall) Experiments](./89-upgrade-moment-paywall-experiments.md) | **`[ESTABLISHED]`** | Test where, when, and how upgrade prompts appear at real limit moments, measuring upgrades and retention together. | PLG | `L3` | See playbook |
| **`PB-90`** | [Template Marketplace & User-Generated Content Loop](./90-template-marketplace-ugc-loop.md) | **`[ESTABLISHED]`** | Let users publish templates or workflows built in your product; each public template ranks in search and brings new users who copy it. | PLG | `L3` | See playbook |
| **`PB-91`** | [Agency & Consultant Referral Partner Program](./91-agency-and-consultant-referral-partners.md) | **`[ESTABLISHED]`** | Recruit agencies and consultants who advise your buyers, enable them, and reward referrals within clear rules. | SMB, Mid-Market, PLG | `L2` | See playbook |
| **`PB-92`** | [Cloud Marketplace Listing & Co-Sell](./92-cloud-marketplace-listing-and-co-sell.md) | **`[ESTABLISHED]`** | List on major cloud marketplaces so buyers can purchase through existing cloud agreements, and co-sell with cloud provider teams where eligible. | Enterprise, Mid-Market (cloud-native products) | `L2` | See playbook |
| **`PB-93`** | [B2B Affiliate Program](./93-b2b-affiliate-program.md) | **`[ESTABLISHED]`** | Pay content creators and publishers per qualified signup or paid customer, with fraud controls and clear disclosure. | PLG, SMB | `L3` | See playbook |
| **`PB-94`** | [Complementary Vendor Content Swap & Co-Hosted Webinar](./94-complementary-vendor-content-swap.md) | **`[ESTABLISHED]`** | Partner with a non-competing vendor who sells to the same ICP for a co-hosted webinar or content swap, sharing audiences fairly. | All | `L2` | See playbook |
| **`PB-95`** | [Customer Advisory Board (CAB)](./95-customer-advisory-board.md) | **`[ESTABLISHED]`** | A small group of strategic customers who advise on roadmap and market direction, strengthening retention, references, and positioning. | Enterprise, Mid-Market | `L2` | See playbook |
| **`PB-96`** | [Customer Education Academy & Certification](./96-customer-education-academy-and-certification.md) | **`[ESTABLISHED]`** | Teach users the job (not just the product) through courses and certificates, raising adoption, expansion, and career-driven advocacy. | PLG, Mid-Market, Enterprise | `L2` | See playbook |
| **`PB-97`** | [Renewal-Risk Save Play (Marketing-Assisted)](./97-renewal-risk-save-play.md) | **`[ESTABLISHED]`** | When health signals show renewal risk, support CS with value reviews, education, and executive outreach, never discounts by default. | All recurring-revenue | `L2` | See playbook |
| **`PB-98`** | [Win-Loss Interview Program → Messaging & Playbook Loop](./98-win-loss-interview-program.md) | **`[ESTABLISHED]`** | Interview recent buyers who chose you and who did not, and feed findings into messaging, assets, and playbook selection. | All | `L2` | See playbook |
| **`PB-99`** | [Shared Messaging Channels for Late-Stage Deals & Onboarding](./99-shared-slack-channels-for-late-stage-deals.md) | **`[ESTABLISHED]`** | Open shared channels (e.g., Slack Connect) with buyers in late-stage deals and new customers for fast answers and visible responsiveness. | Mid-Market, Enterprise, PLG/PLS | `L2` | See playbook |

---

## 6. Playbook Portfolio Sequencing by Company Stage

Do not deploy all 10 playbooks simultaneously. Agents and GTM leaders should stack playbooks sequentially according to capture maturity and monthly media capacity:

1. **Stage A — Capture & High-Intent Foundation (`$15K–$30K/mo`):** Deploy **`PB-05` (Search Intent Ladder)** + **`PB-03` (Competitor Displacement)** first to lock down existing in-market demand with sGTM/OCT verified cleanly.
2. **Stage B — Scalable Demand Creation & Mid-Funnel Engines (`$30K–$75K/mo`):** Layer **`PB-01` (YouTube 50% Video Waterfall)** and **`PB-02` (Interactive Tool Grader Blitz)**—or **`PB-04` (LinkedIn TLA → ABX Harvest)** + **`PB-06` (Live Teardown Workshop)** for ACVs `> $50K`—to build self-filling warm pools that supercharge RLSA and direct pipeline.
3. **Stage B+ — Re-Capture & Expansion (any budget):** Add **`PB-13` (Win-Back)**, **`PB-14` (Expansion)**, and **`PB-15` (Advocacy)** as soon as CRM data allows; they use relationships you already paid for. Add **`PB-12` (Page Recovery)** alongside Stage A capture. Enterprise teams run **`PB-23` (Tiered ABM)** as the orchestration layer and **`PB-24` (Deal Acceleration)** on open pipeline; **`PB-26` (Rented Communities)** can start at any stage.
4. **Stage C — Experimental Frontier Allocation (`$75K+/mo`, Strict 20% Sandbox):** Allocate up to 20% of spend across 1–2 **`[EXPERIMENTAL]`** playbooks (`PB-07`–`PB-11`, `PB-20`–`PB-22`, `PB-27`) at a time, enforcing strict 60–90 day validation gates before graduating any winner into the Core 80% portfolio.

---

## Related Playbooks & Templates

- **Core Agentic & Full-Stack Methodologies:** [07. Full-Stack Agentic Demand Systems](../03-core-methodologies/07-full-stack-agentic-demand-systems.md) · [08. Multi-Channel Paid Funnels & Orchestration](../03-core-methodologies/08-multi-channel-paid-funnels-and-orchestration.md) · [09. High-Traffic B2B Acquisition Engines](../03-core-methodologies/09-high-traffic-b2b-acquisition-engines.md) · [10. End-to-End Conversion Engineering](../03-core-methodologies/10-landing-pages-tracking-and-message-match.md)
- **Measurement & Experimentation:** [01. Hybrid Attribution Framework](../04-measurement-and-analytics/01-hybrid-attribution-framework.md) · [02. Incrementality Testing & MMM](../04-measurement-and-analytics/02-incrementality-and-mmm.md) · [04. Growth Experimentation & Compounding Loops](../04-measurement-and-analytics/04-experimentation-and-growth-loops.md)
- **SOPs & Operational Templates:** [SOP 02: Campaign Launch & QA](../05-sops/02-campaign-launch-and-qa-sop.md) · [SOP 06: Full-Funnel Google Ads & Multi-Channel Setup](../05-sops/06-full-funnel-google-multichannel-setup-sop.md) · [Template 04: Growth Experiment Brief & Master Log](../06-templates/04-experiment-brief-and-log.md) · [Template 08: Multi-Channel Funnel & LP Blueprint](../06-templates/08-multichannel-funnel-and-lp-blueprint.md)
- **GTM Motion Selection:** [05. Cross-Motion Selection & Hybrid Transition Matrix](../02-gtm-motions/05-motion-selection-matrix.md)
