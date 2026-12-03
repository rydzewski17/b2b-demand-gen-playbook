# B2B Demand Generation Strategy & Methodologies Playbook

> **A practitioner-grade, pure-Markdown operating system and open-source reference repository for modern B2B Demand Generation, ABX, PLG/PLS, RevOps, and Revenue Measurement.**

Modern B2B buying has structurally broken legacy lead-generation playbooks. Buyers conduct 70%+ of their evaluation anonymously across dark social, peer communities, podcasts, and AI answer engines before ever speaking to sales. Single-touch attribution is blind, gated-eBook MQL funnels burn CAC, and generic high-volume outbound triggers spam filters.

This repository replaces legacy lead-gen tactics with a unified, mathematically grounded **Demand Generation Operating System**—designed to serve simultaneously as:
1. **An Internal Operating Playbook** for B2B Marketing, Growth, and RevOps teams (complete with SLAs, weekly cadences, launch SOPs, and copyable operational templates).
2. **An Agent-Teachable Playbook Library** (`07-agent-playbooks/`) containing machine-readable YAML specs, behavioral gates, full-stack LP/tracking contracts, and Proven vs. Experimental multi-stage funnel recipes for AI demand generation agents.
3. **An Open-Source Practitioner Reference** for CMOs, Heads of Demand Gen, Founders, and Growth Operators building scalable B2B revenue engines across every GTM motion.

---

## System Architecture

```mermaid
flowchart TD
    F["01. Foundations\nCreation vs. Capture • ICP & Committees • Positioning • Unit Economics"]
    M["02. GTM Motion Playbooks\nEnterprise ABM • PLG/PLS • High-Velocity SMB • B2B Services"]
    C["03. Core Methodologies\nDark Social • Signal ABX • Paid Funnels • Traffic Engines • LP/Tracking • Agentic GTM"]
    P["07. Agent-Executable Playbooks\n6 Proven Multi-Stage Funnels • 4 Experimental Frontier Loops • YAML Agent Specs"]
    A["04. Measurement & Analytics\nHybrid Attribution • Incrementality/MMM • Split-Funnel SLAs • Experiments"]
    O["05. Operating SOPs\nWeekly Cadence • Launch QA • Signal Ops • Creative Sprints • Routing"]
    T["06. Operational Templates\nICP Canvas • QBR Plan • ABX Brief • UTM Taxonomy • Funnel Blueprint"]

    F --> M
    M --> C
    C --> P
    P --> A
    A --> O
    O --> T
    A -. "Revenue Feedback & Graduation Loop" .-> P
    A -. "Capital Reallocation Loop" .-> F
```

---

## How to Use This Repository

### Path A: Internal Marketing & RevOps Team (Operating System)
1. **Audit your current state:** Start with the [60-Point Demand Gen Audit Scorecard](06-templates/07-demand-gen-audit-scorecard.md) to benchmark maturity across 6 pillars and isolate your biggest revenue constraint.
2. **Lock foundations first:** Complete the [ICP & Buying Committee Canvas](06-templates/01-icp-and-buying-committee-canvas.md) and build your quarterly reverse funnel model using [Unit Economics & Reverse Funnel Math](01-foundations/04-unit-economics-funnel-math.md) + [Quarterly Demand Plan Template](06-templates/02-quarterly-demand-gen-plan.md).
3. **Align Marketing & Sales:** Ratify the [Marketing-Sales SLA Agreement](06-templates/06-marketing-sales-sla-agreement.md) and standardize tracking with the [UTM & Campaign Taxonomy](06-templates/05-utm-and-campaign-taxonomy.md).
4. **Install the operating rhythm:** Run your team directly from `05-sops/`—starting with the [Weekly Demand Operating Cadence](05-sops/01-weekly-demand-operating-cadence.md) and [Lead Routing & Speed-to-Lead SOP](05-sops/05-lead-routing-and-speed-to-lead-sop.md).

### Path B: Open-Source Practitioner / Executive Reference
1. **Pick your GTM motion:** Jump to the [Motion Selection Matrix](02-gtm-motions/05-motion-selection-matrix.md) to locate the playbooks, conversion benchmarks, and channel mix matching your ACV and sales cycle.
2. **Deep-dive specific disciplines:** Explore `03-core-methodologies/` and `04-measurement-and-analytics/` for tactical playbooks, formulas, and anti-patterns.
3. **Fork & customize:** Fork this repository into your organization's private GitHub/GitLab or Notion workspace, fill out `06-templates/`, and evolve SOPs via pull requests (see [CONTRIBUTING.md](CONTRIBUTING.md)).

---

## Repository Directory & Complete Index

### 01. Foundations (`01-foundations/`)
Strategic, economic, and positioning primitives that govern every downstream channel.
- [01. Demand Creation vs. Demand Capture](01-foundations/01-demand-creation-vs-capture.md) — The 95–5 rule, split-funnel architecture, stage-based capital allocation, and capture-first sequencing.
- [02. ICP, Buying Committees & TAM Architecture](01-foundations/02-icp-buying-committees-tam.md) — Empirical ICP discovery, Tier 1–3 + Anti-ICP design, buying-committee mapping, and bottom-up TAM sizing.
- [03. Messaging, Positioning & Category Design](01-foundations/03-messaging-category-design.md) — Five-component positioning, Category Entry Points (CEPs), strategic narratives, and continuous VoC message testing.
- [04. Unit Economics & Reverse Funnel Math](01-foundations/04-unit-economics-funnel-math.md) — Blended/Paid CAC, Payback, LTV:CAC, Magic Number, segmented reverse-funnel math, Pipeline Velocity, and marginal CPA.

### 02. GTM Motion Playbooks (`02-gtm-motions/`)
Tailored demand architectures across every major B2B business model and ACV tier.
- [01. Enterprise ABM & Sales-Led (\$50k–\$500k+ ACV)](02-gtm-motions/01-enterprise-abm-sales-led.md) — 1:1 / 1:Few / 1:Many ABX, committee multithreading, executive field plays, account pods, and long-cycle deal acceleration.
- [02. Product-Led Growth (PLG) & Product-Led Sales (PLS)](02-gtm-motions/02-plg-and-product-led-sales.md) — Product acquisition loops, activation instrumentation, PQL/PQA scoring, reverse trials, workspace clustering, and PLS handoffs.
- [03. High-Velocity SMB & Inbound-Led SaaS (\$5k–\$50k ACV)](02-gtm-motions/03-high-velocity-smb-inbound.md) — Capture dominance, <5-minute speed-to-lead, automated qualification, interactive demo funnels, and strict payback discipline.
- [04. B2B Services, Agencies & Advisory Firms](02-gtm-motions/04-b2b-services-and-advisory.md) — Founder/partner authority engines, flagship POVs, diagnostic/audit offers, referral flywheels, and capacity-constrained throttling.
- [05. Cross-Motion Selection & Hybrid Transition Matrix](02-gtm-motions/05-motion-selection-matrix.md) — Side-by-side comparison across ACV, channels, attribution, org design, stack, and hybrid GTM transitions.

### 03. Core Methodologies (`03-core-methodologies/`)
Deep-dive execution engines for modern B2B demand creation, capture, orchestration, and conversion.
- [01. Dark Social & Zero-Click Distribution](03-core-methodologies/01-dark-social-and-zero-click.md) — Ungated distribution mechanics, zero-click content design, community-led growth, podcasts/newsletters, and dark-funnel measurement.
- [02. Signal-Based GTM, Intent Orchestration & Modern ABX](03-core-methodologies/02-signal-based-gtm-and-abx.md) — 1st/2nd/3rd-party signal taxonomy, signal stacking & decay, buying-group orchestration, and dynamic tiering.
- [03. Content Engines, Executive Brand & GEO/AEO](03-core-methodologies/03-content-engines-and-exec-brand.md) — SME interview atomization, executive ghostwriting & advocacy, BOFU pain-point SEO, and AI Search / LLM citation optimization.
- [04. Paid Media Architecture & Creative Strategy](03-core-methodologies/04-paid-media-architecture.md) — Creation vs. Capture ad architecture, creative-as-targeting, LinkedIn/Google/Meta/YouTube playbooks, and retargeting decay tiers.
- [05. AI-Native Outbound, Enrichment & RevOps Automation](03-core-methodologies/05-ai-native-outbound-and-revops.md) — Waterfall enrichment, LLM research synthesis, signal-triggered sequences, email deliverability infrastructure, and RevOps data contracts.
- [06. CRO & Split-Funnel Conversion Architecture](03-core-methodologies/06-cro-and-conversion-architecture.md) — High-intent vs. low-intent separation, demo & pricing page psychology, interactive product tours, form shortening, and instant scheduling.
- [07. Full-Stack Agentic Demand Systems](03-core-methodologies/07-full-stack-agentic-demand-systems.md) — Why ad-only AI optimization agents fail, the 8-layer closed-loop agentic GTM stack (offer, tone, design, LP, tracking, CRM, bidding), and autonomy guardrails.
- [08. Multi-Channel Paid Funnels & Orchestration](03-core-methodologies/08-multi-channel-paid-funnels-and-orchestration.md) — Internal Google Ads funnels (Demand Gen/YouTube, Search, RLSA, Customer Match), cross-channel retargeting (LinkedIn, Meta, Display), segmentation, and email/SDR sync.
- [09. High-Traffic B2B Acquisition Engines](03-core-methodologies/09-high-traffic-b2b-acquisition-engines.md) — Proven high-volume B2B traffic engines: programmatic SEO, free interactive tools/calculators, YouTube search funnels, newsletter/media buys, marketplaces, and template libraries.
- [10. End-to-End Conversion Engineering: Landing Pages, Design/Tone & Tracking](03-core-methodologies/10-landing-pages-tracking-and-message-match.md) — Message-match scent continuity, modular LP wireframes by traffic temperature, visual hierarchy & color psychology, copy tone, and server-side tracking (sGTM, CAPI, OCT).

### 04. Measurement & Analytics (`04-measurement-and-analytics/`)
Causality-first revenue measurement built for dark funnels and multi-stakeholder B2B cycles.
- [01. Hybrid Attribution Framework](04-measurement-and-analytics/01-hybrid-attribution-framework.md) — Triangulating Self-Reported Attribution (SRA), Software MTA, and Blended/Dark Funnel metrics without single-touch distortion.
- [02. Incrementality Testing & Marketing Mix Modeling (MMM)](04-measurement-and-analytics/02-incrementality-and-mmm.md) — Geo holdouts, ghost-ad lift tests, branded search pause tests, lightweight B2B MMM, saturation curves, and marginal CPA.
- [03. Split-Funnel Pipeline Analytics & RevOps SLAs](04-measurement-and-analytics/03-pipeline-analytics-and-slas.md) — Declared Intent vs. Marketing Engaged tracking, lifecycle stage definitions, cohort conversion velocity, and executive dashboards.
- [04. Growth Experimentation & Compounding Loops](04-measurement-and-analytics/04-experimentation-and-growth-loops.md) — Low-sample-size B2B testing discipline, ICE/Expected Value prioritization, MDE tradeoffs, and compounding growth loops.

### 05. Standard Operating Procedures (`05-sops/`)
Repeatable, step-by-step execution manuals with owners, SLAs, checklists, and escalation rules.
- [01. Weekly Demand Operating Cadence](05-sops/01-weekly-demand-operating-cadence.md) — Weekly/bi-weekly/monthly/quarterly GTM rhythm, Pipeline Council agendas, and decision logs.
- [02. Campaign Launch & QA SOP](05-sops/02-campaign-launch-and-qa-sop.md) — End-to-end launch checklist covering UTMs, CRM hierarchy, pixel/CAPI QA, sales enablement, and 30-day post-mortems.
- [03. Signal-to-Outbound Workflow SOP](05-sops/03-signal-to-outbound-workflow-sop.md) — Operational workflow turning intent, hiring, product, and web signals into QA'd multi-channel plays.
- [04. Paid Creative Testing SOP](05-sops/04-paid-creative-testing-sop.md) — Bi-weekly creative sprints, modular angle/hook testing, kill/scale rules, and fatigue thresholds.
- [05. Lead Routing & Speed-to-Lead SOP](05-sops/05-lead-routing-and-speed-to-lead-sop.md) — Enrichment fallback, lead-to-account matching, routing waterfalls, <5-minute SLA enforcement, and recycle rules.
- [06. Full-Funnel Google Ads, Multi-Channel Retargeting & Email Sync SOP](05-sops/06-full-funnel-google-multichannel-setup-sop.md) — Step-by-step deployment SOP covering sGTM/CAPI/OCT tracking, message-matched LPs, Google Ads funnel build, cross-channel retargeting, and email sync.

### 06. Operational Templates (`06-templates/`)
Ready-to-copy, fillable Markdown artifacts for immediate team deployment.
- [01. ICP & Buying Committee Canvas](06-templates/01-icp-and-buying-committee-canvas.md)
- [02. Quarterly Demand Generation Plan & QBR](06-templates/02-quarterly-demand-gen-plan.md)
- [03. ABX Account Research & Play Brief](06-templates/03-abx-account-play-brief.md)
- [04. Growth Experiment Brief & Master Log](06-templates/04-experiment-brief-and-log.md)
- [05. UTM & Campaign Taxonomy Specification](06-templates/05-utm-and-campaign-taxonomy.md)
- [06. Marketing-Sales SLA Agreement](06-templates/06-marketing-sales-sla-agreement.md)
- [07. 60-Point Demand Gen Maturity Audit Scorecard](06-templates/07-demand-gen-audit-scorecard.md)
- [08. Full-Stack Multi-Channel Funnel, Landing Page & Tracking Blueprint](06-templates/08-multichannel-funnel-and-lp-blueprint.md)

### 07. Agent-Executable Strategy Playbooks (`07-agent-playbooks/`)
End-to-end, multi-stage funnel recipes with explicit behavioral gates, full-stack LP/design/tracking contracts, and machine-readable YAML agent specs—separated into **Proven** (80% core budget) and **Experimental** (20% sandbox budget).
- [00. Agent Playbook Schema, Autonomy Contracts & Lifecycle](07-agent-playbooks/00-agent-playbook-schema-and-lifecycle.md) — Canonical YAML execution schema, Experimental → Proven graduation rules, and root-cause mutation tree.
- [01. `[PROVEN]` YouTube Video Waterfall → 50% View Split → Multi-Channel Hand-Raiser](07-agent-playbooks/01-youtube-video-waterfall-to-handraiser.md) — Cold attraction video → remarketed authority video → `>= 50%` viewer segmentation → LinkedIn/Meta/RLSA mid-step → Hand-Raiser & email sync.
- [02. `[PROVEN]` Interactive Tool / Grader Magnet → Score-Segmented Retargeting Blitz](07-agent-playbooks/02-interactive-tool-magnet-to-retargeting-blitz.md) — Ungated diagnostic calculator → score-band segmentation → gap-matched email + multi-channel proof retargeting → pre-populated demo.
- [03. `[PROVEN]` Competitor Displacement Surround-Sound Funnel](07-agent-playbooks/03-competitor-displacement-surround-sound.md) — Competitor search/YouTube/G2/technographic capture → incumbent tagging → 30-day switch-proof surround-sound → TCO/migration audit hand-raiser.
- [04. `[PROVEN]` LinkedIn Thought Leader Waterfall → Buying-Committee Harvest](07-agent-playbooks/04-linkedin-thought-leader-to-search-and-abx-harvest.md) — TLA/carousel warming → `>= 50%` engagement & account surge gate → role-segmented committee expansion + RLSA → executive teardown hand-raiser.
- [05. `[PROVEN]` Google Search Intent Ladder → Scroll-Gated RLSA & Multi-Channel Closure](07-agent-playbooks/05-google-search-intent-ladder-and-rlsa-loop.md) — Mid-funnel search capture → `>= 60%` scroll / `>= 45s` engagement gate (excluding bouncers) → RLSA boost + YouTube/LinkedIn proof → OCT revenue loop.
- [06. `[PROVEN]` Live Teardown Workshop → 4-Cohort Attendance Waterfall](07-agent-playbooks/06-webinar-and-live-workshop-conversion-waterfall.md) — Live practitioner teardown → 4-way post-event behavioral split → cohort-tailored clip retargeting, replay escalation & 1:1 implementation teardown.
- [07. `[EXPERIMENTAL]` Autonomous Full-Stack Ad + LP + Design/Tone Co-Evolution](07-agent-playbooks/07-exp-autonomous-full-stack-lp-and-ad-co-evolution.md) — Agent-mutated paired micro-funnels within brand/color token contracts, synthetic tracking QA, and SQO-weighted winner promotion.
- [08. `[EXPERIMENTAL]` AI Search (GEO/LLM Referral) → Proof Retargeting Flywheel](07-agent-playbooks/08-exp-ai-search-geo-to-paid-capture-flywheel.md) — Detecting ChatGPT/Perplexity/Claude referrals via sGTM into bespoke comparison LPs and high-intent proof retargeting.
- [09. `[EXPERIMENTAL]` Micro-Vertical Programmatic ABX Pods](07-agent-playbooks/09-exp-micro-vertical-programmatic-abx-pods.md) — AI-synthesized niche vertical micro-funnels (150–500 ICP accounts each) from verified customer evidence stores.
- [10. `[EXPERIMENTAL]` Real-Time Buying-Signal Spike → 72-Hour Surround-Sound Blitz](07-agent-playbooks/10-exp-dark-funnel-trigger-to-instant-surround-sound.md) — Composite signal stack (`Score >= 80`) triggering 72h multi-channel air cover, token-safe account LP, and Day-3 value-first outreach.

### Reference Guides
- [GLOSSARY.md](GLOSSARY.md) — Authoritative definitions for B2B demand gen, RevOps, attribution, ABX, and PLG terminology.
- [CONTRIBUTING.md](CONTRIBUTING.md) — Contribution guidelines, internal governance, RFC workflow, and formatting standards.

---

## Core Design Principles

1. **Revenue Over Vanity Volume:** Optimize for Qualified Pipeline, Win Rate, Sales Velocity, and CAC Payback—never MQL count or lowest CPL.
2. **Respect Buyer Reality:** Separate out-of-market Demand Creation (95%) from in-market Demand Capture (5%). Never force out-of-market buyers through gated lead traps.
3. **Signals Over Static Lists:** Trigger sales and marketing choreography on verified buying-committee intent and operational triggers, not static job-title scrapes.
4. **Triangulation Over False Precision:** Combine Self-Reported Attribution, software tracking, and incrementality testing instead of pretending a 100%-accurate multi-touch model exists.
5. **Systems Over Heroics:** Every methodology pairs with an executable SOP and a copyable template so performance compounds across the entire team.
