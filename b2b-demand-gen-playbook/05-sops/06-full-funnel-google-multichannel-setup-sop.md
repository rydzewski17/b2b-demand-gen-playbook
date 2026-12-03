# SOP 06: Full-Funnel Google Ads, Multi-Channel Retargeting & Email Sync Deployment

| Metadata | Details |
| :--- | :--- |
| **Document ID** | `SOP-06` |
| **Primary Owner** | Paid Media Lead / Growth Marketing Lead |
| **Co-Owners** | RevOps Lead (sGTM, OCT, CRM Sync), Web & Design Lead (Dedicated LPs), Lifecycle / Email Lead, SDR Manager |
| **SLA Lead Time** | **12–15 business days** (Greenfield Full-Funnel Deployment) / **5 business days** (Adding a New Intent Cluster) |
| **Prerequisites** | Approved [Template 08: Multi-Channel Funnel & LP Blueprint](../06-templates/08-multichannel-funnel-and-lp-blueprint.md), Active sGTM Subdomain, CRM/MAP API Access, Approved Ad Creative Pack |
| **Last Reviewed** | `YYYY-MM-DD` (Update Quarterly) |
| **Core Objective** | Deploy an end-to-end integrated B2B acquisition system—connecting server-side conversion plumbing, dedicated message-matched landing pages, full-funnel Google Ads, cross-channel retargeting (LinkedIn/Meta/YouTube), and behavior-triggered email/sales workflows—with zero tracking leakage or wasted spend. |

---

## 1. Purpose & Non-Negotiable Architecture Rules

Launching Google Search, YouTube, LinkedIn, Meta, and Email nurture in isolation produces fragmented buyer experiences, duplicate retargeting waste against active opportunities, and blind ad bidding. This SOP sequences deployment strictly **bottom-up (Measurement -> Conversion Destination -> Capture -> Retargeting -> Lifecycle Sync)** so every paid dollar enters a verified conversion and attribution loop.

> **Hard Gate Rule:** **Zero paid campaigns may be toggled to `Enabled` until Phase 1 (Server-Side Tracking & Offline Conversion Plumbing) and Phase 2 (Dedicated Landing Pages, `< 2.0s` LCP & Message-Match QA) receive formal written sign-off from RevOps and Web/CRO Leads.**

---

## 2. End-to-End Multi-Channel Deployment Workflow

```mermaid
flowchart TD
    P0["0. Approved Funnel Blueprint\n(Template 08 + Budget & ICP Guardrails)"] --> P1["Phase 1: Backend Tracking & Plumbing\n(T-15 to T-11 Days)\nsGTM, Click-IDs, OCT, CAPI, CRM Sync"]
    P1 --> G1{"Phase 1 QA Gate:\nLive Test Event +\nCRM Fields + CAPI 200 OK?"}
    G1 -- "Fail" --> FIX1["Debug sGTM / Hidden Fields /\nOCT Mapping & Re-Test"]
    FIX1 --> G1
    G1 -- "Pass" --> P2["Phase 2: Dedicated LPs & Message-Match\n(T-10 to T-7 Days)\nIntent Variants, LCP <2s, CTA Contrast"]
    P2 --> G2{"Phase 2 QA Gate:\nLCP <2.0s + 5-Sec Scent +\nThank-You Firing?"}
    G2 -- "Fail" --> FIX2["Optimize Assets / Copy /\nForm Scheduler & Re-Test"]
    FIX2 --> G2
    G2 -- "Pass" --> P3["Phase 3: Google Ads Internal Funnel\n(T-6 to T-4 Days)\nSearch, Competitor, YouTube/DG, RLSA"]
    P3 --> P4["Phase 4: Cross-Channel Retargeting\n(T-3 to T-2 Days)\nLI/Meta/YT 14-45-90d + Suppressions"]
    P4 --> P5["Phase 5: Email Sync, Sales Alerts\n& Go-Live Verification\n(T-1 to T+2 Days)"]
    P5 --> LOOP["Bi-Weekly Optimization Loop\nSearch Terms, OCT Match, LP Telemetry,\nCreative Rotation & Pipeline Reallocation"]
```

---

## 3. Step-by-Step Operating Procedure

### Phase 1: Backend Tracking & Conversion Plumbing (`T-15` to `T-11` Business Days)
**Owner:** RevOps Lead | **Co-Owner:** Paid Media Lead | **SLA:** Complete & QA-verified by `T-11` EOD

**Inputs:** DNS access for custom tracking subdomain, Google Ads / LinkedIn / Meta ad account admin access, CRM/Warehouse Reverse ETL credentials, [Template 05: UTM & Campaign Taxonomy](../06-templates/05-utm-and-campaign-taxonomy.md).
**Outputs:** Verified sGTM endpoint, working first-party attribution persistence, live OCT/CAPI pipelines, and synced dynamic CRM audiences.

#### Phase 1 Execution Checklist
- [ ] **Custom First-Party sGTM Subdomain:** Provision `metrics.[yourdomain].com` (CNAME/A-record pointing to sGTM host such as Stape or Cloud Run) with valid SSL certificate so attribution cookies are set first-party and avoid Safari ITP 7-day JS truncation.
- [ ] **Consent Mode v2 & CMP Wiring:** Connect Consent Management Platform (OneTrust/Cookiebot/Osano) to GTM/sGTM; verify `ad_storage`, `analytics_storage`, `ad_user_data`, and `ad_personalization` signals update accurately on opt-in and opt-out.
- [ ] **Multi-Page UTM & Click-ID Persistence Script:** Deploy first-party cookie (`90-day TTL`, `SameSite=Lax; Secure`) + `localStorage` fallback capturing `utm_source`, `utm_medium`, `utm_campaign`, `utm_content`, `utm_term`, `gclid`, `gbraid`, `wbraid`, `li_fat_id`, `fbclid`, `landing_page_url`, and `initial_referrer`.
  - Confirm `first_touch_*` fields are **write-once** (never overwritten).
  - Confirm `last_touch_*` and click IDs overwrite only on new campaign entries (never cleared by internal page navigation).
- [ ] **Hidden Form Field Hydration & UUID `event_id`:** Map all persisted attribution parameters plus a dynamically generated UUID `event_id` into hidden inputs on every landing page form and core site `/demo` form; confirm clean 1:1 field mapping to CRM Lead/Contact records.
- [ ] **Google Ads Enhanced Conversions & Offline Conversion Import (OCT):**
  - Enable **Enhanced Conversions for Web** (via sGTM with normalized SHA-256 email) and **Enhanced Conversions for Leads / OCT**.
  - Configure automated daily (or hourly) CRM/Warehouse Reverse ETL uploads to Google Ads for `CRM_SAL_Qualified`, `CRM_SQO_Created` (passing predicted pipeline value), and `CRM_Closed_Won` (actual ARR) keyed by `gclid`/`gbraid`/`wbraid` + hashed email.
  - Set soft micro-events (`scroll_50`, `button_click`) strictly to `Secondary (Observation)`—**never `Primary`**.
- [ ] **LinkedIn CAPI & Meta CAPI Server-Side Integration:**
  - Wire server-side conversion events via sGTM and/or Reverse ETL (Hightouch/Census/HubSpot native) for `form_submit_declared_intent`, `meeting_booked`, and `crm_sqo_created`.
  - Pass identical `event_id` in both client pixel and server CAPI payloads to guarantee exact deduplication; verify SHA-256 PII normalization (lowercase, trimmed, E.164 phone).
- [ ] **CRM Dynamic Audience & Suppression Sync Verification:** Connect CRM/Warehouse dynamic lists to Google Customer Match, LinkedIn Matched Audiences, and Meta Custom Audiences (minimum daily refresh):
  - *Inclusion Lists:* Target ICP Account List (Tier 1/2), Closed-Lost Re-Engagement (>6 months), Active Marketing Engaged non-opps.
  - *Hard Suppression Lists:* Active Customers, Open Sales Opportunities, Recent Demo Submitters (<30d), Competitors, Internal Employees, Disqualified/Sub-ICP leads.

#### Phase 1 QA Gate (Mandatory Sign-Off)
- [ ] In a clean incognito browser, visit a staging LP with synthetic parameters (`?utm_source=google&utm_medium=paid-search&utm_campaign=qa-test&gclid=test_qa_gclid_001&li_fat_id=test_qa_li_001&fbclid=test_qa_fb_001`).
- [ ] Click to a second internal page, return to the LP, and submit using `qa+funnel-YYYYMMDD@yourdomain.com`.
- [ ] Confirm: (1) sGTM Preview shows exactly **1** event fired per platform, (2) Meta/LinkedIn confirm deduplicated server receipt (`200 OK`), (3) CRM record contains all 5 UTMs + all Click IDs + SRA field, (4) test record enters the exact Child CRM Campaign, and (5) simulated OCT payload validates cleanly without schema errors.

---

### Phase 2: Dedicated Landing Page & Message-Match Build (`T-10` to `T-7` Business Days)
**Owner:** Web & Design Lead | **Co-Owner:** Head of Demand Gen / PMM | **SLA:** Live on production URLs & QA-signed by `T-7` EOD

**Inputs:** Copy, visual tokens, and wireframe blocks from [Template 08](../06-templates/08-multichannel-funnel-and-lp-blueprint.md); methodology rules from [End-to-End Conversion Engineering](../03-core-methodologies/10-landing-pages-tracking-and-message-match.md).
**Outputs:** Published, fast-loading, message-matched LP variants mapped 1:1 to every campaign intent cluster.

#### Phase 2 Execution Checklist
- [ ] **Intent-Cluster LP Variant Provisioning:** Build dedicated canonical URLs (`/lp/[intent-cluster]`) for every distinct campaign theme—never route paid capture ads to the homepage:
  - Non-Brand Core Pain / Solution LP (Z-Pattern capture hero, zero top-nav leakage).
  - Competitor Comparison LP (`/compare/[competitor]`—honest trade-off box, factual comparison table, switcher proof, migration timeline).
  - Cold YouTube / Paid Social LP (problem-aware hook, interactive tour/calculator/diagnostic offer, 0–2 field friction).
  - Warm Retargeting Proof LP (skips introductory fluff, leads with ROI proof, role-based business case tabs, interactive sandbox, direct booking).
- [ ] **Message-Match & Copy Audit:** Verify exact lexical mirror between top ad headlines/keywords and LP `H1` + first 10 words of subhead; confirm every headline claim is paired within 1 scroll with verifiable proof (named customer metric, annotated product UI, or security certification).
- [ ] **Visual Hierarchy, Color Isolation & Contrast QA:**
  - Verify WCAG AA/AAA text contrast (`>= 4.5:1` body, `>= 7.0:1` primary CTA text-to-fill).
  - Confirm **Single Dominant CTA Color Isolation**—primary button hex token is not diluted across decorative icons, badges, or nav accents.
  - Confirm **Product-UI-First visuals** (annotated real product screenshots or live interactive tour—zero generic stock photography or abstract 3D blobs).
  - Confirm monochrome ICP logo strip + compliance badges (`SOC 2`, `ISO`, `GDPR`) sit immediately beneath hero CTA/form.
- [ ] **Form Friction, SRA & Instant Scheduler Setup:**
  - Cap Declared Intent forms at `3–4 visible fields` backed by real-time domain enrichment (`Work Email`, `Full Name`, mandatory open-text SRA `"How did you hear about us?"`, optional `"Top Goal"`).
  - Embed live AE calendar modal (Chili Piper / RevenueHero / Default) directly post-submit for qualified ICP leads, with graceful self-serve deflection for sub-ICP submitters.
- [ ] **Core Web Vitals & Speed Hardening:**
  - Compress all hero images to WebP/AVIF with explicit width/height attributes (`CLS < 0.1`).
  - Preload hero font & LCP image; defer non-critical scripts (chat widgets, heatmaps, secondary embeds) until user interaction or `idle`.
  - Verify zero redirect chains (`http -> https` or trailing-slash hops) that slow load or strip `gclid`/UTMs.
- [ ] **Dedicated Confirmation / Thank-You URL & Conversion Firing:** Confirm form submission triggers either a dedicated confirmation state/URL (`/thank-you/demo-requested`) or verified dataLayer push firing `form_submit_declared_intent` **exactly once** (refreshing the thank-you page must NOT re-fire conversion tags).

#### Phase 2 QA Gate (Mandatory Sign-Off)
- [ ] Google PageSpeed Insights / Lighthouse passes **`LCP < 2.0s`** on both Desktop and 4G Mobile throttling (`CLS < 0.1`, `INP < 200ms`).
- [ ] Mobile viewport check (`390x844` iOS & Android): H1, primary value line, and form/CTA visible cleanly without horizontal overflow or overlapping cookie/chat widgets.
- [ ] 5-second blink test passed by a reviewer outside the marketing team against the live ad preview.

---

### Phase 3: Google Ads Internal Funnel Build (`T-6` to `T-4` Business Days)
**Owner:** Paid Media Lead | **Co-Owner:** RevOps Lead | **SLA:** Built, paused, and peer-audited by `T-4` EOD

**Inputs:** Keyword/intent clusters, competitor list, YouTube video creative assets, verified LP URLs, CRM Customer Match lists.
**Outputs:** Segmented Google Ads account architecture isolating high-intent capture, competitor defense/conquest, demand generation video, and remarketing layers.

#### Phase 3 Execution Checklist
- [ ] **Campaign Segmentation (Strictly Separated Budgets & KPIs):**
  1. `Search — Brand Defense` (Exact match only; low dedicated budget cap; monitor impression share and brand CPC inflation).
  2. `Search — Non-Brand High-Intent Capture` (Split by product/pain cluster using tight Single-Theme Ad Groups [STAGs] with **Exact** and tightly controlled **Phrase** match—never mix Broad Match in the same campaign without proven value-based OCT bidding).
  3. `Search — Competitor Conquest / Comparison` (Strict CPC cap; dedicated `/compare/[competitor]` LP per ad group; never use competitor trademark inside Dynamic Keyword Insertion).
  4. `YouTube & Demand Gen — Problem-Aware Creation` (In-stream skippable & In-feed video targeting Custom Intent segments built from high-converting search keywords + competitor URLs + Lookalike/Customer Match ICP lists; strictly capped frequency `3/week`).
  5. `Search — RLSA & Customer Match Layer` (Apply CRM Target Account Lists + 90-day high-intent site visitors in `Observation` mode across Non-Brand campaigns for bid insight, plus optional dedicated `Targeting` RLSA campaign for broader category terms reserved strictly for warm ICP visitors).
- [ ] **Ad Copy & Extension Hygiene:**
  - Write Responsive Search Ads (RSAs) with pinned Position 1/2 headlines only where message-match/compliance requires it; pair exact LP promise, quantified outcome, and ICP qualifier (`"Built for 200+ Employee RevOps Teams"`) to deter off-ICP clicks *before* paying for the click.
  - Attach sitelinks (matching high-intent anchors like `Pricing`, `Interactive Tour`, `Security`, `Customer ROI`), callouts, and structured snippets.
- [ ] **Network, Geo & Device Controls:**
  - **Disable** `Search Partners` and `Display Network` expansion on all Search campaigns.
  - Set Location Options strictly to **`Presence: People in or regularly in your targeted locations`** (ban `Presence or interest`).
  - Disable Google's `Auto-Apply Recommendations` for keyword additions, broad match upgrades, and budget increases.
- [ ] **Master Negative Keyword Lists (Shared Library):** Apply 5 mandatory negative lists prior to launch:
  - `Neg_Careers_Jobs` (`salary`, `jobs`, `careers`, `intern`, `hiring`, `glassdoor`, `resume`)
  - `Neg_Free_Academic` (`free`, `open source`, `github`, `template pdf`, `definition`, `wikipedia`, `student`, `course`)
  - `Neg_Support_Login` (`login`, `sign in`, `customer service`, `phone number`, `status page`, `down`, `api docs`)
  - `Neg_Competitor_Support` (`[competitor] login`, `[competitor] support`, `[competitor] outage`, `[competitor] pricing refund`)
  - `Neg_Off_ICP_Industries` (B2C/consumer modifiers, solo/personal use terms)
- [ ] **UTM Tracking Template:** Configure account-level or campaign-level Final URL Suffix enforcing [Template 05](../06-templates/05-utm-and-campaign-taxonomy.md) with dynamic `{keyword}` and `{matchtype}` capture.
- [ ] **Bid Strategy Gating Enforcement:** Select initial bid strategy strictly based on trailing 30-day qualified conversion volume per campaign/portfolio:

| Trailing 30-Day Qualified Volume (Per Bid Portfolio) | Mandatory Bid Strategy | Optimization Conversion Action | Guardrail Rule |
| :--- | :--- | :--- | :--- |
| **`0 – 14` conversions/mo** (Greenfield / Niche Enterprise) | **Manual CPC** or **Max Clicks with Strict Max CPC Cap** | Track `form_submit` + `CRM_SQO` in reporting (no automated bidding yet) | Prevent Smart Bidding from hallucinating on <15 data points |
| **`15 – 29` conversions/mo** (Early Ramp) | **Maximize Conversions** (with optional portfolio Max CPC ceiling) | `meeting_booked` or `crm_sal_accepted` (fallback: `form_submit_declared_intent`) | Audit Search Terms 3x/week; graduate only after ICP Match Rate `>= 65%` |
| **`30 – 50+` qualified conversions/mo** (Mature) | **Target CPA (tCPA)** | `crm_sal_accepted` or `crm_sqo_created` (via OCT) | Set initial tCPA within +/-15% of trailing 30-day actual; avoid >20% budget swings |
| **`50+` SQOs/mo with ACV Variance** (Scale) | **Maximize Conversion Value / tROAS (Value-Based Bidding)** | `crm_sqo_created` weighted by predicted ACV/ICP tier via OCT | Re-calibrate value weights quarterly against Closed-Won ARR |

---

### Phase 4: Cross-Channel Retargeting & Exclusions (`T-3` to `T-2` Business Days)
**Owner:** Paid Media Lead | **Co-Owner:** RevOps Lead | **SLA:** Built, exclusions verified, and paused ready for launch by `T-2` EOD

**Inputs:** First-party sGTM/pixel audiences, synced CRM suppression lists, tiered retargeting creative pack (video, carousels, Thought Leader Ads, proof statics).
**Outputs:** Coordinated 14/45/90-day retargeting waterfall across LinkedIn, Meta, and YouTube with zero overlap or customer waste.

#### Phase 4 Execution Checklist
- [ ] **3-Tier Recency Waterfall Construction (Mutual Exclusion Enforced):** Build mutually exclusive audience windows across **LinkedIn**, **Meta**, and **YouTube** (e.g., Tier 2 explicitly excludes Tier 1; Tier 3 explicitly excludes Tier 1 & Tier 2):

| Retargeting Tier | Recency Window | Audience Entry Qualification | Channels Active | Creative & Offer Strategy | Frequency Cap |
| :--- | :---: | :--- | :--- | :--- | :---: |
| **Tier 1 — Hot** | **`0 – 14 Days`** | High-intent URL visitors (`/pricing`, `/demo`, `/compare/*`, Paid Search LPs) + interactive tour completers | LinkedIn + Meta + YouTube | Direct objection crushers, 60s product UI walkthrough, switcher proof, instant calendar/sandbox CTA -> **Retargeting Proof LP** | `<= 3 imp / wk / channel` |
| **Tier 2 — Warm** | **`15 – 45 Days`** | Core product/blog/use-case visitors, YouTube `50%+` video viewers, LinkedIn `50%+` video / TLA engagers | LinkedIn + Meta + YouTube | Quantified ICP case studies, executive Thought Leader Ads (TLAs), G2 comparison cards, ROI calculator | `<= 2 imp / wk / channel` |
| **Tier 3 — Air-Cover / Nurture** | **`46 – 90 Days`** | Engaged ICP target accounts, CRM Marketing Engaged (unconverted), event/webinar attendees | LinkedIn (Firmographic-Filtered) + YouTube | Category POV, benchmark reports, live workshop invites, customer video testimonials | `<= 1–2 imp / wk / channel` |

- [ ] **Mandatory Hard Dynamic Suppression Audit:** Attach **all 6 suppression lists** to every retargeting campaign across Google, LinkedIn, and Meta:
  1. `CRM_Active_Customers` (dynamic sync)
  2. `CRM_Open_Opportunities` *(exclude from standard acquisition retargeting; route only to dedicated ABX Deal-Acceleration campaign if running one)*
  3. `Converted_Demo_Last_30d` (pixel + CRM list)
  4. `Competitor_Domains_&_Employees`
  5. `Internal_Company_Employees`
  6. `Disqualified_Sub_ICP_Leads`
- [ ] **LinkedIn Firmographic Layering on Retargeting:** On LinkedIn retargeting campaigns, layer **Job Function + Seniority + Company Size (`ICP floor`)** on top of website retargeting audiences (once audience size `> 3,000` matched members) so retargeting budget never chases students, job seekers, or sub-ICP clicks that leaked from search/social.
- [ ] **Platform Wastage Switches Disabled:**
  - **LinkedIn:** Disable `LinkedIn Audience Network (LAN)` and `Enable Audience Expansion`.
  - **Meta:** Disable `Audience Network` and `Advantage+ Audience Expansion` on B2B retargeting ad sets; restrict placements to Feed, Reels, and Stories with verified safe-zone framing.
  - **YouTube:** Exclude Kids/Gaming/Mobile App placements and apply strict brand-suitability inventory filters.
- [ ] **Retargeting Budget Cap:** Keep total cross-channel retargeting spend within **15%–25%** of total paid media budget (unless high-intent search volume is very large) to prevent audience saturation and spiking frequency.

---

### Phase 5: Email & Lifecycle Synchronization, Launch & Ongoing Cadence (`T-1` to Ongoing)
**Owner:** Lifecycle / Email Marketing Lead + SDR Manager + Paid Media Lead | **SLA:** Live `T-1`; first live audit at `T+4h` and `T+48h`

**Inputs:** Verified MAP/CRM triggers, topic-specific nurture copy, SDR battlecards, Slack webhook endpoints (`#inbound-hot-leads`, `#abx-account-signals`).
**Outputs:** Synchronized email nurture tracks, real-time sales alerts for repeat high-intent visitors, and a locked bi-weekly optimization cadence.

#### Phase 5 Execution Checklist
- [ ] **Topic-Matched Automated Nurture Tracks (MAP — HubSpot / Marketo / Customer.io):**
  - Build distinct 4-touch behavioral nurture sequences triggered by **exact LP topic / UTM campaign / interactive asset consumed** (never dump paid leads into one generic newsletter):
    - *Competitor LP / Comparison Engager Track:* Email 1 (Day 0): Objective comparison summary + migration checklist; Email 2 (Day 4): Switcher customer story; Email 3 (Day 9): Architecture/security FAQ; Email 4 (Day 15): Direct 15-min migration review invite.
    - *Cold Tool / Calculator / Tour Engager Track:* Email 1 (Day 0): Instant personalized benchmark/result delivery (zero pitch); Email 2 (Day 3): Deep-dive breakdown of top lever; Email 3 (Day 8): 90s real product workflow clip; Email 4 (Day 14): Soft walkthrough invite.
    - *Declared-Intent Unbooked Rescue Track:* Instant `< 5 min` human SDR/AE outreach per [SOP 05: Lead Routing & Speed-to-Lead](./05-lead-routing-and-speed-to-lead-sop.md), backed by automated 48h/Day 5 light check-in if unbooked.
  - Enforce **Suppression Parity:** Immediately exit any contact from automated marketing nurture the second they book a meeting, enter an Open Opportunity, or reply to an SDR/AE.
- [ ] **High-Intent Repeat Returner Sales Alerts:**
  - Configure MAP/Warehouse behavioral rule: `IF Known ICP Contact OR Identified Tier-1/2 Account visits (/pricing OR /security OR /compare/* OR Paid Capture LP) >= 2 times within 14 days (OR clicks Retargeting Ad + Nurture Email within 7 days) AND has NO Open Opportunity`:
  - Fire real-time Slack alert to `#abx-account-signals` tagging the Account Owner with: Account Name, Visitor Role/Title (if known), Pages Visited + Timestamps, Referring Paid Campaign/Ad Hook, and Recommended 2-sentence context opener (aligned to [SOP 03: Signal-to-Outbound Workflow](./03-signal-to-outbound-workflow-sop.md)).
- [ ] **Sales Enablement Handoff (`T-1`):** Post 1-page Multi-Channel Funnel Battlecard in `#gtm-sales-enablement` linking live ad screenshots, LP URLs, expected objections, and exact discovery openers.
- [ ] **Go-Live Verification (`T-0` to `T+48h`):**
  - `T+4h`: Verify ad approvals, spend pacing (no runaway broad/demand-gen burn), and active impressions across Google, LinkedIn, Meta, YouTube.
  - `T+24h`: Audit first production CRM leads for 100% populated UTMs, Click IDs (`>= 92%` on consented Google clicks), SRA verbatim, instant calendar booking execution, and zero double-counted conversions.
  - `T+48h`: Review initial Search Terms report, LP bounce/scroll telemetry, and SDR qualitative lead-quality feedback.

#### Bi-Weekly Optimization & Creative Rotation Cadence (Every 14 Days)
- [ ] **Search Term Mining & Negative Sweeps (Paid Media Lead):** Export 14-day Search Terms report; negate irrelevant/off-ICP queries immediately; promote high-converting converting terms (`>= 2` qualified conversions) into dedicated Exact Match STAGs.
- [ ] **OCT / CAPI Match Rate & Pipeline Feedback Audit (RevOps Lead):** Verify Google Ads OCT upload logs show **0% fatal error rate** and **`>= 75%` match rate**; verify Meta EMQ **`>= 7.5/10`** and LinkedIn CAPI active green status.
- [ ] **Landing Page Telemetry & Session Replay Teardown (Web / CRO Lead):** Inspect LP LCP, section scroll drop-off, form-field abandonment, and watch 15 non-converting ICP replays; ship 1 prioritized LP hypothesis per cycle logged in [Template 04](../06-templates/04-experiment-brief-and-log.md).
- [ ] **Cross-Channel Retargeting Frequency & Creative Rotation (Paid Media + Creative):** Check 14-day frequency across Tier 1/2 retargeting; rotate out any ad exceeding `4.0` frequency or showing `> 25%` CTR decay using [SOP 04: Paid Creative Testing](./04-paid-creative-testing-sop.md).
- [ ] **Email Engagement & Sales Alert Feedback Loop (Lifecycle + SDR Manager):** Audit nurture reply/click-to-demo rates and SDR disposition codes on repeat-returner alerts; prune low-signal triggers and double down on high-conversion topics.

---

## 4. Escalation & Exception Handling Matrix

| Operational Failure / Exception | Immediate Containment Action | Escalation Owner | Time-to-Fix SLA |
| :--- | :--- | :--- | :---: |
| **GCLID / UTM Capture drops `< 80%`** | Audit recent LP redirects, CMP banner blocking, or script deploys; keep brand defense on, pause scaling high-CPC non-brand until fixed. | RevOps Lead + Web Lead | **< 4 hours** |
| **Conversion Double-Firing (Client + CAPI)** | Check `event_id` parity in sGTM Preview and Events Manager; pause Smart Bidding bid-target edits until deduplication confirmed so algorithm is not poisoned. | RevOps Lead | **< 2 hours** |
| **LP Load Speed regresses `> 3.0s` LCP or Form Breaks** | **Immediately pause all paid ad sets pointing to affected LP**; alert `#demand-gen-ops`; roll back latest CMS/script push. | Paid Media Lead + Web Lead | **< 30 minutes** |
| **Off-ICP Lead Surge (`> 35%` disqualified in 48h)** | Audit Search Terms, confirm Search Partners/Audience Expansion disabled, tighten LinkedIn firmographics, add explicit ICP qualifier to LP H1 & Ad Copy. | Paid Media Lead | **< 4 hours** |
| **CRM Suppression Sync Fails (Customers seeing ads)** | Manually upload fresh CSV suppression lists to Google/LinkedIn/Meta immediately while RevOps repairs Reverse ETL / API token. | Paid Media Lead + RevOps Lead | **< 4 hours** |
| **Unbooked Hot Leads Breaching `< 5 min` SLA** | Trigger backup AE/SDR round-robin queue; verify Slack webhook & instant calendar availability slots. | SDR Manager + RevOps Lead | **< 1 hour** |

---

## Related Playbooks & Templates

- [End-to-End Conversion Engineering: Landing Pages, Design/Color/Tone & Server-Side Tracking](../03-core-methodologies/10-landing-pages-tracking-and-message-match.md)
- [Paid Media Architecture & Creative Strategy](../03-core-methodologies/04-paid-media-architecture.md)
- [CRO & Split-Funnel Conversion Architecture](../03-core-methodologies/06-cro-and-conversion-architecture.md)
- [Multi-Channel Paid Funnels & Orchestration](../03-core-methodologies/08-multi-channel-paid-funnels-and-orchestration.md)
- [High-Traffic B2B Acquisition Engines](../03-core-methodologies/09-high-traffic-b2b-acquisition-engines.md)
- [Signal-Based GTM & ABX](../03-core-methodologies/02-signal-based-gtm-and-abx.md)
- [Hybrid Attribution Framework](../04-measurement-and-analytics/01-hybrid-attribution-framework.md)
- [SOP 02: Campaign Launch & QA](./02-campaign-launch-and-qa-sop.md)
- [SOP 03: Signal-to-Outbound Workflow](./03-signal-to-outbound-workflow-sop.md)
- [SOP 04: Paid Creative Testing](./04-paid-creative-testing-sop.md)
- [SOP 05: Lead Routing & Speed-to-Lead](./05-lead-routing-and-speed-to-lead-sop.md)
- [Template 05: UTM & Campaign Taxonomy](../06-templates/05-utm-and-campaign-taxonomy.md)
- [Template 08: Full-Stack Multi-Channel Funnel, Landing Page & Tracking Blueprint](../06-templates/08-multichannel-funnel-and-lp-blueprint.md)
