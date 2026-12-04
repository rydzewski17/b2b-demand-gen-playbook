# `[EXPERIMENTAL]` PB-08: AI Search (GEO/LLM Referral) -> Dedicated Proof Retargeting & Capture Flywheel

> **Status:** `[EXPERIMENTAL]` — Frontier Agentic Playbook (High-Velocity Emerging Channel) | **Applies to:** All B2B SaaS, Infrastructure, DevTools & Category Challengers with Active Buyer Evaluation in AI Answer Engines | **Primary Owner:** Head of Demand Generation + Content/GEO Lead + RevOps | **Autonomy Tier:** `L2–L3 Supervised Orchestration` | **Review Cadence:** Bi-Weekly (Citation Share, sGTM Detection & Pool Fill) / Monthly (SRA Triangulation & Retargeting Holdout Lift) | **Category:** AI-Native Experiments | **Entry Level:** Advanced

---

## 1. Strategic Premise & Core Hypothesis

### Why AI Search Traffic Behaves Fundamentally Differently from Traditional SEO
Traditional informational blog SEO captures top-of-funnel readers asking broad definitional questions (*"what is zero trust?"*) who bounce at 80%+ and convert to demos below 0.3%. By contrast, B2B buyers querying **ChatGPT, Perplexity, Claude, Gemini, and Google AI Overviews** compress weeks of vendor discovery into multi-constraint prompts:
> *"Compare the top 4 SOC 2 automation platforms for a 200-person FinTech running multi-account AWS and Jira. Exclude legacy GRC suites over $60K/yr and summarize deployment time."*

When an LLM cites your brand and the buyer clicks through (or directly navigates to your `/compare` or `/pricing` page seconds later), **the buyer has already completed category education and shortlisted 2–4 vendors**. Treating them like cold blog traffic—dropping them onto a generic homepage with no dedicated proof retargeting—wastes the highest-intent organic cohort emerging in B2B.

### Core Hypothesis
> **Hypothesis (`PB-08`):** Buyers arriving via ChatGPT, Perplexity, Claude, Gemini, and Google AI Overviews carry **2x–3x higher commercial intent** than traditional blog SEO visitors. Isolating both explicit and dark-referral AI Search arrivals via **sGTM referrer + deep-URL heuristics**, serving a **dynamic high-trust proof/sandbox LP callout**, and syncing them into a dedicated **`AI_Search_Engaged_30d` multi-channel retargeting + RLSA capture flywheel** unlocks an underpriced, high-velocity pipeline channel with 30–50% shorter sales cycles.

---

## 2. End-to-End GEO-to-Paid Capture Architecture

```mermaid
flowchart LR
    subgraph S1["Stage 1: Citation Engineering (GEO)"]
        C1["Entity-Rich Data Hubs &\nStructured Comparison Matrices\n(JSON-LD + Pricing + Specs)"]
        C2["3rd-Party Corroboration\n(G2, Docs, GitHub, Benchmarks)"]
        C3["AI Answer Engines\n(ChatGPT, Perplexity, Claude,\nGemini, Google AI Overviews)"]
    end

    subgraph S2["Stage 2: sGTM Detection & Classification"]
        D1["Explicit LLM Referrer Match\n(chatgpt.com, perplexity.ai,\nclaude.ai, gemini.google.com)"]
        D2["Dark-LLM Direct Deep-URL\nHeuristic (No Referrer + First\nVisit to /compare or /pricing)"]
        D3["sGTM Cohort Tagger\n(llm_confirmed vs llm_inferred\n+ 30d First-Party Cookie)"]
    end

    subgraph S3["Stage 3: Dynamic LP & Pool Sync"]
        LP["Dynamic LP Proof Module\n(Skip 101 Education -> Surface\nInteractive Sandbox + Benchmarks)"]
        POOL["AI_Search_Engaged_30d\nUnified First-Party Pool\n(Warehouse + Reverse-ETL)"]
    end

    subgraph S4["Stage 4: Multi-Channel Proof & RLSA Capture"]
        LI["LinkedIn Proof Retargeting\n(Switcher Case Studies & TLA\nCap: 3-4 imp/wk)"]
        YT["YouTube & Meta Proof\n(60s Architecture Teardowns\n& Interactive Tour CTA)"]
        RLSA["Google Search RLSA Boost\n(+40% to +65% Bid Modifier\non Brand, Competitor & BOFU)"]
    end

    subgraph S5["Stage 5: SRA Verification & Lift Readout"]
        SRA["Mandatory SRA Classifier\n(Found via ChatGPT / Perplexity\n/ Claude / AI Search)"]
        HOLD["20% Retargeting Holdout\nvs 80% Treatment Arm"]
        SQO["Stage-2 SQO Lift &\nSales Velocity Readout"]
    end

    C1 --> C3
    C2 --> C3
    C3 --> D1
    C3 --> D2
    D1 --> D3
    D2 --> D3
    D3 --> LP
    D3 --> POOL
    LP --> SRA
    POOL --> HOLD
    HOLD -- "80% Treatment" --> LI
    HOLD -- "80% Treatment" --> YT
    HOLD -- "80% Treatment" --> RLSA
    HOLD -- "20% Control" --> SQO
    LI --> SRA
    YT --> SRA
    RLSA --> SRA
    SRA --> SQO
    SQO -. "Weekly Citation Gap &\nHigh-SQO Prompt Feedback" .-> C1
```

---

## 3. Executable Multi-Stage Playbook

### Stage 1: Citation-Engineered Data Hubs & Structured Comparison Matrices
AI answer engines retrieve and synthesize structured, verifiable facts rather than fluffy brand narratives (see [Content Engines, Executive Brand & GEO/AEO](../03-core-methodologies/03-content-engines-and-exec-brand.md)).
- **Weekly Prompt Probe Agent:** Runs a standardized set of **50 commercial buyer shortlist prompts** across ChatGPT, Perplexity, Claude, and Gemini (`"best [category] for [ICP constraint]"`, `"[Competitor A] vs [Competitor B] for [stack]"`, `"[Your Brand] pricing and limitations"`). Logs Share of Citation, sentiment accuracy, and exact cited URLs.
- **Citation-Ready Asset Architecture:** Maintain canonical, crawler-accessible pages (`robots.txt` explicitly allows `OAI-SearchBot`, `PerplexityBot`, `Claude-SearchBot`, `Google-Extended` on public commercial hubs):
  1. `/compare/[competitor]` — Objective architectural comparison tables using clean HTML `<table>` markup, concrete factual specs, transparent trade-offs, and verified switcher quotes.
  2. `/benchmarks/[annual-dataset]` — Original first-party telemetry datasets with clear methodology and JSON-LD `Dataset` schema.
  3. `/pricing` & `/integrations/[stack]` — Explicit integration depth, deployment timelines, and compliance attestations (`SOC 2 Type II`, `HIPAA`, `ISO 27001`) marked up with `SoftwareApplication` + `FAQPage` JSON-LD.
- **Fact-Drift Alerting:** If an LLM cites outdated pricing or a deprecated feature limitation, the GEO agent flags the exact third-party source (stale G2 review, old docs page, Reddit thread) and opens a remediation ticket.

### Stage 2: sGTM Referrer & Dark-LLM Deep-URL Detection
A major measurement trap in AI search is that **40–60% of LLM-driven visits arrive with stripped HTTP referrers** (from mobile apps, desktop Claude/ChatGPT clients, or copy-pasted URLs). Capture both confirmed and inferred cohorts cleanly inside Server-Side Google Tag Manager (`sGTM`):

| Cohort Tier | Detection Logic (sGTM Server Container) | Confidence | Downstream Activation |
| :--- | :--- | :---: | :--- |
| **`llm_referral_confirmed`** | `document.referrer` matches `/(chatgpt\.com\|chat\.openai\.com\|perplexity\.ai\|claude\.ai\|gemini\.google\.com\|copilot\.microsoft\.com\|you\.com\|phind\.com)/i` OR `utm_source` in `["chatgpt.com", "perplexity"]` | **High (99%)** | Immediate Dynamic LP Proof Callout + `AI_Search_Engaged_30d` pool + RLSA `+50%` boost. |
| **`llm_referral_inferred`** | `referrer == ""` (direct) AND `is_first_visit == true` (no prior `_ga` / first-party `anon_id`) AND landing path matches `/compare/*`, `/vs/*`, `/integrations/*`, `/benchmarks/*`, or `/pricing` AND (`dwell_time >= 45s` OR `scroll_depth >= 50%`) AND NOT known internal/bot IP | **Medium-High (75–85%)** | Sync to `AI_Search_Engaged_30d` retargeting pool + RLSA `+35%` boost (logged separately from confirmed tier for clean attribution). |
| **`ai_overview_organic`** | `referrer` contains `google.com` + URL contains Chrome text-fragment hash (`#:~:text=`) on deep commercial/comparison URLs | **Medium (70–80%)** | Tag as `google_aio_fragment` and include in `AI_Search_Engaged_30d` if commercial page engaged. |

### Stage 3: Dynamic LP Proof/Sandbox Callout & `AI_Search_Engaged_30d` Pool
- **Subtle, High-Trust Dynamic LP Module (Never Creepy):**
  - **NEVER** display *"Welcome from ChatGPT!"* — buyers find overt referrer callouts gimmicky and invasive.
  - Instead, for `llm_referral_confirmed` arrivals on product or comparison pages, dynamically elevate a **Verification & Architecture Bar** above the fold: *"Verifying [Brand] for your shortlist? Explore our 3-minute interactive sandbox, independent G2 switcher benchmarks, or live architecture specs."*
  - Skip elementary "What is [Category]?" intro blocks and surface **Deployment Timeline, Native Integrations, Security Attestations, and Instant AE Calendar** immediately.
- **First-Party Pool Synchronization (`AI_Search_Engaged_30d`):**
  - sGTM writes `ai_search_cohort` (`confirmed` / `inferred` / `aio`) and timestamp to a 30-day first-party HTTP-only cookie and streams events to the warehouse.
  - Reverse-ETL + sGTM CAPI syncs eligible non-customer visitors (excluding existing customers, open opps, and DQ accounts) into platform audiences:
    - Google Ads: `AI_Search_Engaged_30d` (for YouTube + RLSA)
    - LinkedIn Campaign Manager: `AI_Search_Engaged_30d` (layered with **ICP Company Size + Seniority/Title filter** so retargeting never wastes budget on students or non-ICP readers)
    - Meta Ads: `AI_Search_Engaged_30d` (strictly capped low-CPM proof reinforcement)
- **Mandatory 20% Holdout Split:** Deterministic hash on `anon_id` assigns **80%** of `AI_Search_Engaged_30d` to active retargeting/RLSA and holds **20%** in a clean un-retargeted control group to measure true incremental SQO lift.

### Stage 4: Multi-Channel Proof Retargeting & RLSA Capture Boost
AI search buyers routinely validate LLM recommendations 24–72 hours later by searching your brand name, `[Brand] pricing`, `[Brand] vs [Competitor]`, or asking peers in Slack.
1. **LinkedIn Proof Retargeting (`Days 1–30`, Cap `3–4 imp/wk`):** Serve **zero-click peer validation** — Thought Leader Ads from your CTO/VP Eng showing real architecture trade-offs, verified switcher case study cards, and interactive sandbox promos.
2. **YouTube & Meta Proof Surround Sound (`Days 1–21`, Cap `3–5 imp/wk`):** 60-second unscripted product walkthroughs demonstrating the exact workflow capabilities LLMs summarize in text (visual proof closes the trust gap left by text-only AI summaries).
3. **Google Search RLSA Bid Boost (`+40% to +65%`):** Apply an aggressive positive bid modifier on **Competitor, Category BOFU, and Brand Defense** Search campaigns exclusively for members of `AI_Search_Engaged_30d`. Because these buyers are already mid-shortlist, paying 50% more for Position 1 on their validation search delivers dramatically lower CP-SQO than cold Search clicks.

### Stage 5: SRA Verification & SQO Lift Readout
- **Automated SRA Classification:** Run an LLM/regex classifier nightly on the mandatory open-text `"How did you hear about us?"` CRM field, tagging matches (`ChatGPT`, `OpenAI`, `Perplexity`, `Claude`, `Gemini`, `AI search`, `asked AI`) into a standardized `sra_channel = "AI_Search_GEO"` dimension.
- **Triangulated Readout (Monthly):** Compare three cohorts side by side:
  1. `Confirmed + Inferred sGTM AI Search` (Treatment 80% vs. Holdout 20%)
  2. `SRA = AI_Search_GEO` (captures dark-funnel desktop/mobile LLM research that never clicked an inline citation link)
  3. `Organic Blog SEO Baseline` (benchmark control for Demo CVR, Demo-to-SQO %, Sales Cycle Days, and Average ACV)
- **Closed-Loop GEO Prioritization:** Feed the exact landing pages and comparison queries that produced `AI_Search_GEO` Stage-2 SQOs back into Stage 1 so Content/GEO expands high-converting comparison hubs instead of chasing vanity informational mentions.

---

## 4. Machine-Readable YAML Agent Specification

```yaml
agent_playbook_spec:
  playbook_id: "PB-08"
  name: "AI Search (GEO/LLM Referral) -> Dedicated Proof Retargeting & Capture Flywheel"
  status: "experimental"
  version: "0.9.0"
  autonomy_level: "L2_to_L3_supervised_orchestration"
  owner_roles:
    primary: "Head of Demand Generation"
    content_geo: "Content & GEO Lead"
    measurement: "RevOps & Analytics Lead"

  triggers:
    - type: "realtime_event"
      source: "sgtm.page_view"
      condition: "llm_referrer_match == true OR dark_llm_deep_url_heuristic == true"
    - type: "schedule"
      cron: "0 7 * * 2" # Weekly Tuesday 50-prompt LLM citation probe
    - type: "schedule"
      cron: "0 2 * * *" # Nightly SRA classification & holdout readout refresh

  detection_rules:
    confirmed_referrers_regex: "(chatgpt\\.com|chat\\.openai\\.com|perplexity\\.ai|claude\\.ai|gemini\\.google\\.com|copilot\\.microsoft\\.com|you\\.com|phind\\.com)"
    confirmed_utm_sources: ["chatgpt.com", "perplexity", "claude", "gemini"]
    dark_llm_inferred_rule:
      referrer_is_empty: true
      is_first_session: true
      url_path_prefixes: ["/compare/", "/vs/", "/integrations/", "/benchmarks/", "/pricing"]
      min_dwell_seconds: 45
      min_scroll_depth_pct: 50
      exclude_known_bots_and_internal_ips: true
    ai_overview_fragment_rule:
      referrer_contains: "google."
      url_contains_text_fragment: "#:~:text="

  dynamic_lp_activation:
    apply_to_cohorts: ["llm_referral_confirmed"]
    personalization_mode: "subtle_proof_elevation"
    forbid_explicit_referrer_greeting: true # Never say "Welcome from ChatGPT"
    injected_slot: "shortlist_verification_bar_v1"
    elevated_ctas: ["interactive_3min_sandbox", "architecture_spec_sheet", "instant_ae_booking"]
    crawler_consistency_policy: "strict_no_cloaking"

  audience_sync:
    pool_name: "AI_Search_Engaged_30d"
    membership_ttl_days: 30
    holdout_experiment:
      enabled: true
      control_holdout_pct: 0.20
      assignment_key: "first_party_anon_id"
    global_exclusions:
      - "crm.existing_customers"
      - "crm.open_opportunities_stage1_plus"
      - "crm.disqualified_anti_icp_90d"
    destinations:
      google_ads:
        min_active_users_for_rlsa: 1000
        rlsa_bid_modifier_confirmed: 1.50
        rlsa_bid_modifier_inferred: 1.35
        youtube_weekly_freq_cap: 4
      linkedin_ads:
        min_matched_members: 300
        mandatory_overlay: "icp_company_size_and_seniority_filter"
        weekly_freq_cap: 4
      meta_ads:
        min_matched_users: 500
        weekly_freq_cap: 5

  sra_verification:
    crm_field: "how_did_you_hear_about_us_raw"
    classifier_keywords: ["chatgpt", "openai", "perplexity", "claude", "gemini", "ai search", "llm", "copilot", "ai overview"]
    standardized_output_value: "AI_Search_GEO"

  circuit_breakers:
    - id: "CB-01-THIN-POOL-FALLBACK"
      trigger: "linkedin_pool_size < 300 OR google_rlsa_pool_size < 1000"
      action: "merge_into_warm_high_intent_compare_pool_temporarily AND notify_paid_lead"
    - id: "CB-02-DARK-LLM-FALSE-POSITIVE"
      trigger: "inferred_cohort_demo_cvr < organic_blog_baseline_cvr * 1.15 AFTER 300_sessions"
      action: "tighten_inferred_heuristic_to_compare_and_pricing_only AND exclude_from_rlsa_boost"
    - id: "CB-03-CITATION-HALLUCINATION"
      trigger: "weekly_prompt_probe_factual_accuracy < 0.85"
      action: "open_p2_geo_remediation_ticket AND log_stale_third_party_sources"
    - id: "CB-04-FREQ-FATIGUE"
      trigger: "retargeting_7d_frequency > 5.0 OR hide_spam_rate > 0.015"
      action: "throttle_daily_budget_by_50pct AND rotate_proof_creative"
```

---

## 5. Graduation Criteria (`[EXPERIMENTAL]` -> `[PROVEN]`)

`PB-08` graduates from `[EXPERIMENTAL]` to `[PROVEN]` evergreen channel status when **all five criteria** are met over a 60–90 day evaluation window:

| Dimension | Graduation Threshold | Verification Method |
| :--- | :--- | :--- |
| **Intent Superiority vs. Blog SEO** | Confirmed AI Search cohort demonstrates `>= 2.0x` Qualified Demo CVR and `>= 1.8x` Stage-2 SQO rate vs. traditional organic blog baseline | Warehouse cohort comparison (`>= 500` confirmed + inferred sessions OR `>= 20` AI-influenced SQOs) |
| **Incremental Retargeting + RLSA Lift** | `80% Treatment` arm beats `20% Holdout` arm by `>= +25%` on 30-day Qualified Demo / Stage-2 SQO conversion rate | Clean first-party `anon_id` holdout readout |
| **SRA Triangulation Signal** | `AI_Search_GEO` accounts for `>= 5%` of total monthly Declared Intent demos (or shows `>= +20%` QoQ growth in SRA volume) | Nightly CRM SRA classifier dashboard |
| **Unit Economics & Payback** | Blended CP-SQO for `AI_Search_Engaged_30d` retargeting + RLSA is `<= 0.85x` overall Paid Capture CP-SQO target | Warehouse pipeline cost model |
| **Pool Liquidity & Compliance** | LinkedIn (`>= 300` ICP-filtered members) and Google RLSA (`>= 1,000` cookies) maintain active delivery without violating privacy/consent or frequency caps | Ad platform API health telemetry |

---

## 6. Guardrails & Hard Circuit Breakers

1. **Zero Cloaking Invariant:** Dynamic LP modules may only add contextual proof/sandbox entry points for human visitors; core pricing, product claims, and structured tables served to AI crawlers (`OAI-SearchBot`, `PerplexityBot`, `Claude-SearchBot`) must remain 100% honest and identical to human-visible facts.
2. **Mandatory ICP Overlay on Social Retargeting:** Because students, journalists, and non-ICP researchers also click LLM citations, LinkedIn retargeting on `AI_Search_Engaged_30d` must **always** apply firmographic/seniority filtering (`Company Size >= ICP Floor` + `Buying Committee Titles`) so budget never leaks to unbuyable traffic.
3. **Thin-Audience Graceful Fallback (`CB-01`):** If `AI_Search_Engaged_30d` falls below platform serving thresholds (`< 300` on LinkedIn or `< 1,000` on Google RLSA), automatically nest it into the broader `High_Intent_Compare_Pricing_30d` pool with a dedicated UTM/reporting tag rather than pausing delivery or turning on Audience Expansion.
4. **Strict Anti-Creepiness Rule:** Never surface raw referrer names (*"Hey ChatGPT user!"*) in LP banners, popups, or ad copy.
5. **Global Customer & Open-Opp Suppression:** Sync CRM customer and active opportunity exclusions every 6 hours so existing customers checking your docs via Perplexity do not trigger acquisition ads.

---

## 7. Failure Modes & Mitigations

| Failure Mode | Symptom | Root Cause | Concrete Mitigation |
| :--- | :--- | :--- | :--- |
| **1. Dark-LLM Referrer Stripping Blindness** | SRA reports 18 demos/mo saying *"Found you on ChatGPT"*, while GA4 shows only 12 visits from `chatgpt.com`. | Mobile/desktop LLM apps strip HTTP referrers or users type the domain manually after reading an AI answer. | Combine explicit sGTM referrer matching with the `llm_referral_inferred` deep-URL heuristic AND mandatory open-text SRA triangulation. |
| **2. False-Positive Deep-URL Pollution** | `llm_referral_inferred` converts no better than average direct traffic, inflating retargeting spend. | Internal Slack shares, partner links without UTMs, or email dark-direct clicks land on `/pricing` or `/compare`. | Track `confirmed` and `inferred` as separate sub-cohorts; require `is_first_session == true` + `>= 45s` dwell + enforce `CB-02` auto-tightening if CVR falls below `1.15x` baseline. |
| **3. Thin Retargeting Pool Starvation** | LinkedIn and Google RLSA campaigns sit at `$0` spend for 3 weeks. | Early-stage AI referral volume (`150–400` visits/mo) sits below LinkedIn's 300-member match minimum or Google's 1,000-user RLSA minimum. | Activate `CB-01` fallback: nest `AI_Search_Engaged_30d` inside a unified `High_Intent_Shortlist_30d` pool until monthly confirmed+inferred volume exceeds 1,200 sessions. |
| **4. LLM Citation Hallucination of Outdated Pricing/Specs** | Buyers arrive via Perplexity expecting a discontinued free tier or wrong integration, causing high bounce or frustrated AE calls. | LLMs retrieve stale third-party review summaries or outdated blog posts with higher crawl weight than your pricing page. | Run weekly 50-prompt factual accuracy probes (`CB-03`), publish clean canonical `/pricing` and `/specs` JSON-LD tables, and proactively update G2/Capterra/Docs profiles. |
| **5. Chasing Informational GEO Vanity Mentions** | Brand share-of-citation rises 40%, but zero incremental demos or SQOs materialize. | Content team optimized glossary definitions (*"what is ETL?"*) instead of commercial shortlist prompts (*"best ETL for Snowflake HIPAA"*). | Restrict Stage 1 prompt panel to **commercial evaluation, comparison, and technical constraint prompts** tied directly to Stage-2 SQO feedback. |
| **6. Creepy Personalization Backlash** | Buyers screenshot *"Saw you came from Claude!"* banner and mock it on LinkedIn/X. | Over-literal dynamic copy injection. | Enforce `forbid_explicit_referrer_greeting: true` in the YAML spec; elevate neutral, high-trust proof (sandbox, benchmarks, architecture specs) instead. |

---

## Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nDetect AI referrals"]
    L2["Level 2: Advanced\nShortlist proof page + retargeting"]
    L3["Level 3: Expert\nWith PB-51 and PB-52"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Detect AI-assistant referrals in analytics and add an SRA option for AI assistants. | Analytics access. | AI referral volume is measurable. |
| **2. Advanced** | Dedicated shortlist proof page and neutral retargeting for AI-referred visitors; holdout. | sGTM referrer capture. | Holdout shows lift. |
| **3. Expert** | Combined with AI answer share-of-voice (PB-51) and agent-ready site (PB-52). | Both programs running. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

---

## 8. Related Playbooks & Templates

- [Content Engines, Executive Brand & GEO/AEO](../03-core-methodologies/03-content-engines-and-exec-brand.md) — Core GEO/AEO citation engineering, structured comparison matrices, and SME content atomization.
- [Multi-Channel Paid Funnels & Orchestration](../03-core-methodologies/08-multi-channel-paid-funnels-and-orchestration.md) — RLSA bid-modifier mechanics, 14/45/90-day decay retargeting, and cross-channel sync.
- [End-to-End Conversion Engineering: Landing Pages, Design/Tone & Tracking](../03-core-methodologies/10-landing-pages-tracking-and-message-match.md) — Comparison LP wireframes and sGTM first-party tracking architecture.
- [Hybrid Attribution Framework](../04-measurement-and-analytics/01-hybrid-attribution-framework.md) — Triangulating mandatory open-text SRA with software and dark-funnel signals.
- [Incrementality Testing & Marketing Mix Modeling (MMM)](../04-measurement-and-analytics/02-incrementality-and-mmm.md) — Holdout test design for validating true retargeting lift.
- [Full-Funnel Google Ads, Multi-Channel Retargeting & Email Sync SOP](../05-sops/06-full-funnel-google-multichannel-setup-sop.md) — Step-by-step setup for sGTM, RLSA, and multi-channel audience pools.
- [UTM & Campaign Taxonomy Specification](../06-templates/05-utm-and-campaign-taxonomy.md) — Standardized tagging for `AI_Search_GEO` campaigns and cohorts.
- [PB-07: Autonomous Full-Stack Ad + LP + Design/Tone Co-Evolution Loop](./07-exp-autonomous-full-stack-lp-and-ad-co-evolution.md) — Co-evolves the dynamic proof/sandbox LP modules served to AI Search arrivals.
