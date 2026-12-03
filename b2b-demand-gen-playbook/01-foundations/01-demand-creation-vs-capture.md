# Demand Creation vs. Demand Capture

> **Applies to:** All B2B GTM Motions | **Primary Owner:** VP Marketing / Head of Demand Gen | **Review Cadence:** Quarterly

---

## 1. Strategic Premise: The 95–5 Rule and Why Lead-Gen Playbooks Break

At any given moment, roughly **95% of your Total Addressable Market (TAM)** is out-of-market—they are not actively evaluating vendors, searching Google for your category, or taking cold demos. Only **~5%** are actively in-market (Ehrenberg-Bass Institute / LinkedIn B2B Institute).

Legacy B2B "lead generation" collapses both states into one broken machine:
1. Gate a generic eBook or whitepaper behind a form.
2. Pay high CPMs/CPCs to push out-of-market buyers to download it.
3. Label downloads as "MQLs" and hand them to SDRs to chase with "Saw you downloaded our guide!" sequences.
4. Watch <1% convert to Closed-Won while CAC skyrockets and sales loses trust in marketing.

**Modern B2B Demand Generation** splits the operating system into two distinct, interdependent engines—each with different creative, channels, conversion paths, and KPIs:

```mermaid
flowchart LR
    subgraph OutOfMarket["Out-of-Market (95% of TAM)"]
        DC["Demand Creation Engine\nZero-Click Content, Dark Social,\nExec Brand, Paid Social, Podcasts, Events"]
        MEM["Mental Availability &\nCategory Entry Points"]
    end

    subgraph Trigger["Buying Trigger Event"]
        TRG["Pain Threshold, Exec Change,\nFunding, Scale Break, Renewal"]
    end

    subgraph InMarket["In-Market (5% of TAM)"]
        CAP["Demand Capture Engine\nHigh-Intent Search, GEO/AEO,\nReview Sites, Retargeting, Signal Outbound"]
        HI["Declared Intent Conversion\nDemo / Trial / Pricing / Audit"]
    end

    DC --> MEM
    MEM --> TRG
    TRG --> CAP
    CAP --> HI
    MEM -. "Direct / Branded Search / Referral" .-> HI
```

---

## 2. Operating Differences: Creation vs. Capture

Treating Demand Creation with Demand Capture KPIs (e.g., demanding last-click ROAS on LinkedIn thought leadership) kills future pipeline. Treating Demand Capture with Demand Creation tolerance (e.g., ignoring 24-hour lead response times on demo requests) burns cash immediately.

| Dimension | Demand Creation (Out-of-Market) | Demand Capture (In-Market) |
| :--- | :--- | :--- |
| **Buyer State** | Status quo, problem-unaware, or problem-aware but not shopping | Solution-aware, vendor-comparing, active buying cycle |
| **Core Objective** | Build mental availability, reframe the problem, earn Day-1 shortlist inclusion | Intercept active buying intent and convert with minimum friction |
| **Primary Channels** | Organic & paid social (zero-click), podcasts, executive brand, communities, original research, intimate field events, YouTube | High-intent Google/Bing search, AI search (GEO/AEO), G2/Gartner/peer review sites, high-intent retargeting, BOFU comparison SEO, signal-triggered outbound |
| **Content & Offers** | Ungated POVs, teardown videos, benchmarks, customer stories, diagnostic insights, native carousels | Pricing transparency, interactive product tours, ROI/TCO models, competitor comparisons, security/architecture docs, "Book a Demo" / "Start Free Trial" |
| **Conversion Path** | Frictionless consumption (zero-click / ungated) — **do not gate** | Friction-optimized Declared Intent forms, instant calendar booking, self-serve signup |
| **Primary KPIs** | Engaged ICP reach, branded search volume, direct/organic Declared Intent trend, Self-Reported Attribution (SRA) share, pipeline velocity lift, win rate on informed deals | Declared Intent conversion rate, Cost per SQO, pipeline created, speed-to-lead (<5 min), capture efficiency (impression share on high-intent terms) |
| **Time Horizon** | Medium-to-long term (1–4 quarters depending on ACV) | Immediate (days to weeks) |
| **Measurement Method** | Self-Reported Attribution, branded search trend, geo/holdout lift tests, blended CAC / pipeline efficiency | Software MTA, CRM stage conversion, exact-match ROAS / Cost per SQO, incrementality pause tests |

---

## 3. Capital Allocation Framework by Stage & Category Maturity

Your Creation-to-Capture budget split should **never** be static. It depends on **existing category search demand** and **company growth stage**.

### 3.1 Category Maturity Matrix

| Category Type | Market Reality | Recommended Split (Creation : Capture) | Strategic Priority |
| :--- | :--- | :--- | :--- |
| **Established / Red Ocean** (e.g., CRM, Payroll, Helpdesk) | High existing search volume, high CPCs, crowded G2 grids | **45% Creation : 55% Capture** (early) -> **60% : 40%** (at scale) | Capture existing intent efficiently first while using Creation to build differentiation and escape CPC inflation. |
| **Emerging / Category Creation** (e.g., new AI workflow primitive) | Almost zero non-branded search volume; buyers don't know a solution exists | **75% Creation : 25% Capture** | Capture budget has nowhere to scale; invest heavily in education, problem reframing, dark social, and signal-based outbound. |
| **High-ACV Niche / Concentrated TAM** (<3,000 target accounts) | Tiny search volume; every account is known by name | **65% Creation (ABX/Brand) : 35% Capture (Signals/Outbound)** | Saturate buying committees via ABX, executive dinners, and Thought Leader Ads; harvest via buying-group signals. |
| **High-Velocity PLG / SMB** | Broad TAM, continuous search & template discovery | **40% Creation : 60% Capture** | Maximize programmatic SEO, product templates, paid search, and paid social direct-to-trial; layer Creation to reduce blended CAC. |

### 3.2 Budget Rebalancing Triggers
- **Shift budget from Capture -> Creation when:**
  - High-intent search Impression Share exceeds **75–80%** and marginal Cost per SQO rises >25% QoQ.
  - Branded search volume is flat or declining for 2+ consecutive quarters.
  - Sales reports rising "No Decision" rates or prospects treating you as a commodity price comparison.
- **Shift budget from Creation -> Capture when:**
  - Branded search and direct traffic are growing, but high-intent page conversion rates are <1.5% (capture leak).
  - Competitors are bidding aggressively on your brand and category comparison terms with >30% lost impression share.
  - Speed-to-lead, pricing page UX, or demo-to-SQO qualification is leaking already-created demand.

---

## 4. The Split-Funnel Operating Architecture

To prevent Creation and Capture from contaminating each other's metrics, separate your CRM funnel into **two parallel tracks** rather than cramming everything into one MQL bucket.

```mermaid
flowchart TD
    subgraph Track1["Track 1: Declared Intent (Capture)"]
        DI["Hand-Raisers:\nDemo, Pricing, Contact Sales,\nHigh-Intent Trial / PQA"]
        SLA1["< 5 Min SLA\nDirect AE / Instant Booking"]
        SQO1["Target: 35–60% -> SQO\n20–35% Win Rate"]
        DI --> SLA1 --> SQO1
    end

    subgraph Track2["Track 2: Marketing Engaged (Creation / Nurture)"]
        ME["Content, Webinars, Events,\nTool Usage, Multi-Touch Account Surge"]
        SCORE["Account Signal Aggregation\n& Buying Committee Threshold"]
        PLAY["Value-First SDR / ABX Play\nor Continued Ungated Nurture"]
        SQO2["Target: Measured at Account\nEngagement -> Pipeline Level"]
        ME --> SCORE --> PLAY --> SQO2
    end
```

### Operational Rules for the Split Funnel
1. **Never route Track 2 (content/webinar engagements) into Track 1's demo SLA queue.** Doing so destroys SDR morale and trains reps to ignore marketing leads.
2. **Require Self-Reported Attribution ("How did you hear about us?") on every Track 1 form.** Track 1 captures the demand that Track 2 created—without SRA, Creation gets zero credit.
3. **Measure Creation's ROI primarily through Track 1 growth + efficiency.** If Creation is working, Track 1 volume rises, branded/direct share rises, sales cycles shorten, and win rates increase.

---

## 5. The Capture-First Sequencing Principle (For Resource-Constrained Teams)

When building a demand engine from scratch or fixing a broken one, **fix the bucket before pouring more water in**:

1. **Phase 1 (Days 1–45): Plug Capture Leaks**
   - Audit demo/trial pages, pricing page, routing, and <5-minute speed-to-lead.
   - Capture existing high-intent search (brand defense, competitor, category BOFU) and G2/review profiles.
   - Implement Self-Reported Attribution + clean UTM/CRM campaign hygiene.
2. **Phase 2 (Days 45–90): Activate High-Signal Capture + Initial Creation**
   - Launch signal-based outbound/ABX on accounts showing active buying triggers.
   - Start 1–2 repeatable Creation pillars (e.g., Executive LinkedIn + Paid Thought Leader Ads + Customer/SME video clips).
3. **Phase 3 (Quarter 2+): Scale Compounding Creation Engines**
   - Expand into zero-click content atomization, podcasts/newsletters, community partnerships, original benchmark research, and GEO/AEO.
   - Introduce incrementality testing to prove Creation's causal lift on Declared Intent pipeline.

---

## 6. Common Failure Modes & Anti-Patterns

- **The "MQL Hamster Wheel":** Optimizing ad platforms for cheapest lead-gen form fills (gated PDFs). Algorithms dutifully find junior/non-ICP clickers who love downloading free PDFs and never buy.
- **Premature Brand Spending Without Capture Hygiene:** Spending \$100k/month on awareness podcasts and LinkedIn video while your "Book a Demo" page takes 48 hours for a reply and hides pricing.
- **Killing Creation at Day 30:** Turning off demand creation after one month because software last-click attribution shows zero closed-won revenue on a 120-day sales cycle.
- **Confusing "Ungated" with "No Call-to-Action":** Ungated content should still offer clear, frictionless pathways to high-intent actions (interactive product tours, diagnostic calculators, book-a-demo links) for the 5% who *are* ready today.

---

## Related Playbooks & Templates

- [ICP, Buying Committees & TAM Architecture](02-icp-buying-committees-tam.md)
- [Unit Economics & Reverse Funnel Math](04-unit-economics-funnel-math.md)
- [Dark Social & Zero-Click Distribution](../03-core-methodologies/01-dark-social-and-zero-click.md)
- [Paid Media Architecture](../03-core-methodologies/04-paid-media-architecture.md)
- [CRO & Split-Funnel Conversion Architecture](../03-core-methodologies/06-cro-and-conversion-architecture.md)
- [Hybrid Attribution Framework](../04-measurement-and-analytics/01-hybrid-attribution-framework.md)
- [Quarterly Demand Generation Plan Template](../06-templates/02-quarterly-demand-gen-plan.md)
