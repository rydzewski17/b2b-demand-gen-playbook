# Template 08: Full-Stack Multi-Channel Funnel, Landing Page & Tracking Blueprint

| Document Metadata | Fill In |
| :--- | :--- |
| **Funnel / Initiative Name** | `[e.g., 2026-Q3-NA-SOC2-Automation-Full-Funnel]` |
| **Document Owner (DRI)** | `[Demand Gen / Growth Lead Name]` |
| **Cross-Functional Owners** | `Paid Media: [Name] \| Web/Design: [Name] \| RevOps: [Name] \| Lifecycle: [Name] \| Sales/SDR: [Name]` |
| **Target Launch Date** | `[YYYY-MM-DD]` *(Requires minimum 12–15 business days per SOP 06)* |
| **Parent CRM Campaign** | `[e.g., 2026-Q3-Global-SOC2-Automation-Funnel]` |
| **Status** | `[Draft / In Review / QA In Progress / Approved for Launch]` |

> **How to Use This Template:** Copy this blueprint into Notion, Confluence, or Google Docs before building a single ad, landing page, or pixel. This single sheet binds **unit economics, positioning, visual design tokens, landing page wireframes, multi-channel targeting, retargeting suppressions, and server-side tracking contracts** into one source of truth—preventing post-click scent breaks and tracking drift across teams. Pair directly with [Methodology 10](../03-core-methodologies/10-landing-pages-tracking-and-message-match.md) and [SOP 06](../05-sops/06-full-funnel-google-multichannel-setup-sop.md).

---

## 1. Funnel Header & Unit Economics Guardrails

*Establish hard financial guardrails before spending \$1 so optimization and kill decisions stay objective.*

| Economic Parameter | Target / Guardrail | Calculation / Notes |
| :--- | :--- | :--- |
| **GTM Motion & ACV Band** | `[e.g., Mid-Market Sales-Led / $45K Avg. ACV]` | `[See Motion Selection Matrix]` |
| **Target ICP Segment & Geo** | `[e.g., 200–2,000 emp SaaS & FinTech, US/CA/UK]` | `[Primary Buying Committee Roles]` |
| **Total Monthly Media Budget** | `[$___ / month]` | `[Split: ___% Capture / ___% Creation / ___% Retargeting]` |
| **Max Blended CPC Ceiling** | `[$___]` *(Search Non-Brand: `$___` / Competitor: `$___`)* | `[Derived from ACV × Win Rate × SQL Rate]` |
| **Target Landing Page CVR** | `[Capture LP: ___% \| Cold LP: ___% \| Retargeting LP: ___%]` | `[Directional floor before CRO pause]` |
| **Target ICP Match Rate (%)** | `[>= ___% of form submits]` *(Recommended floor: `>= 65%`)* | `[Measured via real-time enrichment + SDR accept]` |
| **Target Cost per SQO (CP-SQO)** | `[$___]` | `[Must keep CAC Payback <= ___ months]` |
| **Target Pipeline-to-Spend Ratio** | `[___x within 90 days]` *(Typical target: `4x–8x`)* | `[Sourced + Verified Influenced/SRA]` |
| **14-Day Leading Kill / Pivot Gate** | `[e.g., Pause ad/LP if ICP Match < 45% or LP CVR < 3% after 250 clicks]` | `[Prevents silent budget bleed]` |
| **45-Day Pipeline Scale Gate** | `[e.g., Scale +25% budget if CP-SQO <= $___ and Instant Book >= 65%]` | `[Requires OCT SQO verification]` |

---

## 2. Positioning, Value Proposition, Messaging & Tone Spec

*Every headline, ad hook, LP block, and email sequence in this funnel must inherit directly from this section.*

### 2.1 Core Value Proposition & Voice-of-Customer (VoC) Input
- **Primary Buyer Persona(s):** `[e.g., VP of Security (Champion), Staff DevOps Eng (Technical Evaluator), CFO (Economic Buyer)]`
- **Verbatim VoC Pain Quote (from Gong/G2/Calls):** `"[Paste exact buyer phrasing describing the status-quo bottleneck]"`
- **Core Value Prop Formula (`Action + Bottleneck + Quantified Outcome + Without Fear`):**
  > `"[Action Verb] [Concrete Bottleneck] to [Quantified Time/Cost/Risk Outcome]—without [Primary Buyer Objection/Fear]."`
- **Primary Differentiated Mechanism (Why Us vs. Status Quo / Incumbent):** `[1–2 concrete sentences on architectural advantage—zero vague buzzwords]`

### 2.2 Claim-to-Proof Pairing Table
*Rule: Zero unsubstantiated claims. Every headline or bullet claim must pair with hard verifiable evidence within 1 viewport scroll.*

| # | Core Claim (Used in Ads & LP) | Mandatory Verifiable Proof Asset | Where Placed on LP |
| :---: | :--- | :--- | :--- |
| **1** | `[e.g., Cut audit prep from 12 weeks to 10 days]` | `[Named Customer Case Study: Acme Corp + exact metric]` | `[Block 1 Subhead + Block 5 Proof Card]` |
| **2** | `[e.g., Native read-only setup in < 45 minutes]` | `[Annotated UI screenshot of OAuth setup + connector grid]` | `[Block 4 Workflow UI + Block 6 Integrations]` |
| **3** | `[e.g., Enterprise-ready governance & zero retention]` | `[SOC 2 Type II, ISO 27001, HIPAA badges + Trust Center link]` | `[Block 2 Trust Bar + Block 7 FAQ]` |
| **4** | `[e.g., Switch from LegacyTool with zero downtime]` | `[3-step migration schematic + verified G2 switcher quote]` | `[Competitor LP Blocks 4 & 5]` |

### 2.3 Persona Tone Calibration & Anti-Jargon Rules
- **Tone Attributes (Pick 3):** `[e.g., Pragmatic, Architecturally Direct, Quantified — Zero Marketing Hype]`
- **Reading Level & Sentence Cap:** `[Concise; max 2–3 lines per paragraph; scannable left-aligned metrics]`
- **Say This / Never Say This Table:**

| Never Say (Banned Cliché) | Say This Instead (Specific & Falsifiable) |
| :--- | :--- |
| `[e.g., "AI-powered end-to-end platform"]` | `[e.g., "Automated continuous evidence sync across AWS, GitHub, and Okta"]` |
| `[e.g., "Seamless integration"]` | `[e.g., "2-way native OAuth sync configured in 15 minutes with zero custom scripts"]` |
| `[e.g., "Request a Demo"]` | `[e.g., "Book a 20-Min Live Stack Walkthrough (No Slide Decks)"]` |

### 2.4 Top 5 Buyer Objections & Pre-Emption Microcopy

| Unspoken Buyer Objection | Exact Pre-Emption Copy / Asset | Placement |
| :--- | :--- | :--- |
| **1. "Will this be a pushy SDR interrogation?"** | `"[Pick a live 20-min slot with a Solutions Engineer on the next screen]"` | `[Directly below primary form CTA]` |
| **2. "How heavy is the IT / engineering lift?"** | `"[Read-only connector; median deployment takes < 1 hour of ops time]"` | `[Block 4 + Block 6]` |
| **3. "Will this pass InfoSec / Procurement?"** | `"[SOC 2 Type II, ISO 27001, SAML SSO, US/EU data residency]"` | `[Block 2 Trust Strip + FAQ]` |
| **4. "Is pricing a hidden 6-figure surprise?"** | `"[Starting at $X/yr; transparent usage tiers with zero surprise overages]"` | `[Block 6 / FAQ / Pricing Anchor]` |
| **5. "What if migrating breaks current workflows?"** | `"[Parallel-run validation + dedicated migration engineer included]"` | `[Competitor LP + FAQ]` |

---

## 3. Visual Design, Color & Typography Token Contract

*Lock visual tokens before page build. Enforce Single Dominant CTA Color Isolation so the conversion button owns visual focus.*

### 3.1 Color Token & Contrast Specification

| Token Role | Hex Value | Screen Share | Functional Usage Rule | Contrast Ratio Verified |
| :--- | :---: | :---: | :--- | :---: |
| **Canvas Background** | `[#FFFFFF or #090D16]` | `55%–65%` | Primary page canvas; maximize breathing room | `N/A (Base)` |
| **Elevated Card / Form Surface** | `[#F8FAFC or #131B2E]` | `15%–20%` | Form container, comparison rows, proof cards | `[Border >= 3.0:1]` |
| **Primary Ink (Headlines/Body)** | `[#0F172A or #F8FAFC]` | `10%–15%` | H1, H2, body text, form labels | `[>= 7.0:1 verified]` |
| **Muted / Secondary Ink** | `[#475569 or #94A3B8]` | `5%–8%` | Subheads, microcopy, metadata, footnotes | `[>= 4.5:1 verified]` |
| **Structural Brand Accent** | `[#______]` | `5%–8%` | Eyebrow tags, UI chart highlights, dividers (**NOT primary CTA**) | `[>= 3.0:1]` |
| **Isolated Primary CTA Fill** | **`[#______]`** | **`1%–3%`** | **RESERVED EXCLUSIVELY for Primary Submit / Book CTAs & Active Input Ring** | `[>= 3.0:1 vs. card]` |
| **Primary CTA Hover Fill** | `[#______]` | — | Distinct tactile hover/focus state | `[>= 7.0:1 with CTA text]` |
| **Primary CTA Label Ink** | `[#FFFFFF or #0F172A]` | — | Crisp legibility inside primary button | **`[>= 7.0:1 verified]`** |
| **Semantic Proof / Warning** | `[Success: #______ \| Alert: #______]` | `< 2%` | Verified savings/compliance checks & inline form validation errors | `[>= 4.5:1]` |

### 3.2 Typography, Layout & Visual Proof Manifest
- **Font Pairing:** `Headlines: [e.g., Plus Jakarta Sans / Inter Bold] | Body: [e.g., Inter Regular] | Monospace Metrics/Code: [e.g., JetBrains Mono]`
- **Type Scale:** `H1: [40–52px desktop / 30–36px mobile] | H2: [28–34px] | Body: [16–18px, max-width 62ch] | Form Microcopy: [13–14px]`
- **Primary Scanning Pattern:** `[Z-Pattern (Search Capture Hero) / F-Pattern (Comparison & Proof Blocks)]`
- **Navigation Policy:** `[Top Mega-Menu Stripped? YES — Brand Logo + 1 Trust Pill Only]`
- **Performance Budget:** `LCP < 2.0s (Mobile & Desktop) | CLS < 0.1 | INP < 200ms`
- **Product-UI-First Asset Manifest (Zero Generic Stock Photos):**
  - *Hero Visual:* `[Annotated real product UI frame / 30s looping workflow clip / Interactive tour embed — link Figma/asset URL]`
  - *Workflow Visuals (3 Frames):* `[1. ____ UI | 2. ____ UI | 3. ____ UI]`
  - *Micro-Trust Strip:* `[5–6 Monochrome ICP Logos @ 70% opacity + G2 Score + SOC 2/ISO Badges]`
  - *Macro-Proof Assets:* `[2–3 Named customer headshots + quantified outcome cards]`

---

## 4. Landing Page Wireframe Section-by-Section Spec

*Fill one spec table per dedicated LP variant (duplicate this section for Search Capture, Competitor Comparison, Cold Social, and Retargeting Proof LPs).*

- **LP Variant ID & Canonical URL:** `[e.g., lp-search-soc2-v1 — https://yourdomain.com/lp/soc2-automation]`
- **Target Traffic Temperature:** `[High-Intent Search / Competitor / Cold Social-YT / Warm Retargeting / Partner]`

| Section Block | Message-Match & Copy Draft | Visual / Interactive Asset | UX / CRO Guardrail |
| :--- | :--- | :--- | :--- |
| **Block 1: Above-the-Fold Hero & Primary Capture** | **Eyebrow:** `[ICP Qualifier]` **H1:** `[Exact Keyword/Ad Hook Mirror]` **Subhead:** `[Quantified outcome + mechanism]` **3 Bullets:** `[What happens in walkthrough/offer]` | `[Right Column: Elevated Form Card (3–4 visible fields + Mandatory SRA + Isolated CTA) OR Annotated UI Frame for Cold LP]` | `[Zero top-nav links; CTA visible above fold on 1440px desktop & 390px mobile; expectation microcopy under button]` |
| **Block 2: Micro-Trust & Proof Bar** | `[e.g., "Trusted by 250+ FinTech & SaaS Security Teams • 4.9/5 on G2"]` | `[5–6 Monochrome ICP logos + SOC 2 / ISO / GDPR badges]` | `[Neutralizes submit anxiety immediately; keep logos grayscale]` |
| **Block 3: Problem Agitation / Status-Quo Contrast** | **H2:** `[Quantify cost of manual status quo vs. automated state]` | `[Side-by-side Before vs. After workflow schematic]` | `[Use real VoC language; highlight time/risk delta on left edge]` |
| **Block 4: Product Workflow / Annotated UI Proof** | **H2:** `[3 concrete capabilities mapped to search/ad intent]` | `[3 cropped high-DPI annotated product screenshots OR embedded Navattic/Storylane interactive tour]` | `[Click-to-zoom or interactive; pair each capability with 1 proof metric]` |
| **Block 5: Quantified Customer Proof / Comparison Matrix** | **H2:** `[Flagship ICP outcome OR Objective "Us vs. Competitor" table]` | `[Customer headshot + title + 3 bold metric callouts OR factual trade-off comparison grid]` | `[No fake green-check walls; include honest fit criteria on competitor pages]` |
| **Block 6: Stack Integrations, Security & Onboarding** | **H2:** `[Native stack fit + 14-day onboarding roadmap]` | `[Integration logo grid (CRM/Cloud/ERP) + Week 1–4 deployment timeline]` | `[De-risks IT lift and InfoSec objections before buyer bounces]` |
| **Block 7: Objection-Crushing FAQ Accordion** | `[5–6 crisp Q&As: Pricing structure, implementation hours, security/SSO, migration, contract terms]` | `[Clean expandable accordion — zero walls of text]` | `[Answers every CFO/IT blocker transparently]` |
| **Block 8: Final CTA + Confirmation / Live Scheduler** | **Final Band:** `[Restate core outcome + CTA]` **Post-Submit State:** `[Instant AE Calendar Modal + 3-bullet call agenda + tailored confirmation email]` | `[Chili Piper / RevenueHero / Default live calendar embed]` | `[Qualified ICP -> Instant AE calendar; Sub-ICP -> Self-serve sandbox/tour; thank-you fires conversion ONCE]` |

---

## 5. Channel & Audience Segmentation Architecture Table

*Unifies paid capture, demand creation, email nurture, and SDR activation into one synchronized architecture.*

```mermaid
flowchart LR
    YT["YouTube / Demand Gen &\nPaid Social Creation\n(Cold ICP Pain)"] --> LP1["Cold Tool / Tour LP\n(0-2 Fields + Pixel Seed)"]
    GS["Google Search Capture\n(Exact/Phrase + Competitor +\nRLSA Customer Match)"] --> LP2["Dedicated Capture /\nCompetitor LP\n(3-4 Enriched Fields + SRA)"]
    LP1 --> RT["Cross-Channel Retargeting\n(LinkedIn / Meta / YouTube\n14-45-90d Tiers)"]
    LP2 -- "Non-Converter" --> RT
    RT --> LP3["Retargeting Proof LP\n(ROI + Sandbox + Direct Book)"]
    LP1 -- "Engaged Email" --> EM["MAP Topic Nurture\n(4-Touch Behavioral Track)"]
    EM -- "Repeat Return Signal" --> SDR["SDR Signal Alert\n(#abx-account-signals)"]
    LP2 -- "Declared Intent" --> BOOK["Instant AE Calendar /\n<5 Min Rescue -> CRM SQO"]
    LP3 -- "Declared Intent" --> BOOK
```

| Channel & Funnel Stage | Audience / Keyword / Trigger Definition | Ad Format & Core Hook Angle | Dedicated LP URL & UTM String (`Template 05`) | Bidding / Cadence Strategy | Monthly Budget / Volume Target | Primary KPI |
| :--- | :--- | :--- | :--- | :--- | :---: | :--- |
| **Google Search — Brand Defense** | `[Exact brand terms only; negative support/login]` | `[RSA: Core positioning + Pricing/Demo sitelinks]` | `[URL + utm_source=google&utm_medium=paid-search&utm_campaign=...]` | `[Manual CPC / Target Imp Share <=85%]` | `[$___ / mo]` | `[CP-SQO & Imp Share]` |
| **Google Search — Non-Brand Capture** | `[Exact & tight Phrase STAGs per core pain cluster; Search Partners OFF]` | `[RSA: Exact query mirror + quantified ROI + ICP qualifier]` | `[Dedicated Capture LP + {keyword} macro]` | `[Per SOP 06 Volume Gate: Manual -> Max Conv -> tCPA/tROAS on OCT SQO]` | `[$___ / mo]` | `[CP-SQO & ICP Match %]` |
| **Google Search — Competitor Comparison** | `[Exact/Phrase "[Competitor] alternative", "vs [Competitor]"; neg support/login]` | `[RSA: Honest switch angle + migration speed]` | `[/compare/[competitor] + UTMs]` | `[Manual CPC / Strict Max CPC Cap]` | `[$___ / mo]` | `[Switcher SQOs]` |
| **Google Search — RLSA & Customer Match** | `[CRM ICP List + 90d high-intent visitors (Observation / Broad-Term Targeting)]` | `[Proof-forward RSA tailored to returning evaluators]` | `[Retargeting Proof LP + UTMs]` | `[Observation bid insight / Dedicated tCPA]` | `[$___ / mo]` | `[Incremental SQOs]` |
| **YouTube & Demand Gen (Creation)** | `[Custom Intent (top search terms + competitor URLs) + ICP Customer Match]` | `[30–60s problem-agitation + live UI demo video]` | `[Cold Interactive Tour / Diagnostic LP + UTMs]` | `[Target CPV / Max Conv (Engaged/Demo); Freq Cap 3/wk]` | `[$___ / mo]` | `[Engaged Views & Assisted SQOs]` |
| **LinkedIn Paid (Creation + ABX)** | `[Tier 1/2 Account List + Exact Job Titles/Seniority; LAN & Expansion OFF]` | `[Exec Thought Leader Ads (TLA), Document Carousels, 45s UI Video]` | `[Zero-Click Native OR Cold Tool LP + UTMs]` | `[Manual CPC / Video Views; shift to CAPI SQO on capture]` | `[$___ / mo]` | `[Account Reach & Influenced Pipeline]` |
| **Meta Paid (Creation + Retargeting)** | `[First-party pixel + CRM ICP Custom Audiences; Audience Network OFF]` | `[9:16 & 4:5 native founder/product clips + stark contrast proof statics]` | `[Retargeting Proof LP / Cold Tour LP + UTMs]` | `[Conversions API (Deduplicated); strict placement controls]` | `[$___ / mo]` | `[Assisted & Direct CP-SQO]` |
| **Email / Lifecycle Nurture (MAP)** | `[Triggered by LP topic, calculator/tour completion, or unbooked inquiry]` | `[4-touch topic-specific behavioral track — zero generic blasts]` | `[Tailored Case Study / Sandbox / Direct AE Slot + utm_medium=email]` | `[Day 0, Day 3/4, Day 8/9, Day 14/15; auto-exit on booked/opp]` | `[100% of Path B leads]` | `[Nurture-to-Declared-Intent %]` |
| **SDR / Signal-Based Outbound** | `[Repeat visitor >=2x in 14d on /pricing or LP OR Multi-Channel Ad + Email click]` | `[Hyper-contextual 1:1 email/LI referencing exact topic/signal]` | `[Direct calendar / bespoke audit link]` | `[< 2h SLA on Tier-1 signal alert; < 5 min on unbooked demo]` | `[___ alerts / wk]` | `[Signal-to-Meeting %]` |

---

## 6. Retargeting Windows & Hard Suppression Matrix

### 6.1 Mutually Exclusive Retargeting Tiers (14 / 45 / 90 Days)
*Enforce strict tier exclusions so a Day-5 hot visitor does not simultaneously receive Day-60 top-of-funnel ads.*

| Tier & Window | Entry Audience Definition | Excluded Tiers | Active Channels | Creative Angle & Offer Destination | Freq Cap / Budget % |
| :--- | :--- | :--- | :--- | :--- | :---: |
| **Tier 1 — Hot (`0–14d`)** | `[/pricing, /demo, /compare/*, Paid Capture LPs, Tour Completers]` | `[All Hard Suppressions]` | `[LinkedIn, Meta, YouTube]` | `[Objection crusher + 60s UI walkthrough + Direct Booking -> Retargeting Proof LP]` | `[<=3/wk \| ___% of RT]` |
| **Tier 2 — Warm (`15–45d`)** | `[Product/Use-Case pages, 50%+ YT/LI Video Viewers, TLA Engagers]` | `[Tier 1 (0–14d) + Hard Suppressions]` | `[LinkedIn, Meta, YouTube]` | `[Quantified ICP Case Studies, G2 Proof, Exec TLA, ROI Calculator]` | `[<=2/wk \| ___% of RT]` |
| **Tier 3 — Air-Cover (`46–90d`)** | `[Engaged ICP Accounts, Webinar/Tool Leads, Long-Cycle Committees]` | `[Tier 1 + Tier 2 + Hard Suppressions]` | `[LinkedIn (Firmographic-Layered), YouTube]` | `[Category POV, Annual Benchmarks, Live Workshops]` | `[<=1–2/wk \| ___% of RT]` |

### 6.2 Hard Dynamic Suppression Checklist (Mandatory Across All Ad Platforms)

| Suppression List Name | CRM / Warehouse Source Filter | Sync Method & Cadence | Google Ads | LinkedIn | Meta | Verified By |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: |
| `SUPP_Active_Customers` | `[Account Status = Customer]` | `[Reverse ETL — Daily]` | `[ ]` | `[ ]` | `[ ]` | `[Initials]` |
| `SUPP_Open_Opportunities` | `[Open Opp Stage >= 1]` *(Except ABX Deal-Accel)* | `[Reverse ETL — Daily]` | `[ ]` | `[ ]` | `[ ]` | `[Initials]` |
| `SUPP_Recent_Demo_30d` | `[Declared Intent Form Submit <= 30d]` | `[Pixel + CRM — Hourly/Daily]` | `[ ]` | `[ ]` | `[ ]` | `[Initials]` |
| `SUPP_Competitors` | `[Competitor Domain List]` | `[Static + Quarterly Refresh]` | `[ ]` | `[ ]` | `[ ]` | `[Initials]` |
| `SUPP_Internal_Employees` | `[Company Email Domain + Office IPs]` | `[Static + Quarterly Refresh]` | `[ ]` | `[ ]` | `[ ]` | `[Initials]` |
| `SUPP_Disqualified_SubICP` | `[Lead Status = Disqualified / Student / <ICP Floor]` | `[Reverse ETL — Daily]` | `[ ]` | `[ ]` | `[ ]` | `[Initials]` |

---

## 7. Backend Tracking & Conversion Event Contract Table

*Engineering specification shared between RevOps, Web Engineering, and Paid Media. No campaign launches until every row is signed off.*

### 7.1 First-Party Persistence & Hidden Form Field Contract
- **sGTM Custom First-Party Subdomain:** `[https://metrics.yourdomain.com]` *(DNS CNAME + SSL Verified: `[ ] Yes`)*
- **CMP & Consent Mode v2 Provider:** `[e.g., OneTrust / Cookiebot — Default Denied in EEA/UK Verified: [ ] Yes]`
- **Persisted Cookie/localStorage -> Hidden Form -> CRM Field Mapping:**

| Parameter | Storage Method & TTL | First-Touch CRM Field (Write-Once) | Last-Touch CRM Field (Overwrite on New Paid) | Verified? |
| :--- | :--- | :--- | :--- | :---: |
| `utm_source` / `medium` / `campaign` / `content` / `term` | `[1P Server Cookie 90d + localStorage]` | `[utm_*_first_touch]` | `[utm_*_most_recent]` | `[ ]` |
| `gclid` / `gbraid` / `wbraid` | `[1P Server Cookie 90d + localStorage]` | `[gclid_first]` | `[gclid_last / gbraid / wbraid]` | `[ ]` |
| `li_fat_id` / `fbclid` / `msclkid` | `[1P Server Cookie 90d + localStorage]` | `[li_fat_id_first / fbclid_first]` | `[li_fat_id_last / fbclid_last]` | `[ ]` |
| `event_id` (UUID) & `sra_raw` (Open Text) | `[Generated per submit / Visible Form Input]` | `[initial_event_id / sra_raw]` | `[latest_event_id / sra_normalized]` | `[ ]` |

### 7.2 Master Conversion Event Contract

| Event Name | Trigger Condition | Client / Server Path | Deduplication & Required Params | Ad Platform Mapping (Google / LI / Meta + Role) | CRM / Warehouse Sync Target | QA Sign-Off (Owner + Date) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `page_view` | `[LP load]` | `[Client -> sGTM -> GA4/DW]` | `[lp_variant_id, utm_*, click_ids]` | `[Audience building only — NO bidding]` | `[Warehouse events table]` | `[Name / YYYY-MM-DD]` |
| `lp_engaged_scroll_50` | `[>=50% scroll + >=20s dwell]` | `[Client -> sGTM -> GA4/DW]` | `[lp_variant_id, section_anchor]` | `[Google/LI/Meta: Observation / RT Seed ONLY]` | `[Warehouse LP telemetry]` | `[Name / YYYY-MM-DD]` |
| `interactive_tour_step` | `[Tour step >=3 or complete]` | `[Client -> sGTM -> DW/MAP]` | `[tour_id, pct_complete]` | `[RT Seed ONLY — NO bidding]` | `[MAP Signal Stack]` | `[Name / YYYY-MM-DD]` |
| `form_start` | `[First input focus/keystroke]` | `[Client -> sGTM -> GA4/DW]` | `[form_id, field_name]` | `[CRO diagnostic ONLY — NO bidding]` | `[Warehouse CRO funnel]` | `[Name / YYYY-MM-DD]` |
| `form_submit_declared_intent` | `[Validated LP/Demo form submit]` | `[Dual: Client + sGTM CAPI + Enhanced Conv]` | `[UUID event_id + SHA-256 email/phone + click_ids]` | `[Google: Primary (Ramp) -> Secondary \| LI/Meta: CAPI Dedup Primary]` | `[CRM Lead + Child Campaign + Slack]` | `[Name / YYYY-MM-DD]` |
| `meeting_booked` | `[Confirmed live AE calendar slot]` | `[Scheduler Webhook -> sGTM/CAPI + CRM]` | `[UUID event_id + SHA-256 email + icp_tier]` | `[Google/LI/Meta: Primary Bridge Conversion]` | `[CRM Event + Member Status = Booked]` | `[Name / YYYY-MM-DD]` |
| `crm_sal_accepted` | `[Sales Accepted & ICP Verified]` | `[Warehouse Reverse ETL -> OCT / CAPI]` | `[gclid/gbraid/wbraid, li_fat_id, SHA-256 email, timestamp]` | `[Google OCT / LI CAPI / Meta CAPI: Primary]` | `[CRM Lead/Contact Status = SAL]` | `[Name / YYYY-MM-DD]` |
| `crm_sqo_created` | `[Stage-2 Qualified Opp Created]` | `[Warehouse Reverse ETL -> OCT / CAPI]` | `[click_ids, SHA-256 email, predicted_pipeline_value]` | `[Google OCT (tROAS Value-Based Gold Primary) \| LI CAPI]` | `[CRM Opp Stage 2 + Attribution Table]` | `[Name / YYYY-MM-DD]` |
| `crm_closed_won` | `[Signed Contract / ARR]` | `[Warehouse Reverse ETL -> OCT / DW]` | `[click_ids, SHA-256 email, actual_arr]` | `[Google OCT Reporting / Value Calibration]` | `[CRM Closed-Won + MMM Store]` | `[Name / YYYY-MM-DD]` |

---

## 8. Pre-Launch Go/No-Go Checklist & Formal Sign-Off

*Every checkbox below must be verified in production/staging prior to enabling paid spend (see [SOP 06](../05-sops/06-full-funnel-google-multichannel-setup-sop.md)).*

### Tracking, sGTM & CRM Gate (RevOps Lead)
- [ ] Custom sGTM subdomain (`metrics.*`) live with SSL and Consent Mode v2 passing opt-in/opt-out tests.
- [ ] Incognito multi-page test confirms UTMs + `gclid`/`gbraid`/`wbraid`/`li_fat_id`/`fbclid` + `sra_raw` populate CRM hidden fields accurately.
- [ ] Client + Server CAPI deduplication (`event_id`) confirmed—zero double-firing in Google Ads, LinkedIn, and Meta Events Manager.
- [ ] OCT upload schema validated (`200 OK`) and all 6 Hard Suppression CRM lists synced and attached across platforms.

### Landing Page, Design & CRO Gate (Web & Design Lead)
- [ ] Every ad group/channel maps 1:1 to a dedicated message-matched LP (zero homepage links for paid capture).
- [ ] PageSpeed Insights passes **`LCP < 2.0s`**, `CLS < 0.1`, `INP < 200ms` on both Mobile (4G) and Desktop.
- [ ] Color contrast (`>= 4.5:1` body, `>= 7.0:1` primary CTA) and Single Dominant CTA Color Isolation verified on desktop and mobile (`390x844`).
- [ ] Real-time enrichment, instant AE calendar modal, graceful sub-ICP deflection, and single-fire thank-you confirmation verified end-to-end.

### Paid Media Architecture Gate (Paid Media Lead)
- [ ] Google Search: Search Partners OFF, Display Expansion OFF, Geo strictly `Presence Only`, Auto-Apply Recommendations OFF, all 5 Master Negative Keyword lists attached.
- [ ] Bid strategies strictly match trailing 30-day qualified conversion volume gates (`Manual/Max Clicks` -> `Max Conv` -> `tCPA` -> `tROAS`).
- [ ] Cross-channel retargeting tiers (`0–14d`, `15–45d`, `46–90d`) have strict mutual exclusions, LAN/Audience Network OFF, and frequency caps set.

### Lifecycle Email & Sales Readiness Gate (Lifecycle Lead + SDR Manager)
- [ ] Topic-matched 4-touch behavioral nurture sequences active in MAP with instant suppression on booked meeting / open opp.
- [ ] Real-time Slack alerts active for `#inbound-hot-leads` (`< 5 min` unbooked rescue SLA) and `#abx-account-signals` (repeat returners).
- [ ] 1-Page Multi-Channel Battlecard published in `#gtm-sales-enablement` and acknowledged by SDR/AE managers.

### Formal Go/No-Go Sign-Off

| Function | Approver Name | Status (`GO / NO-GO`) | Date & Notes |
| :--- | :--- | :---: | :--- |
| **Demand Gen / Growth (DRI)** | `[Name]` | `[ ] GO / [ ] NO-GO` | `[YYYY-MM-DD]` |
| **RevOps & Measurement** | `[Name]` | `[ ] GO / [ ] NO-GO` | `[YYYY-MM-DD]` |
| **Web / Design / CRO** | `[Name]` | `[ ] GO / [ ] NO-GO` | `[YYYY-MM-DD]` |
| **Paid Media** | `[Name]` | `[ ] GO / [ ] NO-GO` | `[YYYY-MM-DD]` |
| **Lifecycle & Sales / SDR** | `[Name]` | `[ ] GO / [ ] NO-GO` | `[YYYY-MM-DD]` |

---

## Related Playbooks & Templates

- [End-to-End Conversion Engineering: Landing Pages, Design/Color/Tone & Server-Side Tracking](../03-core-methodologies/10-landing-pages-tracking-and-message-match.md)
- [Paid Media Architecture & Creative Strategy](../03-core-methodologies/04-paid-media-architecture.md)
- [CRO & Split-Funnel Conversion Architecture](../03-core-methodologies/06-cro-and-conversion-architecture.md)
- [Multi-Channel Paid Funnels & Orchestration](../03-core-methodologies/08-multi-channel-paid-funnels-and-orchestration.md)
- [High-Traffic B2B Acquisition Engines](../03-core-methodologies/09-high-traffic-b2b-acquisition-engines.md)
- [Hybrid Attribution Framework](../04-measurement-and-analytics/01-hybrid-attribution-framework.md)
- [SOP 02: Campaign Launch & QA](../05-sops/02-campaign-launch-and-qa-sop.md)
- [SOP 06: Full-Funnel Google Ads, Multi-Channel Retargeting & Email Sync Deployment](../05-sops/06-full-funnel-google-multichannel-setup-sop.md)
- [Template 01: ICP & Buying Committee Canvas](./01-icp-and-buying-committee-canvas.md)
- [Template 04: Experiment Brief & Log](./04-experiment-brief-and-log.md)
- [Template 05: UTM & Campaign Taxonomy](./05-utm-and-campaign-taxonomy.md)
- [Template 06: Marketing-Sales SLA Agreement](./06-marketing-sales-sla-agreement.md)
