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
    P["07. Agent-Executable Playbooks\n113 Playbooks • 13 Categories • 3 Maturity Levels • Visual Map • YAML Specs"]
    A["04. Measurement & Analytics\nHybrid Attribution • Incrementality/MMM • Split-Funnel SLAs • Experiments"]
    O["05. Operating SOPs\nWeekly Cadence • Launch QA • Signal Ops • Creative Sprints • Routing"]
    T["06. Operational Templates\nICP Canvas • QBR Plan • ABX Brief • UTM Taxonomy • Funnel Blueprint"]
    E["08. Email & Marketing Automation\nCold Outreach • Deliverability & Compliance • Nurture • Copy Library • AI Guardrails"]

    F --> M
    M --> C
    C --> P
    P --> A
    A --> O
    O --> T
    P --> E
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

### Path C: AI Demand Gen Agent or Playbook Operator
1. **Choose a play visually:** Open the [Visual Playbook Map](PLAYBOOK-MAP.md) and follow the selection decision tree.
2. **Check the label and level:** pick the highest maturity level whose requirements you meet (Basic, Advanced, Expert). `ESTABLISHED` thresholds are planning defaults; `EXPERIMENTAL` plays run only in the sandbox with a pre-registered test.
3. **Pass the pre-flight gate** in the chosen playbook before launching anything.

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
End-to-end, multi-stage funnel recipes with explicit behavioral gates, full-stack LP/design/tracking contracts, and machine-readable YAML agent specs—separated into **Proven or Established** (80% core budget) and **Experimental** (20% sandbox budget). Labels follow the evidence rule in [PB-00 §2](07-agent-playbooks/00-agent-playbook-schema-and-lifecycle.md): `ESTABLISHED` means documented mechanics with unvalidated thresholds; `PROVEN` requires live data.
- [00. Agent Playbook Schema, Autonomy Contracts & Lifecycle](07-agent-playbooks/00-agent-playbook-schema-and-lifecycle.md) — Canonical YAML execution schema, Experimental → Proven graduation rules, and root-cause mutation tree.
- [01. `[ESTABLISHED]` YouTube Video Waterfall → 50% View Split → Multi-Channel Hand-Raiser](07-agent-playbooks/01-youtube-video-waterfall-to-handraiser.md) — Video 1 → Video 2 → `>= 50%` Tier A gate → LinkedIn/Meta/RLSA mid-step → Hand-Raiser sprint, with branch rules for non-watchers, partial viewers, non-converting 50% viewers, and hand-raisers.
- [02. `[PROVEN]` Interactive Tool / Grader Magnet → Score-Segmented Retargeting Blitz](07-agent-playbooks/02-interactive-tool-magnet-to-retargeting-blitz.md) — Ungated diagnostic calculator → score-band segmentation → gap-matched email + multi-channel proof retargeting → pre-populated demo.
- [03. `[PROVEN]` Competitor Displacement Surround-Sound Funnel](07-agent-playbooks/03-competitor-displacement-surround-sound.md) — Competitor search/YouTube/G2/technographic capture → incumbent tagging → 30-day switch-proof surround-sound → TCO/migration audit hand-raiser.
- [04. `[PROVEN]` LinkedIn Thought Leader Waterfall → Buying-Committee Harvest](07-agent-playbooks/04-linkedin-thought-leader-to-search-and-abx-harvest.md) — TLA/carousel warming → `>= 50%` engagement & account surge gate → role-segmented committee expansion + RLSA → executive teardown hand-raiser.
- [05. `[PROVEN]` Google Search Intent Ladder → Scroll-Gated RLSA & Multi-Channel Closure](07-agent-playbooks/05-google-search-intent-ladder-and-rlsa-loop.md) — Mid-funnel search capture → `>= 60%` scroll / `>= 45s` engagement gate (excluding bouncers) → RLSA boost + YouTube/LinkedIn proof → OCT revenue loop.
- [06. `[PROVEN]` Live Teardown Workshop → 4-Cohort Attendance Waterfall](07-agent-playbooks/06-webinar-and-live-workshop-conversion-waterfall.md) — Live practitioner teardown → 4-way post-event behavioral split → cohort-tailored clip retargeting, replay escalation & 1:1 implementation teardown.
- [07. `[EXPERIMENTAL]` Autonomous Full-Stack Ad + LP + Design/Tone Co-Evolution](07-agent-playbooks/07-exp-autonomous-full-stack-lp-and-ad-co-evolution.md) — Agent-mutated paired micro-funnels within brand/color token contracts, synthetic tracking QA, and SQO-weighted winner promotion.
- [08. `[EXPERIMENTAL]` AI Search (GEO/LLM Referral) → Proof Retargeting Flywheel](07-agent-playbooks/08-exp-ai-search-geo-to-paid-capture-flywheel.md) — Detecting ChatGPT/Perplexity/Claude referrals via sGTM into bespoke comparison LPs and high-intent proof retargeting.
- [09. `[EXPERIMENTAL]` Micro-Vertical Programmatic ABX Pods](07-agent-playbooks/09-exp-micro-vertical-programmatic-abx-pods.md) — AI-synthesized niche vertical micro-funnels (150–500 ICP accounts each) from verified customer evidence stores.
- [10. `[EXPERIMENTAL]` Real-Time Buying-Signal Spike → 72-Hour Surround-Sound Blitz](07-agent-playbooks/10-exp-dark-funnel-trigger-to-instant-surround-sound.md) — Composite signal stack (`Score >= 80`) triggering 72h multi-channel air cover, token-safe account LP, and Day-3 value-first outreach.
- [11. `[EXPERIMENTAL]` YouTube 50% Viewer Holdout Validation](07-agent-playbooks/11-exp-youtube-50pct-viewer-holdout-validation.md) — Randomized holdout inside the Tier A (50%-viewer) pool, with an SQO-per-1,000 primary metric, pre-registered pass / fail / inconclusive rules, and a gate for scaling PB-01 Stages 3–4.
- [12. `[ESTABLISHED]` High-Intent Page Abandonment → Objection-Matched Recovery](07-agent-playbooks/12-high-intent-page-abandonment-recovery.md) — Pricing, demo, and comparison abandoners split by identity level and answered with the objection their page implies.
- [13. `[ESTABLISHED]` Closed-Lost & Stalled-Opportunity Re-Engagement](07-agent-playbooks/13-closed-lost-and-stalled-opportunity-reengagement.md) — Win-back by loss reason, timed to the trigger that removes that reason, with AE-approved outreach.
- [14. `[ESTABLISHED]` Customer Expansion & Cross-Sell (Health-Gated)](07-agent-playbooks/14-customer-expansion-and-cross-sell-waterfall.md) — Health gate first; adoption or signal-matched expansion offers coordinated with CS.
- [15. `[ESTABLISHED]` Customer Advocacy → Referral & Peer-Proof Flywheel](07-agent-playbooks/15-customer-advocacy-referral-flywheel.md) — A six-rung ask ladder that supplies approved proof to every other playbook and captures referrals.
- [16. `[ESTABLISHED]` Executive Dinner & Field Event Waterfall](07-agent-playbooks/16-executive-dinner-and-field-event-waterfall.md) — Vendor-light Tier 1 events with five attendance cohorts and specific follow-up for each.
- [17. `[ESTABLISHED]` Free Trial Activation → PQL Hand-Raiser](07-agent-playbooks/17-free-trial-activation-to-pql-handraiser.md) — Data-chosen activation milestone, PQL definition, and in-app sales-assist with a holdout.
- [18. `[ESTABLISHED]` Integration Partner & Marketplace Co-Marketing](07-agent-playbooks/18-integration-partner-and-marketplace-co-marketing.md) — Joint use-case content, account mapping, and reciprocal co-sell intros.
- [19. `[ESTABLISHED]` Tier 1 Direct Mail + Digital Surround](07-agent-playbooks/19-tier1-direct-mail-and-digital-surround.md) — Offer-led mailers with recipient-confirmed addresses, timed ads, and delivery-triggered follow-up.
- [20. `[EXPERIMENTAL]` LinkedIn Native Video Quartile Waterfall](07-agent-playbooks/20-exp-linkedin-video-quartile-waterfall.md) — A LinkedIn-only video waterfall tested against the current LinkedIn play on randomized accounts.
- [21. `[EXPERIMENTAL]` AI Chat Concierge on High-Intent Pages](07-agent-playbooks/21-exp-ai-chat-concierge-inbound-qualification.md) — Grounded AI answers and instant booking, tested on randomized sessions with audited guardrails.
- [22. `[EXPERIMENTAL]` Private Peer Roundtable Series](07-agent-playbooks/22-exp-private-peer-roundtable-series.md) — Moderated, vendor-light peer sessions tested against control accounts.
- [23. `[ESTABLISHED]` Tiered ABM Orchestration (1:1 / 1:Few / 1:Many)](07-agent-playbooks/23-tiered-abm-orchestration-1to1-1tofew-1tomany.md) — Decides which play runs on which account by tier and account stage, with weekly pod decisions and control accounts.
- [24. `[ESTABLISHED]` In-Pipeline Deal Acceleration & Multithreading](07-agent-playbooks/24-in-pipeline-deal-acceleration-and-multithreading.md) — Diagnoses the gap blocking an open deal and supplies the AE-approved asset or air cover that closes it.
- [25. `[ESTABLISHED]` Quality-Gated Content Syndication](07-agent-playbooks/25-quality-gated-content-syndication.md) — Validated vendor leads in a separate nurture lane, routed to sales only on their own later intent.
- [26. `[ESTABLISHED]` Rented Community Expert Participation](07-agent-playbooks/26-rented-community-expert-participation.md) — Named experts answer in existing communities with disclosure; agents research and mine themes but never post.
- [27. `[EXPERIMENTAL]` Owned Community → Consented Account Signals](07-agent-playbooks/27-exp-owned-community-to-account-signal-pipeline.md) — Tests whether opted-in, aggregate community activity predicts and lifts pipeline without hurting member trust.

#### Expansion Library (PB-28 – PB-113) by Category

Each playbook has an entry level and a Basic → Advanced → Expert section. The [Visual Playbook Map](PLAYBOOK-MAP.md) shows the full catalog with stages and summaries.

**Video & Paid Social**
- [31. `[ESTABLISHED]` Google Demand Gen Campaigns Seeded with Customer Match & Qualified Converters](07-agent-playbooks/31-google-demand-gen-campaigns-with-customer-match-seeds.md) — *Advanced.* Use Google Demand Gen (YouTube, Discover, Gmail) with first-party seed lists of best customers and SQOs to find similar buyers, gated by qualified-value bidding.
- [33. `[ESTABLISHED]` Cross-Channel Retargeting Recency Ladder (0–7 / 8–30 / 31–90 Days)](07-agent-playbooks/33-cross-channel-retargeting-recency-ladder.md) — *Basic.* Retarget site visitors by recency and intent with different messages and caps per window, so recent high-intent visitors see offers and older visitors see proof.
- [34. `[ESTABLISHED]` LinkedIn Document Ads with Preview-Gated Lead Gen](07-agent-playbooks/34-linkedin-document-ads-preview-gated.md) — *Basic.* Let buyers read a useful preview in the feed, gate the rest with a Lead Gen Form, and retarget readers who did not unlock.
- [35. `[ESTABLISHED]` LinkedIn Message & Conversation Ads to Warm Audiences Only](07-agent-playbooks/35-linkedin-conversation-ads-to-warm-audiences.md) — *Advanced.* Send sponsored messages only to people who already engaged (event registrants, document readers, video viewers) with choose-your-path options, never to cold lists.
- [36. `[ESTABLISHED]` Meta & Instagram Retargeting for SMB and Owner-Operator Buyers](07-agent-playbooks/36-meta-and-instagram-b2b-retargeting-for-smb.md) — *Basic.* Use Meta mainly for retargeting and lookalikes of qualified customers when buyers are owner-operators or small teams who live on Facebook and Instagram.
- [37. `[EXPERIMENTAL]` Reddit Ads + Community Listening for Technical Buyers](07-agent-playbooks/37-exp-reddit-ads-for-technical-buyers.md) — *Advanced.* Test whether Reddit's community and keyword targeting reaches technical evaluators more cheaply than LinkedIn, with community-native creative.
- [40. `[ESTABLISHED]` Podcast Host-Read Ads with Vanity URLs & Self-Reported Attribution](07-agent-playbooks/40-podcast-host-read-ads-with-vanity-url.md) — *Basic.* Buy host-read spots on niche B2B podcasts the ICP trusts, with a dedicated offer page and SRA to measure what tracking cannot.
- [41. `[ESTABLISHED]` Niche Newsletter Sponsorship → Owned-List Capture](07-agent-playbooks/41-newsletter-sponsorship-to-owned-list.md) — *Basic.* Sponsor niche newsletters the ICP reads, offer something worth subscribing to, and convert rented attention into your owned list.

**Search & Paid Capture**
- [28. `[ESTABLISHED]` Branded Search Defense & Competitor Conquest Policy](07-agent-playbooks/28-branded-search-defense-and-competitor-conquest.md) — *Basic.* Decide brand and competitor bidding from data: protect brand terms where rivals bid, test brand pause where they do not, and run competitor terms only with an honest comparison page.
- [29. `[ESTABLISHED]` Microsoft Ads Search with LinkedIn Profile Targeting](07-agent-playbooks/29-microsoft-ads-linkedin-profile-targeting-search.md) — *Basic.* Layer LinkedIn company, industry, and job-function data onto Microsoft Ads search to bid up for ICP searchers on proven keywords.
- [30. `[ESTABLISHED]` Performance Max for B2B Trained on Qualified-Lead Values](07-agent-playbooks/30-performance-max-for-b2b-with-qualified-values.md) — *Advanced.* Run Google Performance Max only when it learns from CRM-qualified outcomes with values, behind brand and placement guardrails.
- [32. `[ESTABLISHED]` Review-Site Category Capture & Buyer-Intent Retargeting](07-agent-playbooks/32-review-site-category-capture-and-intent-retargeting.md) — *Advanced.* Win the review-site category page with verified reviews and a complete profile, then use the site's buyer-intent data (where licensed) for account-level follow-up.

**Content, SEO & AI Search**
- [42. `[ESTABLISHED]` Bottom-of-Funnel Pain-Point SEO (Jobs-to-Be-Done Pages)](07-agent-playbooks/42-bofu-pain-point-seo-pages.md) — *Basic.* Publish pages that answer the specific problems buyers search when they are close to choosing a solution, each with a direct next step.
- [43. `[ESTABLISHED]` Programmatic SEO for Integrations & Use Cases (With a Quality Gate)](07-agent-playbooks/43-programmatic-seo-integrations-and-use-cases.md) — *Advanced.* Generate templated pages for real integration and use-case combinations only where each page carries unique, useful data, avoiding scaled-content abuse.
- [44. `[ESTABLISHED]` Original Research Report as a 6-Month Content Tentpole](07-agent-playbooks/44-original-research-report-tentpole.md) — *Advanced.* Run a credible survey or data study once, then turn it into months of content, PR, sales assets, and events.
- [45. `[EXPERIMENTAL]` Live Benchmark Data Product from Anonymized Customer Data](07-agent-playbooks/45-exp-live-benchmark-data-product.md) — *Expert.* Publish a continuously updated benchmark built from anonymized, aggregated product data, letting buyers compare themselves and request a personal readout.
- [46. `[ESTABLISHED]` Template & Resource Library Engine](07-agent-playbooks/46-template-and-resource-library-engine.md) — *Basic.* Publish genuinely useful templates (checklists, calculators, plans) that solve a job today, with a natural path to the product that automates it.
- [47. `[ESTABLISHED]` YouTube Search Channel: How-To Videos That Rank](07-agent-playbooks/47-youtube-search-channel-how-to-videos.md) — *Basic.* Build an organic YouTube library answering practical how-to questions in your category, feeding PB-01 audiences and branded search.
- [48. `[ESTABLISHED]` Developer Documentation as an Acquisition Channel](07-agent-playbooks/48-developer-docs-as-acquisition.md) — *Advanced.* Treat public docs, API references, and quickstarts as search-ranking, trust-building pages with a path to a free tier or sandbox.
- [49. `[ESTABLISHED]` Interactive Demo Gallery (Self-Serve Product Tours)](07-agent-playbooks/49-interactive-demo-gallery.md) — *Basic.* Publish a gallery of short, ungated product tours by use case and role, so buyers can see the product before talking to sales.
- [50. `[ESTABLISHED]` Content Upgrade: Ungated Article, Optional Gated Add-On](07-agent-playbooks/50-content-upgrade-ungated-article-gated-template.md) — *Basic.* Keep the main content fully open and offer a specific add-on (template, checklist, calculator) for an email, capturing intent without blocking reach.
- [51. `[EXPERIMENTAL]` AI Answer Share-of-Voice Monitoring & Content Gap Closing](07-agent-playbooks/51-exp-ai-answer-share-of-voice-and-gap-closing.md) — *Advanced.* Track how AI assistants describe and recommend your category for a fixed prompt set, then close gaps with citable content and third-party presence.
- [53. `[ESTABLISHED]` Category Point-of-View Launch (Name the Problem)](07-agent-playbooks/53-category-point-of-view-launch.md) — *Expert.* Publish a clear, opinionated point of view that names a problem buyers feel, then run it across every channel for two quarters.

**Thought Leadership & Creators**
- [113. `[EXPERIMENTAL]` Build-in-Public Founder Narrative](07-agent-playbooks/113-exp-build-in-public-founder-narrative.md) — *Basic.* Share real metrics, decisions, and lessons openly as you build, and test whether transparency creates more qualified demand than standard founder content.
- [54. `[ESTABLISHED]` Founder & Executive LinkedIn Content System](07-agent-playbooks/54-founder-and-executive-linkedin-content-system.md) — *Basic.* A repeatable system for executives to publish specific, experience-based posts weekly, with ghostwriting support and amplification into paid.
- [55. `[ESTABLISHED]` Employee Advocacy Program (Experts, Not Megaphones)](07-agent-playbooks/55-employee-advocacy-program.md) — *Basic.* Equip subject-matter experts and customer-facing staff to share their own expertise, with optional suggested content, never forced reposts.
- [56. `[EXPERIMENTAL]` B2B Creator Partnerships (LinkedIn, YouTube, Newsletter Creators)](07-agent-playbooks/56-exp-b2b-creator-partnerships.md) — *Advanced.* Pay independent creators trusted by the ICP for disclosed, creator-voiced content and test whether it beats equivalent paid media on SQOs.
- [57. `[ESTABLISHED]` Podcast Guest Tour](07-agent-playbooks/57-podcast-guest-tour.md) — *Basic.* Place executives and experts as guests on niche shows the ICP listens to, with a consistent story and a show-specific resource.
- [59. `[ESTABLISHED]` Short-Form Clip Engine: Repurpose Long-Form Into Shorts](07-agent-playbooks/59-short-form-clip-engine.md) — *Basic.* Turn every webinar, podcast, and talk into short vertical clips for LinkedIn, YouTube Shorts, and paid tests.
- [60. `[ESTABLISHED]` Owned Newsletter as a Media Asset](07-agent-playbooks/60-owned-newsletter-as-media-asset.md) — *Advanced.* Run a newsletter the ICP would pay attention to even if you sold nothing, and use it as the core of nurture and creation.
- [61. `[ESTABLISHED]` Data-Led PR & Earned Media](07-agent-playbooks/61-data-led-pr-and-earned-media.md) — *Advanced.* Pitch journalists and newsletters with original data and a clear story, earning coverage and links that support search and AI-answer visibility.
- [62. `[ESTABLISHED]` Analyst Relations → Shortlist Inclusion](07-agent-playbooks/62-analyst-relations-to-shortlist.md) — *Expert.* Brief the industry analysts enterprise buyers consult, so you appear on shortlists and are described accurately.

**Signal-Based Outbound**
- [63. `[ESTABLISHED]` Champion Job-Change Follow (Former Users & Buyers)](07-agent-playbooks/63-champion-job-change-follow.md) — *Basic.* When a former champion or power user joins a new ICP company, reach out personally with congratulations first and a relevant offer later.
- [64. `[ESTABLISHED]` Hiring-Signal Outbound](07-agent-playbooks/64-hiring-signal-outbound.md) — *Basic.* Use job postings that reveal a relevant initiative (new team, tool mentioned, role you serve) as the reason for timely, specific outreach.
- [65. `[ESTABLISHED]` Funding, Leadership Change & M&A Triggers](07-agent-playbooks/65-funding-leadership-and-mna-triggers.md) — *Basic.* Respond to funding rounds, new leaders in your buyer role, and mergers with timed, relevant outreach and account air cover.
- [66. `[ESTABLISHED]` Technographic Change Trigger (Tool Added, Removed, or Renewing)](07-agent-playbooks/66-technographic-change-trigger.md) — *Advanced.* Act when an account adopts a complementary tool, drops a competitor, or approaches a competitor's renewal.
- [67. `[ESTABLISHED]` Third-Party Intent Surge with Validation & Holdout](07-agent-playbooks/67-third-party-intent-surge-with-validation.md) — *Advanced.* Use third-party intent surges only after validating them against first-party signals, and measure with a held-out set of surging accounts.
- [68. `[ESTABLISHED]` Multichannel Sequence (Email + LinkedIn + Phone) with Deliverability Guardrails](07-agent-playbooks/68-multichannel-sequence-with-deliverability-guardrails.md) — *Basic.* A short, relevant multichannel sequence for signal-qualified accounts, run within sender rules and consent requirements.
- [69. `[ESTABLISHED]` Email Infrastructure & Deliverability Hygiene](07-agent-playbooks/69-cold-email-infrastructure-and-deliverability.md) — *Basic.* Set up and monitor authentication, unsubscribe handling, complaint rates, and list hygiene so outreach and nurture reach inboxes.
- [71. `[ESTABLISHED]` Personalized Video Prospecting (Recorded by a Real Person)](07-agent-playbooks/71-personalized-video-prospecting.md) — *Advanced.* Send short recorded videos that walk through something specific to the account (their site, a benchmark), used for high-value accounts only.

**ABM & Enterprise**
- [38. `[EXPERIMENTAL]` Connected TV for B2B Account-Based Awareness](07-agent-playbooks/38-exp-connected-tv-for-b2b-abm.md) — *Expert.* Test household/IP-level CTV ads to target-account employees as an awareness layer, measured by account engagement lift against control accounts.
- [39. `[ESTABLISHED]` Programmatic Account-Based Display (ABM DSP) with Control Accounts](07-agent-playbooks/39-programmatic-account-based-display.md) — *Advanced.* Serve display and native ads to target accounts through an ABM ad platform, judged on account engagement and opportunity lift against held-out accounts.
- [58. `[ESTABLISHED]` Prospect-as-Guest Podcast (ABM Media Play)](07-agent-playbooks/58-prospect-as-guest-abm-podcast.md) — *Advanced.* Run your own interview show and invite target-account leaders as guests to share expertise, building relationships without a pitch.
- [73. `[ESTABLISHED]` Buying-Committee Mapping & Role-Based Content Kit](07-agent-playbooks/73-buying-committee-mapping-and-role-content-kit.md) — *Advanced.* Map each target account's buying committee and give every role a short asset answering its specific question, delivered by the right person.
- [74. `[ESTABLISHED]` Account-Specific Microsite / Personalized Content Hub](07-agent-playbooks/74-account-specific-microsite-hub.md) — *Advanced.* Build a private or personalized page per Tier 1 account with relevant proof, assets, and next steps that the champion can share internally.
- [75. `[ESTABLISHED]` Executive Sponsor Program (Exec-to-Exec)](07-agent-playbooks/75-executive-sponsor-program.md) — *Expert.* Assign senior executives to Tier 1 accounts and deals for peer relationships, used sparingly at key moments.
- [76. `[ESTABLISHED]` Mutual Action Plan & Digital Sales Room](07-agent-playbooks/76-mutual-action-plan-and-digital-sales-room.md) — *Advanced.* Agree a shared plan with the buyer (steps, owners, dates) in a shared space with all assets, reducing slippage in complex deals.
- [77. `[ESTABLISHED]` Insight-Led Strategic Account Point of View](07-agent-playbooks/77-insight-led-strategic-account-pov.md) — *Expert.* Research one Tier 1 account deeply and present a specific point of view on its situation, opening an executive conversation.

**Events & Field**
- [72. `[ESTABLISHED]` Third-Party Conference Pre/Post Outreach (Attendee & Speaker Signals)](07-agent-playbooks/72-third-party-event-attendee-outbound.md) — *Basic.* Use public speaker lists and lawful attendee signals around industry conferences to book meetings before and follow up after.
- [78. `[ESTABLISHED]` Trade Show Booth Waterfall (Pre / At / Post)](07-agent-playbooks/78-trade-show-booth-waterfall.md) — *Basic.* Treat a booth as a 6-week campaign: pre-booked meetings, a reason to stop by, qualified scans, and fast tiered follow-up.
- [79. `[ESTABLISHED]` Conference Side Event (Breakfast, Happy Hour, Roundtable)](07-agent-playbooks/79-conference-side-event.md) — *Basic.* Host a small event next to a major conference where your ICP already is, without paying for a booth.
- [80. `[ESTABLISHED]` Hosted Virtual Summit (Multi-Speaker, Category-Level)](07-agent-playbooks/80-hosted-virtual-summit.md) — *Advanced.* Host a half-day or full-day virtual event with outside speakers, building a category audience and content library.
- [81. `[ESTABLISHED]` Customer Conference / User Summit (Customers + Prospects)](07-agent-playbooks/81-customer-conference-user-summit.md) — *Expert.* A flagship in-person event where customers teach, prospects meet peers, and expansion and advocacy accelerate.
- [82. `[ESTABLISHED]` Hands-On Workshop / Bootcamp](07-agent-playbooks/82-hands-on-workshop-bootcamp.md) — *Advanced.* Teach a practical skill in a live, hands-on session (often with a free tier or sandbox), producing activated users and warm accounts.
- [83. `[ESTABLISHED]` Launch Week (Daily Releases + Coordinated Distribution)](07-agent-playbooks/83-launch-week-campaign.md) — *Advanced.* Bundle several releases into a week of daily announcements with coordinated content, community, and sales enablement.

**Product-Led & Conversion**
- [84. `[ESTABLISHED]` Reverse Trial (Full Features, Then Downgrade to Free)](07-agent-playbooks/84-reverse-trial.md) — *Advanced.* Give new signups the paid tier for a limited period, then downgrade to free, so users experience premium value before deciding.
- [85. `[ESTABLISHED]` Invite & Collaboration Viral Loop](07-agent-playbooks/85-invite-and-collaboration-viral-loop.md) — *Advanced.* Design the product so sharing and inviting colleagues is part of getting value, turning users into acquisition.
- [86. `[ESTABLISHED]` Self-Serve Pricing Page & Quote Builder](07-agent-playbooks/86-self-serve-pricing-and-quote-builder.md) — *Advanced.* Let buyers configure and see a price (or a price range) without a call, with an easy path to talk to sales for complex needs.
- [87. `[ESTABLISHED]` Demo Request Form + Instant Scheduler](07-agent-playbooks/87-demo-request-form-and-instant-scheduler.md) — *Basic.* Shorten the demo form, qualify with enrichment instead of fields, and let qualified buyers book a time instantly.
- [88. `[ESTABLISHED]` Sandbox / Test-Drive Environment with Sample Data](07-agent-playbooks/88-sandbox-test-drive-environment.md) — *Advanced.* Give evaluators a pre-loaded environment to try real workflows without setup, with a path to a guided session.
- [89. `[ESTABLISHED]` Upgrade-Moment (Paywall) Experiments](07-agent-playbooks/89-upgrade-moment-paywall-experiments.md) — *Advanced.* Test where, when, and how upgrade prompts appear at real limit moments, measuring upgrades and retention together.
- [90. `[ESTABLISHED]` Template Marketplace & User-Generated Content Loop](07-agent-playbooks/90-template-marketplace-ugc-loop.md) — *Expert.* Let users publish templates or workflows built in your product; each public template ranks in search and brings new users who copy it.

**Partners & Ecosystem**
- [91. `[ESTABLISHED]` Agency & Consultant Referral Partner Program](07-agent-playbooks/91-agency-and-consultant-referral-partners.md) — *Advanced.* Recruit agencies and consultants who advise your buyers, enable them, and reward referrals within clear rules.
- [92. `[ESTABLISHED]` Cloud Marketplace Listing & Co-Sell](07-agent-playbooks/92-cloud-marketplace-listing-and-co-sell.md) — *Expert.* List on major cloud marketplaces so buyers can purchase through existing cloud agreements, and co-sell with cloud provider teams where eligible.
- [93. `[ESTABLISHED]` B2B Affiliate Program](07-agent-playbooks/93-b2b-affiliate-program.md) — *Advanced.* Pay content creators and publishers per qualified signup or paid customer, with fraud controls and clear disclosure.
- [94. `[ESTABLISHED]` Complementary Vendor Content Swap & Co-Hosted Webinar](07-agent-playbooks/94-complementary-vendor-content-swap.md) — *Basic.* Partner with a non-competing vendor who sells to the same ICP for a co-hosted webinar or content swap, sharing audiences fairly.

**Customer & Expansion**
- [95. `[ESTABLISHED]` Customer Advisory Board (CAB)](07-agent-playbooks/95-customer-advisory-board.md) — *Expert.* A small group of strategic customers who advise on roadmap and market direction, strengthening retention, references, and positioning.
- [96. `[ESTABLISHED]` Customer Education Academy & Certification](07-agent-playbooks/96-customer-education-academy-and-certification.md) — *Advanced.* Teach users the job (not just the product) through courses and certificates, raising adoption, expansion, and career-driven advocacy.
- [97. `[ESTABLISHED]` Renewal-Risk Save Play (Marketing-Assisted)](07-agent-playbooks/97-renewal-risk-save-play.md) — *Advanced.* When health signals show renewal risk, support CS with value reviews, education, and executive outreach, never discounts by default.
- [98. `[ESTABLISHED]` Win-Loss Interview Program → Messaging & Playbook Loop](07-agent-playbooks/98-win-loss-interview-program.md) — *Basic.* Interview recent buyers who chose you and who did not, and feed findings into messaging, assets, and playbook selection.

**Communities & Peer**
- [100. `[ESTABLISHED]` Open-Source or Free-Tool Community-Led Growth](07-agent-playbooks/100-open-source-and-free-tool-community-growth.md) — *Expert.* Grow adoption through an open-source project or free tool with an active community, converting organizations that need enterprise features.
- [99. `[ESTABLISHED]` Shared Messaging Channels for Late-Stage Deals & Onboarding](07-agent-playbooks/99-shared-slack-channels-for-late-stage-deals.md) — *Advanced.* Open shared channels (e.g., Slack Connect) with buyers in late-stage deals and new customers for fast answers and visible responsiveness.

**Measurement & RevOps**
- [101. `[ESTABLISHED]` Self-Reported Attribution (SRA) Rollout & Coding](07-agent-playbooks/101-self-reported-attribution-rollout.md) — *Basic.* Add an open-text 'How did you hear about us?' field to hand-raiser forms, code responses monthly, and use them alongside software attribution.
- [102. `[ESTABLISHED]` Paid Social Geo-Holdout Lift Test](07-agent-playbooks/102-paid-social-geo-holdout-lift-test.md) — *Advanced.* Turn a paid channel off in matched regions to measure its incremental pipeline, instead of trusting platform attribution.
- [103. `[ESTABLISHED]` Branded Search Pause Test & Brand-Lift Tracking](07-agent-playbooks/103-branded-search-pause-and-lift-test.md) — *Advanced.* Measure what branded search ads add over organic results, and track branded search volume as a health metric for creation channels.
- [104. `[ESTABLISHED]` Lead Scoring → Account Scoring Migration](07-agent-playbooks/104-lead-to-account-scoring-migration.md) — *Advanced.* Move from individual lead scores to account-level engagement and fit scores, validated against past opportunities.
- [105. `[ESTABLISHED]` Monthly Marginal-CPA Budget Reallocation Loop](07-agent-playbooks/105-monthly-marginal-cpa-budget-reallocation.md) — *Expert.* Move budget each month toward the playbooks whose next dollar buys the most qualified pipeline, using triangulated measurement.
- [106. `[EXPERIMENTAL]` Lightweight Marketing Mix Model for B2B](07-agent-playbooks/106-exp-lightweight-mmm.md) — *Expert.* Build a simple, regularly updated mix model calibrated with incrementality tests, and test whether it improves budget decisions.
- [107. `[ESTABLISHED]` Waterfall Enrichment & CRM Data Hygiene](07-agent-playbooks/107-waterfall-enrichment-and-crm-data-hygiene.md) — *Basic.* Keep account and contact data accurate with multi-source enrichment, deduplication, and decay checks, because every playbook depends on it.
- [108. `[ESTABLISHED]` Creative Fatigue Monitoring & Refresh Loop](07-agent-playbooks/108-creative-fatigue-monitoring-loop.md) — *Basic.* Watch frequency, engagement decay, and cost trends per creative, and refresh before performance drops, using a library of tested hooks.

**AI-Native Experiments**
- [109. `[EXPERIMENTAL]` Synthetic Buyer Panel for Message Pre-Testing](07-agent-playbooks/109-exp-synthetic-buyer-panel-message-pretest.md) — *Advanced.* Use AI-simulated buyer personas, grounded in real interview data, to screen message variants before testing the survivors with real buyers.
- [110. `[EXPERIMENTAL]` AI-Generated Account Research Brief as an Offer](07-agent-playbooks/110-exp-ai-generated-account-research-brief-offer.md) — *Expert.* Offer target accounts a personalized, human-verified research brief (benchmarks, peer moves, options) and test whether it opens more meetings than standard outreach.
- [111. `[EXPERIMENTAL]` Consented Voice-AI Callback for Inbound Requests](07-agent-playbooks/111-exp-consented-voice-ai-inbound-callback.md) — *Expert.* Test an AI voice assistant that calls back inbound requesters who explicitly asked for a call, to qualify and book within minutes, with full disclosure and legal review.
- [112. `[EXPERIMENTAL]` AI Pre-Publish Claim & Brand Compliance Checker](07-agent-playbooks/112-exp-ai-claim-compliance-checker.md) — *Advanced.* An agent checks every ad, page, and email against the claim-evidence library and brand rules before publishing, and the test measures errors caught versus human review alone.
- [52. `[EXPERIMENTAL]` Agent-Ready Website: Machine-Readable Pricing, Docs & Product Facts](07-agent-playbooks/52-exp-agent-ready-website.md) — *Expert.* Make product facts, pricing, security, and docs easy for AI agents and assistants to read accurately, and test whether that raises accurate AI recommendations and agent-sourced traffic.
- [70. `[EXPERIMENTAL]` AI-Researched 1:1 Outbound with Human Review (AI SDR, Supervised)](07-agent-playbooks/70-exp-ai-researched-outbound-with-human-review.md) — *Advanced.* Let an AI agent research accounts and draft personalized outreach, with a human approving every message, and test against human-only outreach.

### 08. Email & Marketing Automation (`08-email-and-marketing-automation/`)
- [01. Email Program Architecture & Marketing Automation](08-email-and-marketing-automation/01-email-program-architecture-and-marketing-automation.md) — Email streams, system ownership, lifecycle stages, orchestration rules, flow building blocks, and governance.
- [02. Deliverability, Authentication & Compliance](08-email-and-marketing-automation/02-deliverability-authentication-and-compliance.md) — SPF/DKIM/DMARC, Gmail/Yahoo/Outlook sender rules, domain strategy, list hygiene, and CAN-SPAM/CASL/PECR/GDPR summaries with sources.
- [03. Cold Outreach Email Strategy](08-email-and-marketing-automation/03-cold-outreach-email-strategy.md) — **Centerpiece:** who to email, the reason to write, anatomy of a good cold email, personalization levels, asks, sequences, reply handling, volume discipline, testing, and agent rules.
- [04. Cold Email Copy Library & Teardowns](08-email-and-marketing-automation/04-cold-email-copy-library-and-teardowns.md) — Ten first-touch templates by trigger, follow-ups, subject lines, before/after teardowns, and reply templates.
- [05. Lifecycle & Nurture Email Programs](08-email-and-marketing-automation/05-lifecycle-and-nurture-email-programs.md) — Program catalog from welcome to renewal, nurture writing rules, a six-email example, and behavior branching.
- [06. Email Copywriting Standards](08-email-and-marketing-automation/06-email-copywriting-standards.md) — Five tests every email must pass, subject lines, body rules, claims, tokens, accessibility, and a pre-send QA checklist.
- [07. Email Testing & Measurement](08-email-and-marketing-automation/07-email-testing-and-measurement.md) — Why opens are unreliable, metric hierarchy by stream, A/B rules, holdouts, attribution caveats, and a weekly dashboard.
- [08. AI-Assisted Email & Agent Guardrails](08-email-and-marketing-automation/08-ai-assisted-email-and-agent-guardrails.md) — What agents may do, draft-review-send workflow, hard rules, draft QA checks, and a prompt skeleton.

### Reference Guides
- [PLAYBOOK-MAP.md](PLAYBOOK-MAP.md) — **Start here for the agent playbooks:** visual funnel map, selection decision tree, playbook handoffs, comparison matrix, and maturity sequencing.
- [GLOSSARY.md](GLOSSARY.md) — Authoritative definitions for B2B demand gen, RevOps, attribution, ABX, and PLG terminology.
- [CONTRIBUTING.md](CONTRIBUTING.md) — Contribution guidelines, internal governance, RFC workflow, and formatting standards.

---

## Core Design Principles

1. **Revenue Over Vanity Volume:** Optimize for Qualified Pipeline, Win Rate, Sales Velocity, and CAC Payback—never MQL count or lowest CPL.
2. **Respect Buyer Reality:** Separate out-of-market Demand Creation (95%) from in-market Demand Capture (5%). Never force out-of-market buyers through gated lead traps.
3. **Signals Over Static Lists:** Trigger sales and marketing choreography on verified buying-committee intent and operational triggers, not static job-title scrapes.
4. **Triangulation Over False Precision:** Combine Self-Reported Attribution, software tracking, and incrementality testing instead of pretending a 100%-accurate multi-touch model exists.
5. **Systems Over Heroics:** Every methodology pairs with an executable SOP and a copyable template so performance compounds across the entire team.
