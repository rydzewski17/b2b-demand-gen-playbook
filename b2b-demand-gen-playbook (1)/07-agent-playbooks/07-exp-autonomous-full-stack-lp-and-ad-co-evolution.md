# `[EXPERIMENTAL]` PB-07: Autonomous Full-Stack Ad + Landing Page + Design/Tone Co-Evolution Loop

> **Status:** `[EXPERIMENTAL]` — Frontier Agentic Playbook (Requires L3 Supervised Governance before L4 Promotion) | **Applies to:** Mid-Market Sales-Led, High-Velocity SMB & PLG (`$50K+/mo` multi-channel paid spend OR `60+` qualified demos / `300+` PQLs per month) | **Primary Owner:** Head of Demand Generation + GTM Engineering Lead | **Autonomy Tier:** `L3 Multi-Layer Supervised -> L4 Bounded Closed-Loop` | **Review Cadence:** Weekly (Variant Velocity, QA Telemetry & Bandit Allocation) / Monthly (SQO Reward Calibration & Graduation Review) | **Category:** AI-Native Experiments | **Entry Level:** Expert

---

## 1. Strategic Premise & Core Hypothesis

### Why Isolated Ad Optimization Hits a Structural Ceiling
Single-layer AI ad optimizers only touch headlines, bids, and placements while leaving the post-click landing page, offer friction, visual/color tokens, and post-submit email follow-up frozen. When a winning ad hook surfaces a sharper buyer pain point, routing that click to a static generic `/demo` page breaks information scent, caps conversion at 1.5–3.0%, and traps paid acquisition in marginal CAC decay (see [Full-Stack Agentic Demand Systems](../03-core-methodologies/07-full-stack-agentic-demand-systems.md)).

### Core Hypothesis
> **Hypothesis (`PB-07`):** Allowing an orchestrated multi-agent loop to mutate **paired full-stack micro-funnels** — treating `[Ad Hook + Visual/Color Token + LP Hero/Wireframe + CTA Offer + Follow-Up Email]` as a single atomic, versioned genome bounded by machine-enforced Brand/Design Token Contracts — outperforms isolated ad-only optimization by **2x–4x on Pipeline Yield per 1,000 ICP Sessions** (`Stage-2 SQO Pipeline $ / 1,000 ICP Sessions`).

### Why Paired Co-Evolution Compounds
1. **Unbroken Information Scent:** Every visual cue, lexical anchor, proof artifact, and offer promise flows uninterrupted from ad impression to LP hero to post-submit email opener.
2. **Offer-to-Intent Matching:** The agent can co-evolve the *commercial mechanism* (e.g., `"Book a 20-Min Live Walkthrough"` vs. `"Interactive 5-Step Product Sandbox"` vs. `"Instant Architecture & Cost Audit"`) alongside the ad framing instead of forcing cold or skeptical buyers through a single high-friction gate.
3. **True Revenue Reward Signal:** Variants are promoted or killed on **CRM Stage-2 SQO Pipeline Value** (with a fast-loop ICP-enriched proxy), eliminating the CPL-gaming failure mode where agents reward low-intent clickbait.

---

## 2. Closed-Loop Co-Evolution Architecture

```mermaid
flowchart TD
    subgraph S1["Stage 1: Continuous VoC & Friction Mining"]
        V1["Gong Call Objections &\nWin/Loss Transcripts"]
        V2["Self-Reported Attribution\n(Open-Text SRA Entries)"]
        V3["Google Search Terms &\nLP Scroll/Drop-Off Telemetry"]
        V4["VoC Synthesis Agent\n(Cluster Pain Angles &\nBottleneck Hypotheses)"]
    end

    subgraph S2["Stage 2: Paired Full-Stack Genome Synthesis"]
        G1["Token Contract & Claim Library\n(Immutable Brand, Hex, WCAG,\nApproved Claim IDs Only)"]
        G2["Co-Evolution Generator Agent\n(Drafts 3 Atomic Paired Variants:\nAd + Visual + LP + CTA + Email)"]
    end

    subgraph S3["Stage 3: Automated QA & HITL Gate"]
        Q1["Automated CI/CD QA Gate\n(WCAG >= 4.5:1 | LCP < 2.0s\nZero Banned Lexicon | Locked Slots)"]
        Q2["Synthetic sGTM / CAPI Canary\n(Click ID + bundle_id + CRM\n+ CAPI Match Quality >= 8.0)"]
        Q3{"HITL Approval Gate\n(L3: 5-Min PR/Slack Sign-Off)"}
        REJECT["Auto-Reject & Log\nViolation to Agent Memory"]
    end

    subgraph S4["Stage 4: Traffic Allocation & Experiment Engine"]
        T1["Fixed Control Holdout\n(20% Locked Baseline)"]
        T2["Bounded Thompson Sampling\n(80% Split Across Variants\nAfter Min Sample Floor)"]
    end

    subgraph S5["Stage 5: Hierarchical CRM Reward Loop"]
        R1["Fast Loop (Days 0-7, 25%)\nICP-Enriched Demo Booked\nor High-Intent PQL"]
        R2["Core Loop (Days 7-30, 55%)\nCRM Stage-2 SQO Pipeline\n(Expected ACV x Win Prior)"]
        R3["Truth Loop (Days 30-90, 20%)\nClosed-Won Calibration &\nSales DQ Penalty (>35% DQ)"]
    end

    subgraph S6["Stage 6: Promotion, Archival & Compounding"]
        P1{"Decision Engine\n(Posterior >= 90% & Lift >= +25%)"}
        WIN["Promote Winning Genome\nto Production Baseline"]
        KILL["Auto-Archive Losing Bundles\n& Write Negative Priors"]
        KG["Central Experiment\nKnowledge Graph"]
    end

    V1 --> V4
    V2 --> V4
    V3 --> V4
    V4 --> G2
    G1 --> G2
    G2 --> Q1
    Q1 -- "Pass" --> Q2
    Q1 -- "Fail" --> REJECT
    Q2 -- "Pass" --> Q3
    Q2 -- "Fail (Circuit Breaker)" --> REJECT
    Q3 -- "Approved" --> T1
    Q3 -- "Approved" --> T2
    Q3 -- "Revision Needed" --> G2
    T1 --> R1
    T2 --> R1
    R1 --> R2
    R2 --> R3
    R1 --> P1
    R2 --> P1
    R3 --> P1
    P1 -- "Winner" --> WIN
    P1 -- "Loser / Futile" --> KILL
    WIN --> KG
    KILL --> KG
    KG -. "Updated Priors for Next\nBi-Weekly Sprint" .-> V4
```

---

## 3. Executable Multi-Stage Playbook

### Stage 1: Continuous VoC & Funnel Bottleneck Mining (Automated Weekly)
- **Trigger:** Scheduled weekly cron (`Monday 06:00 UTC`) OR anomaly trigger when any top-10 campaign cluster drops `>= 20%` in Qualified LP CVR over 14 rolling days.
- **Data Ingestion:**
  1. Pull last 30 days of **Gong/Chorus** discovery call snippets tagged `competitor_mention`, `status_quo_pain`, `security_objection`, and `aha_moment`.
  2. Pull mandatory open-text **Self-Reported Attribution (SRA)** responses from closed-won and Stage-2 SQO records.
  3. Pull high-converting **Google Search Terms Reports** and **LP analytics** (scroll depth, field-level form abandonment, CTA click-to-submit drop-off).
- **Agent Output:** Ranked `hypothesis_queue.json` selecting the single highest-leverage funnel constraint (e.g., *High-intent Kubernetes FinOps cluster: strong 5.8% CTR, 86% ICP match, weak 2.1% LP CVR due to high form friction and generic headline*).

### Stage 2: Atomic Paired Variant Synthesis (`bundle_id` Genome)
Instead of mutating one isolated headline, the generator agent drafts **3 cohesive end-to-end variants** (`V1`, `V2`, `V3`) against the locked `Control`, referencing **only** verified `claim_id` records and pre-approved Brand/Design Tokens.

| Genome Locus | Control (Baseline) | Variant A: Mechanism & Proof | Variant B: Low-Friction Interactive | Variant C: Contrarian TCO Frame |
| :--- | :--- | :--- | :--- | :--- |
| **`bundle_id`** | `pb07_k8s_ctrl_v1` | `pb07_k8s_varA_v4` | `pb07_k8s_varB_v4` | `pb07_k8s_varC_v4` |
| **Ad Hook** | `"Kubernetes Cost Optimization Software"` | `"Cut Idle K8s Node Spend 38% in 14 Days (CLM-019)"` | `"Click Through a Live K8s Cost Waterfall — No Form"` | `"Why Rightsizing Scripts Still Waste 41% of EKS Spend"` |
| **Visual / Color Token** | Standard light slate (`#F8FAFC`) + blue CTA (`#2563EB`) | Dark infra theme (`#0B1220`) + high-contrast teal CTA (`#0D9488`, contrast `5.4:1`) | Light neutral (`#FFFFFF`) + annotated interactive UI frame + indigo CTA (`#4F46E5`) | Dark slate (`#111827`) + benchmark waste chart + amber-gold CTA (`#D97706`, dark text `#0F172A`) |
| **LP Hero & Wireframe** | Standard Z-pattern capture hero + 4-field demo form | Split 55/45 hero with exact AWS/EKS waterfall UI + verified FinTech quote (`CLM-019`) + 3-field enriched form | Interactive 5-step ungated sandbox above fold + inline `"Map to Your Cluster"` booking modal | Status-quo vs. New-Way TCO calculator table + migration timeline + 3-field form |
| **Primary CTA Offer** | `"Request a Demo"` | `"Book 20-Min EKS Cost Review"` | `"Launch 3-Min Interactive Sandbox"` | `"Get Custom EKS Waste Audit"` |
| **Follow-Up Email #1** | Generic `"Thanks for your interest"` | Echoes `CLM-019` case study + pre-built 3-point EKS review agenda | Delivers sandbox session recap + optional link to connect read-only IAM estimator | Sends personalized waste benchmark sheet + 2-slot AE calendar link |

### Stage 3: Automated Pre-Flight QA & Compliance Gate (Zero Manual QA Bottlenecks)
Every generated bundle runs through a headless CI/CD validation suite before entering the HITL review queue:
1. **Design & Accessibility Linter (Axe-core + Token Validator):** Verifies all hex codes belong to the approved palette, WCAG AA text contrast `>= 4.5:1` (`>= 7.0:1` for dense tables), headline length `<= 72` chars, zero stock photos, and zero unapproved UI mockups.
2. **Performance & Layout Gate (Lighthouse + Playwright):** Enforces `LCP < 2.0s` on simulated 4G mobile (`375x812`) and desktop (`1440x900`), `CLS < 0.1`, zero JS console errors, and exact lexical similarity (`>= 0.75` cosine/entity overlap) between Ad Hook and LP `<h1>`.
3. **Claim & Compliance Linter:** Rejects any numeric stat or customer logo lacking a valid `claim_id` in the Claim-Evidence Library; rejects any banned AI-slop phrase; verifies all locked slots (`form_schema_v3`, mandatory SRA field, Instant Scheduler, GDPR/CCPA consent bar) remain byte-identical.
4. **Synthetic sGTM / CAPI Canary Test:** Submits a flagged synthetic lead (`qa-canary+bundle_id@yourdomain.com`) with mock `gclid` / `li_fat_id` and asserts end-to-end propagation within 60 seconds into: (a) warehouse event log, (b) CRM lead record with `bundle_id` populated and AE routing suppressed, and (c) server-side CAPI/OCT payload queue with Event Match Quality `>= 8.0/10`.
5. **HITL Gate (L3 Mode):** Passed bundles generate a single PR/Slack approval card showing side-by-side ad + mobile/desktop LP screenshots + email preview + cited `claim_id` links. Demand Gen Lead approves with 1 click (`< 5 min` review).

### Stage 4: Traffic Allocation & Statistical Engine
- **Control Holdout Lock:** Permanently hold **20% of traffic** on the current `Control` genome to measure true sequential lift and guard against seasonal/auction drift.
- **Warm-Up Equal Split:** Split the remaining 80% evenly across `V1`, `V2`, `V3` until each arm clears the **Minimum Exploration Floor** (`>= 250` verified ICP sessions OR `>= $2,500` media spend per arm). Never allow Thompson Sampling to reallocate on 15 clicks.
- **Bounded Multi-Armed Bandit:** Post-warm-up, update allocation weights daily using **Beta-Binomial / Normal-Gamma Thompson Sampling** bounded by `min_arm_share = 10%` (until futility kill) and `max_arm_share = 55%` (until graduation), driven by the hierarchical reward function below.
- **Futility Early Kill:** Any arm trailing Control by `>= 35%` on ICP-Enriched Qualified Conversion Rate after clearing `>= 300` ICP sessions (with `> 85%` probability of inferiority) is auto-paused immediately.

### Stage 5: Hierarchical Downstream CRM Reward Function
To bridge B2B conversion latency without rewarding junk clicks:
- **Fast Loop (`Days 0–7`, 25% weight):** `Qualified_Declared_Intent` (`Enriched_ICP_Fit == True` AND (`Demo_Booked == True` OR `PQL_Activated == True`)). Explicitly **excludes** raw unenriched form fills and personal emails.
- **Core Loop (`Days 7–30`, 55% weight):** `Stage_2_SQO_Pipeline_Yield` = `(Stage_2_SQOs * Expected_Segment_ACV) / (ICP_Sessions / 1000)`. Fired back to Google OCI / LinkedIn CAPI / Meta CAPI via server-side Offline Conversion Import.
- **Truth Loop (`Days 30–90`, 20% weight + Penalty):** Closed-Won ARR calibration plus an automated **Sales Disqualification Penalty** (`-50%` reward multiplier on any bundle whose 14-day Sales DQ rate exceeds `35%`).

### Stage 6: Winner Promotion, Loser Archival & Knowledge Graph Compounding
- **Promotion Rule:** When a variant exceeds `Control` by `>= +25%` on Composite Pipeline Yield per 1,000 ICP Sessions with `>= 90%` Bayesian posterior probability AND `>= 12` Stage-2 SQOs (or `>= 40` Qualified Demos in high-velocity SMB/PLG) with DQ parity (`<= +5pp` vs. Control), promote it to the new production `Control`.
- **Archival & Memory Writeback:** Freeze losing `bundle_id` assets, redirect legacy ephemeral URLs cleanly to the winning genome, and write structured attributes (`pain_angle`, `color_theme`, `offer_type`, `visual_grammar`, `icp_segment`, `pipeline_yield_delta`) into the central Experiment Knowledge Graph so future synthesis cycles build on proven winners and never re-test failed hypotheses.

---

## 4. Machine-Readable YAML Agent Specification

```yaml
agent_playbook_spec:
  playbook_id: "PB-07"
  name: "Autonomous Full-Stack Ad + LP + Design/Tone Co-Evolution Loop"
  status: "experimental"
  version: "0.9.0"
  autonomy_level: "L3_supervised_to_L4_bounded"
  owner_roles:
    primary: "Head of Demand Generation"
    technical: "GTM Engineering Lead"
    governance: "Product Marketing & RevOps"

  triggers:
    - type: "schedule"
      cron: "0 6 * * 1" # Weekly Monday VoC mining & sprint check
    - type: "metric_anomaly"
      condition: "cluster_qualified_lp_cvr_14d < baseline_cvr * 0.80 AND cluster_icp_sessions_14d >= 300"

  inputs:
    voc_sources:
      - "warehouse.gong_call_snippets_30d"
      - "warehouse.crm_sra_open_text_sqo_90d"
      - "ads.google_search_terms_converting_30d"
      - "analytics.lp_scroll_and_form_dropoff_14d"
    immutable_contracts:
      brand_design_token_contract: "contracts/brand_design_tokens_v2.4.yaml"
      claim_evidence_library: "contracts/claim_evidence_library.json"
      locked_lp_slots:
        - "form_schema_v3"
        - "mandatory_sra_field"
        - "instant_scheduler_widget"
        - "privacy_consent_banner"

  mutation_genome:
    variants_per_sprint: 3
    atomic_bundle_loci:
      - "ad_hook_and_body"
      - "visual_and_color_token_preset"
      - "lp_hero_and_modular_wireframe"
      - "primary_cta_offer_mechanism"
      - "post_submit_email_sequence_touch_1"
    constraints:
      require_claim_id_for_all_stats: true
      allow_freeform_hex_generation: false
      allow_stock_photography: false
      min_ad_to_lp_semantic_match: 0.75

  qa_gates:
    accessibility:
      wcag_min_contrast_ratio: 4.5
      dense_table_contrast_ratio: 7.0
    performance:
      max_mobile_lcp_seconds: 2.0
      max_cls: 0.10
      zero_console_errors: true
    tracking_canary:
      synthetic_lead_email_pattern: "qa-canary+{bundle_id}@yourdomain.com"
      required_persisted_params: ["utm_source", "utm_campaign", "utm_content", "bundle_id", "gclid", "li_fat_id", "fbp"]
      min_capi_event_match_quality: 8.0
      max_end_to_end_latency_seconds: 60

  hitl_gates:
    l3_mode_required_for:
      - "new_sprint_bundle_deployment"
      - "net_new_cta_offer_type"
      - "winner_promotion_to_baseline"
    approval_sla_hours: 24
    l4_auto_deploy_allowed_only_after: "graduation_criteria_met"

  traffic_allocation:
    control_holdout_share: 0.20
    algorithm: "bounded_thompson_sampling"
    min_exploration_icp_sessions_per_arm: 250
    min_exploration_spend_usd_per_arm: 2500
    min_arm_share_post_warmup: 0.10
    max_arm_share_pre_graduation: 0.55
    futility_kill_rule:
      min_icp_sessions: 300
      max_trailing_delta_vs_control: -0.35
      min_inferiority_posterior: 0.85

  reward_function:
    primary_north_star: "stage2_sqo_pipeline_usd_per_1000_icp_sessions"
    weights:
      fast_loop_icp_qualified_demo_or_pql_d0_d7: 0.25
      core_loop_stage2_sqo_expected_acv_d7_d30: 0.55
      truth_loop_closed_won_calibration_d30_d90: 0.20
    penalties:
      sales_dq_rate_threshold: 0.35
      sales_dq_reward_multiplier: 0.50

  circuit_breakers:
    - id: "CB-01-TRACKING-BREAK"
      trigger: "synthetic_canary_consecutive_failures >= 2 OR capi_emq_drop_pct > 15"
      action: "pause_affected_ad_groups_immediately AND page_revops_p1"
    - id: "CB-02-CVR-CLIFF"
      trigger: "variant_cvr_6h < control_cvr * 0.45 AND variant_sessions_6h >= 80"
      action: "route_100pct_variant_traffic_to_control AND alert_demand_lead"
    - id: "CB-03-SPEND-RUNAWAY"
      trigger: "experimental_pool_spend_pct_of_channel > 0.30"
      action: "hard_cap_experimental_campaigns AND freeze_new_sprints"
    - id: "CB-04-DQ-SPIKE"
      trigger: "variant_sales_dq_rate_14d > 0.45 AND variant_demos_14d >= 10"
      action: "auto_kill_variant AND flag_hook_as_clickbait_in_knowledge_graph"

  outputs:
    - "cms.modular_lp_variants"
    - "ads.paired_campaign_bundles"
    - "map.bundle_matched_email_touch1"
    - "warehouse.experiment_knowledge_graph"
    - "slack.weekly_coevolution_readout"
```

---

## 5. Graduation Criteria (`[EXPERIMENTAL]` -> `[PROVEN]`)

`PB-07` remains gated in `[EXPERIMENTAL]` (L3 HITL mode, `<= 30%` channel budget cap) until **all six criteria** pass across at least **3 consecutive co-evolution sprints (90+ days)**:

| Dimension | Graduation Threshold | Verification Method |
| :--- | :--- | :--- |
| **Pipeline Yield Lift** | `>= +40%` lift in **Stage-2 SQO Pipeline per 1,000 ICP Sessions** vs. isolated ad-only optimization control (moving toward 2x–4x ceiling over 3+ iterations) | Sequential holdout comparison (`Control` vs. `Co-Evolved Winner`) at `>= 90%` Bayesian posterior probability (`p < 0.05` frequentist check) |
| **Statistical Volume** | `>= 30` Stage-2 SQOs (Mid-Market) OR `>= 150` Qualified PQLs (PLG/SMB) observed across experimental arms | Warehouse CRM attribution audit (`bundle_id` verified) |
| **Sales Quality Parity** | Sales Disqualification Rate on winning genomes within `<= +5pp` of historical baseline; Demo-to-Stage-2 SQL rate `>= 40%` | CRM Sales DQ Reason & Pipeline Council review |
| **QA & Tracking Integrity** | `>= 98%` hourly synthetic canary pass rate; `100%` `bundle_id` + click-ID persistence; zero undetected tracking outages >2 hours | Automated Layer-5 telemetry logs |
| **Brand & Compliance Safety** | **Zero** unapproved numeric claims, zero customer takedown requests, zero WCAG contrast regressions, zero locked-slot mutations | CI/CD linter logs + quarterly PMM/Brand audit |
| **Operational Efficiency** | End-to-end hypothesis-to-live-paired-bundle cycle time `<= 72 hours` (down from 14–28 days manual baseline) | Sprint timestamp telemetry |

---

## 6. Guardrails & Hard Circuit Breakers

1. **Exploration Budget Ceiling (`<= 30%`):** Experimental co-evolution arms may never exceed 30% of any channel's monthly media budget until graduation.
2. **Locked Conversion Skeleton:** Agents may mutate hero copy, proof cards, visual color presets, and pre-approved offer blocks, but are **cryptographically/schema blocked** from editing form validation, removing mandatory SRA, disabling Instant Scheduler routing, or bypassing GDPR/CCPA consent bars.
3. **Immutable Claim Grounding:** Every quantitative claim and customer reference must map to a valid `claim_id` in the Claim-Evidence Library. Free-text numeric claim generation triggers an automatic CI rejection.
4. **Hourly Synthetic Tracking Circuit Breaker:** Two consecutive synthetic canary failures or a `> 15%` CAPI Event Match Quality drop auto-pauses experimental ad groups before algorithmic bidding learns corrupted conversion data.
5. **Sample-Ratio Mismatch (SRM) Auto-Halt:** If observed traffic split deviates from configured allocation by `> 5%` (`chi-square p < 0.001`) after 500 sessions, halt the experiment immediately to fix edge-router/caching bias before evaluating winners.

---

## 7. Failure Modes & Mitigations

| Failure Mode | Symptom | Root Cause | Concrete Mitigation |
| :--- | :--- | :--- | :--- |
| **1. Premature Bandit Thrashing on B2B Latency** | Bandit flips 80% of traffic to Variant B on Day 3, then Variant B yields zero SQOs on Day 21. | Reward function over-weighted short-term CTR/raw form fills before Stage-2 SQO latency matured. | Enforce hard `250 ICP session` equal-split warm-up floor; bind fast loop strictly to **ICP-Enriched Demo Booked / PQL**; weight Stage-2 SQO at 55%. |
| **2. "Beige Convergence" (Visual & Tone Homogenization)** | Across 4 cycles, all 3 variants collapse into nearly identical corporate wording and muted layouts. | LLM generation temperature too low or insufficient structural diversity constraints across the 3 variants. | Require explicit **orthogonal mutation axes** per sprint (`Variant A = Mechanism Proof`, `Variant B = Interactive Offer`, `Variant C = Contrarian Frame`) and measure inter-variant lexical distance (`< 0.65` similarity). |
| **3. Multi-Variable Attribution Confounding** | Team knows Variant B won by +65% but cannot explain *whether* the offer swap or the dark UI caused the lift. | Co-evolving 5 loci simultaneously trades single-variable explainability for velocity. | Tag every variant's structured metadata in the Knowledge Graph; run quarterly **ablation follow-ups** isolating the top winning offer or visual token when scaling to other channels. |
| **4. Post-Submit Email Scent Drift** | Buyer clicks a specific `"EKS Waste Audit"` bundle, completes the form, and receives a generic HubSpot autoresponder. | MAP email triggers weren't bound to `bundle_id` hidden field. | Make `bundle_id` -> MAP dynamic email verification a mandatory assertion inside Stage 3's Synthetic Canary test. |
| **5. Clickbait Offer Gaming** | `"Free Audit"` variant triples form fills, passes fast-loop checks, then triggers 65% Sales DQ from non-buyers. | Offer attracted freebie seekers outside real buying committee. | Enforce **Enriched ICP Fit + Title Seniority** gate on Fast Loop reward and trigger `CB-04-DQ-SPIKE` auto-kill if 14-day Sales DQ exceeds 45%. |
| **6. Edge Caching & Cookie Split Contamination** | Returning buyers see Variant A on Monday and Variant C on Wednesday, confusing evaluation and polluting cohort math. | Stateless per-request variant routing without sticky first-party assignment. | Enforce deterministic **sticky assignment** keyed to first-party `anon_id` / account domain cookie (`30-day TTL`) at the CDN edge worker. |

---

## Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nNot applicable"]
    L2["Level 2: Advanced\nSupervised variant drafts"]
    L3["Level 3: Expert\nBounded bandit allocation"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Not applicable at Basic; run SOP 04 creative testing. | n/a | Creative testing and token contracts exist. |
| **2. Advanced** | Agent drafts ad + page variant bundles within brand tokens; humans approve; small sandbox. | Brand token contract; synthetic QA. | Variants beat control on SQO-weighted metrics. |
| **3. Expert** | Bounded multi-armed bandit allocation across pre-approved bundles with hard circuit breakers. | High volume; L4 approval. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

---

## 8. Related Playbooks & Templates

- [Full-Stack Agentic Demand Systems](../03-core-methodologies/07-full-stack-agentic-demand-systems.md) — Core 8-layer architecture, Brand/Design Token Contracts, and L1–L4 autonomy matrix.
- [End-to-End Conversion Engineering: Landing Pages, Design/Tone & Tracking](../03-core-methodologies/10-landing-pages-tracking-and-message-match.md) — Scent continuity, modular wireframes, color psychology, and sGTM/CAPI/OCT implementation.
- [Growth Experimentation & Compounding Loops](../04-measurement-and-analytics/04-experimentation-and-growth-loops.md) — B2B MDE math, sequential testing discipline, and compounding knowledge loops.
- [Paid Creative Testing SOP](../05-sops/04-paid-creative-testing-sop.md) — Bi-weekly creative testing cadence and fatigue kill/scale rules.
- [Full-Stack Multi-Channel Funnel, Landing Page & Tracking Blueprint](../06-templates/08-multichannel-funnel-and-lp-blueprint.md) — Copyable implementation blueprint for modular LPs and server-side tracking.
- [Growth Experiment Brief & Master Log](../06-templates/04-experiment-brief-and-log.md) — Pre-registration template for tracking every `PB-07` sprint.
- [PB-08: AI Search (GEO/LLM Referral) -> Dedicated Proof Retargeting & Capture Flywheel](./08-exp-ai-search-geo-to-paid-capture-flywheel.md) — Pairs high-intent LLM referral capture with dynamic LP modules.
- [PB-09: AI-Generated Micro-Vertical Programmatic Funnels](./09-exp-micro-vertical-programmatic-abx-pods.md) — Applies atomic paired micro-funnel generation across isolated ICP vertical pods.
