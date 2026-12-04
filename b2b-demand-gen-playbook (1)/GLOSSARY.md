# B2B Demand Generation & RevOps Glossary

> Authoritative definitions used across all playbooks, SOPs, templates, and CRM/BI specifications in this repository.

---

## A

- **Advocacy Ladder:** In PB-15, an ordered set of customer asks (review, approved quote, case study, reference call, referral intro, speaker) where each rung is asked only after the customer agreed to the previous one.
- **ABM / ABX (Account-Based Marketing / Account-Based Experience):** GTM architecture that coordinates marketing, sales, and customer success around a defined set of named target accounts rather than individual leads. ABX expands traditional ABM across the entire customer lifecycle (acquisition, onboarding, expansion, advocacy) and structures execution into **1:1 (Strategic)**, **1:Few (Cluster/Vertical)**, and **1:Many (Programmatic)** tiers.
- **ACV (Annual Contract Value):** Normalized annual recurring revenue value of a customer contract, excluding one-time implementation fees.
- **Adstock:** The carryover or lagged decay effect of advertising exposure—recognizing that impressions delivered in Week 1 continue influencing buyer memory and conversions in Weeks 2–8+.
- **AEO / GEO (Answer Engine Optimization / Generative Engine Optimization):** Structuring authoritative content, original data, brand citations, and entity signals so AI search engines and LLMs (ChatGPT, Perplexity, Claude, Google AI Overviews) accurately retrieve, cite, and recommend your brand during buyer research.
- **Anti-ICP:** Explicitly documented firmographic, technographic, or operational profiles of companies that should be *excluded* from paid targeting, outbound, and sales effort due to poor fit, structural churn risk, or negative unit economics.

## B

- **Blended CAC:** Total Sales & Marketing expense (media, agencies, software, salaries, benefits) divided by total new logos acquired in the matched cohort period.
- **BOFU (Bottom of Funnel):** Content, search queries, or campaigns targeting buyers actively evaluating solutions and comparing vendors (e.g., pricing, competitor alternatives, implementation specs).
- **Buying Committee (Buying Group):** The cross-functional group of stakeholders (typically 6–11+ in mid-market/enterprise B2B) who influence or veto a purchase: **Internal Champion**, **Economic Buyer**, **Technical Evaluator**, **End Users**, and **Blockers/Procurement**.

## C

- **Content Syndication:** Paying a publisher or vendor network to distribute an asset to a filtered audience and deliver the contact details of people who download it, with recorded consent. In PB-25, syndicated contacts are validated before entering the CRM, kept in a separate nurture lane, and never routed to sales on the download alone.
- **Counted View (YouTube):** A video ad view that the platform bills or counts under its view definition: 30 seconds (or an engagement) on skippable in-stream, and 10 seconds on Shorts and in-feed. Audience lists are built from counted views, not impressions, so the definition sets who enters a pool.

- **CAC Payback Period:** Number of months of gross-margin-adjusted recurring revenue required to recover the fully loaded Customer Acquisition Cost.
- **CAPI (Conversions API):** Server-side event ingestion (Meta, LinkedIn, Google Enhanced Conversions) that sends verified CRM/conversion events directly from your server/warehouse to ad platforms, improving match quality and resisting browser cookie loss.
- **Category Entry Point (CEP):** A specific real-world trigger, pain moment, or buying situation (e.g., "failed SOC 2 audit," "missed pipeline target") that prompts a buyer to think of a product category and recall brands mentally linked to that cue.
- **Closed-Won / Closed-Lost:** Terminal CRM opportunity stages indicating a signed contract (`Closed-Won`) or an exited evaluation (`Closed-Lost`, always paired with a structured loss reason).
- **Creative-as-Targeting:** Relying on hyper-specific ad hooks, pain callouts, and visual signals to self-select the right ICP inside modern algorithmic ad platforms, rather than over-constraining delivery with tiny hyper-narrow audience filters.

## D

- **DMARC / DKIM / SPF:** Email authentication standards. SPF lists servers allowed to send for a domain; DKIM signs messages; DMARC aligns them with the visible From domain and tells receivers how to treat failures. Required by major mailbox providers for high-volume senders. See 08-email-and-marketing-automation/02.
- **Deal Gap:** In PB-24, the specific obstacle blocking an open opportunity's next stage: a missing buying-committee role, no business case, a security or IT review, a need for peer proof, or lost momentum.
- **Dark Funnel / Dark Social:** Unattributed or un-trackable buyer research and peer-sharing channels—including private Slack/Discord communities, word-of-mouth referrals, DMs, podcasts, zero-click social feeds, and anonymous multi-device browsing—that standard UTM/cookie tracking mislabels as "Direct" or "Organic Branded Search."
- **Declared Intent (Hand-Raiser):** A prospect who explicitly requests a commercial buying interaction (e.g., "Book a Demo," "Request Pricing," "Contact Sales," "Request Audit")—tracked separately from low-intent content downloads in a Split-Funnel architecture.
- **Demand Capture:** Marketing and sales programs designed to intercept and convert the ~5% of your TAM currently in-market and actively evaluating solutions.
- **Demand Creation:** Marketing programs designed to build mental availability, reframe pain, and earn Day-1 shortlist preference among the ~95% of your TAM currently out-of-market.

## E

- **Entry Level:** The lowest maturity level (Basic, Advanced, or Expert) at which a playbook makes sense to start. Declared in every playbook header.
- **Established (Playbook Label):** A playbook whose mechanics are documented by platforms or are standard practice, but whose numeric thresholds are planning defaults not yet validated by live data. See PB-00 §2.
- **Engaged View:** A YouTube ad interaction, such as a click on a call-to-action or a like, that the platform can count toward a view or an engagement conversion. Engaged-view counts depend on settings and should be reported separately from counted views.

- **Enrichment Waterfall:** Sequential querying of multiple B2B data providers (e.g., Provider A -> Provider B -> Provider C -> LLM web verification) inside an orchestration layer (e.g., Clay) to maximize firmographic, contact, and email-verification coverage while minimizing credit cost.

## G

- **Ghost Ads / PSA Lift Test:** An experimental incrementality methodology where a randomized holdout group either sees a neutral public service ad (PSA) or is logged silently when an auction *would* have been won (ghost ad), measuring true causal conversion lift over organic baseline.
- **Geo Holdout Test:** A geographic incrementality experiment where spend is turned off or varied across matched test vs. control regions (DMAs/states/countries) to measure causal lift in pipeline or revenue.

## H

- **Holdout (Audience):** A randomly assigned share of an audience that is excluded from a specific set of media, so its outcomes can be compared with the exposed group. In PB-11, the holdout is kept out of mid-step paid media while the rest of the account's marketing continues.

- **Hybrid Attribution:** A 3-pillar measurement architecture combining **Self-Reported Attribution (SRA)**, **Software Multi-Touch Attribution (MTA)**, and **Blended / Incrementality Analytics** to triangulate true channel contribution.

## I

- **ICP (Ideal Customer Profile):** Empirical definition of the account segments that achieve the highest Win Rate, fastest Sales Velocity, highest NRR, and strongest unit economics—stratified into Tier 1, Tier 2, Tier 3, and Anti-ICP.
- **Incrementality:** The true causal lift in conversions, pipeline, or revenue produced *solely* by a marketing touchpoint that would not have occurred organically without it.

## L

- **Loss-Reason Trigger:** In PB-13, the event that removes the specific reason a deal was lost (for example a competitor renewal window, a new budget cycle, or a shipped feature), used to time win-back outreach.
- **Lead-to-Account (L2A) Matching:** Automated RevOps process that matches incoming inbound leads (via email domain, company name, enrichment) to existing CRM Account records so routing respects account ownership, ABM tiering, and open opportunities.
- **LTV:CAC:** Ratio of Lifetime Gross Margin Value of a customer to the Fully Loaded Customer Acquisition Cost (healthy B2B SaaS target: `>= 3:1`).

## M

- **Maturity Level (Basic / Advanced / Expert):** How much capability a playbook run needs. Basic uses standard tools and manual review; Advanced adds CRM integration, server-side tracking, and controls; Expert adds account-level data, automation within caps, and incrementality measurement. See PLAYBOOK-MAP.md §0.
- **MQA (Marketing-Qualified Account):** An account whose engagement score crosses an agreed threshold and that has taken at least one high-intent action (for example a demo request or pricing visit by a known role). Score alone does not make an MQA. See PB-23.
- **Multithreading:** Engaging several members of a buying committee on one deal so the deal does not depend on a single contact. See PB-24.
- **Magic Number:** SaaS GTM efficiency metric measuring annualized net new ARR generated per dollar of prior-quarter Sales & Marketing spend (`(Net New ARR × 4) / Prior Quarter S&M Spend`).
- **Marginal CPA / Marginal Cost per SQO:** The cost to acquire the *next incremental* SQO when scaling a channel's spend, which rises sharply once a channel hits its diminishing returns / saturation curve.
- **Marketing Engaged (Track 2):** Prospects or accounts interacting with ungated content, webinars, events, or tools without declaring active buying intent—nurtured or aggregated into buying-group signals rather than sent directly to demo SLA queues.
- **MDE (Minimum Detectable Effect):** The smallest true performance lift an A/B or holdout experiment can statistically detect given its sample size, baseline conversion rate, significance threshold, and power.
- **Message-Match (Scent Continuity):** Tight alignment of headline, value proposition, visual palette, tone, and offer across every sequential touchpoint (ad creative -> landing page -> thank-you page -> follow-up email -> sales discovery).
- **MMM (Marketing Mix Modeling):** Top-down econometric regression modeling that correlates historical channel spend, seasonality, and macro factors with total pipeline/revenue to estimate channel contribution, adstock, and saturation curves without user-level tracking.
- **MQL (Marketing Qualified Lead):** Legacy lifecycle stage often conflating high-intent demo requests with low-intent content downloads. Modern split-funnel playbooks replace generic MQLs with **Declared Intent** and **Account-Level Signal Qualification**.
- **MTA (Multi-Touch Attribution):** Software tracking that distributes credit across digitally trackable user/account touchpoints (e.g., First-Touch, Last-Touch, Linear, U-Shaped, W-Shaped, Position-Based, Data-Driven).

## N

- **NRR (Net Revenue Retention):** Percentage of recurring revenue retained from an existing customer cohort over 12 months including expansion/upsells minus contraction and churn (`> 110%` strong, `> 120%` elite).

## O

- **One-Click Unsubscribe:** An unsubscribe option exposed in the inbox interface through `List-Unsubscribe` headers (RFC 8058). Required by Gmail and Yahoo for bulk marketing mail, with opt-outs processed within two days.
- **Owned Community:** A community the company builds and runs (for example a Slack group, forum, or executive council). Requires dedicated ownership; any sales use of member data requires explicit consent. See PB-27.
- **Objection-Matched Recovery:** In PB-12, retargeting and email that answer the objection implied by the high-intent page a buyer abandoned (pricing, effort, or switching risk) instead of repeating the original call to action.
- **OCT (Offline Conversion Tracking / Import):** Feeding verified downstream CRM milestones (SAL, SQO, Closed-Won + deal value) back into ad platforms (Google Ads via GCLID/GBRAID/WBRAID, LinkedIn CAPI, Meta CAPI) so bidding algorithms optimize for real revenue rather than cheap form fills.

## P

- **Positive Reply Rate:** Interested or referral replies divided by delivered cold emails. The primary message metric for cold outreach; total reply rate includes opt-outs and is diagnostic only.
- **Pipeline Coverage:** Ratio of open qualified pipeline closing in a period to the remaining new ARR quota for that period (minimum healthy ratio equals `1 / Win Rate` plus a 15–25% slippage buffer).
- **Pipeline Velocity:** Rate at which qualified pipeline converts into Closed-Won revenue per day: `(Qualified Opps × Avg ACV × Win Rate) / Avg Sales Cycle Days`.
- **PLG (Product-Led Growth):** GTM motion where the product itself—via freemium, free trial, interactive templates, or viral sharing—serves as the primary driver of user acquisition, activation, and expansion.
- **PLS (Product-Led Sales):** Sales-assisted motion layered on top of PLG, where reps engage high-intent self-serve users or multi-user workspaces showing strong product qualification signals to close larger team or enterprise contracts.
- **PQA (Product-Qualified Account):** An account whose aggregate workspace usage (active seats, power-user clusters, enterprise feature hits, admin invites) crosses an empirically validated threshold predicting high conversion to a paid/enterprise contract.
- **PQL (Product-Qualified Lead):** An individual product user who has experienced the core activation "aha moment" and fits ICP persona criteria.
- **pSEO (Programmatic SEO):** Systematically generating hundreds or thousands of high-utility, data-backed landing pages (e.g., integration workflows, competitor comparisons, benchmark directories, calculator pages) from structured datasets rather than manual one-off blog writing.

## R

- **Reason to Write:** The trigger or insight that explains why a cold email is relevant to this person now (for example a hiring signal or new leader). See 08-email-and-marketing-automation/03 §4.
- **Rented Community:** An existing community the company does not run (for example an industry Slack group or forum), where named employees participate under the community's own rules. See PB-26.
- **Reverse Trial:** A PLG onboarding pattern that starts new signups on a time-boxed full-featured paid plan, then gracefully downgrades non-converters to a permanent free tier—capturing both free-trial urgency and freemium long-term nurture.
- **RevOps (Revenue Operations):** Cross-functional operational backbone unifying Marketing, Sales, and Customer Success data models, routing, tooling, SLAs, and revenue analytics.
- **RLSA (Remarketing Lists for Search Ads):** Applying first-party website, YouTube, or CRM Customer Match audience segments to Google Search campaigns to bid more aggressively or serve tailored ad copy when known ICP accounts search high-intent keywords.

## S

- **SAL (Sales Accepted Lead):** A qualified lead or meeting that Sales has verified as ICP-fit and accepted into active discovery within the agreed SLA window.
- **sGTM (Server-Side Google Tag Manager):** Running tag orchestration on a first-party cloud endpoint (e.g., `metrics.yourdomain.com`) rather than the visitor's browser, improving page speed, data governance, cookie durability, and CAPI/OCT match rates.
- **Signal Stacking:** Combining multiple independent 1st-, 2nd-, and 3rd-party buying signals (e.g., target account hires a VP + visits pricing page + 2 champions engage with LinkedIn content) with time-decay weighting to trigger high-precision outreach.
- **SLA (Service Level Agreement):** Binding operational contract between Marketing and Sales defining lifecycle stage criteria, lead volume/quality commitments, maximum follow-up times (e.g., `< 5 minutes` for Declared Intent), and feedback loops.
- **Speed-to-Lead:** Elapsed time from a Declared Intent form submission to first live human response or instant booked calendar meeting.
- **Split-Funnel Architecture:** Separating CRM lifecycle tracking, routing, and KPI reporting into distinct pipelines for **Declared Intent** (Demand Capture) vs. **Marketing Engaged** (Demand Creation/Nurture) vs. **Product-Qualified** vs. **Outbound**.
- **SQO (Sales Qualified Opportunity):** A sales-validated opportunity with confirmed pain, ICP fit, active buying process, and assigned pipeline value—the primary north-star output metric for B2B Demand Generation.
- **SRA (Self-Reported Attribution):** A required, open-text form field ("How did you hear about us?") on high-intent conversion forms that captures dark-social and word-of-mouth demand sources invisible to software tracking.

## T

- **Tier A / Tier B (Video Pool):** In PB-01, Tier A is the 50%-viewer pool (played at least half of Video 2) that receives full mid-step media. Tier B is a site-engaged pool without the 50% view, which receives limited channels only.

- **TAM / SAM / SOM:** Total Addressable Market (all ICP accounts globally), Serviceable Addressable Market (accounts reachable given geography/compliance/language), and Serviceable Obtainable Market (realistic near-term target capture).
- **Thought Leader Ads (TLA):** Paid LinkedIn ad format that sponsors organic posts published from individual executive or SME personal profiles rather than a corporate brand page, typically achieving significantly higher trust, engagement, and lower CPM/CPC.

## Z

- **Zero-Click Content:** High-value educational, analytical, or POV content engineered to deliver complete standalone value natively inside the platform feed (LinkedIn, X, YouTube, newsletters, podcasts) without forcing the buyer to click an external link or fill out a gate.
