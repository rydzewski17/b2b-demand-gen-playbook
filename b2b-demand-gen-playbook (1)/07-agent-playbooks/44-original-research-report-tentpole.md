# `[ESTABLISHED]` PB-44: Original Research Report as a 6-Month Content Tentpole

> **Playbook ID:** `PB-44` | **Lifecycle Status:** `ESTABLISHED`: the mechanics are documented by platforms or are standard practice. Every threshold is a planning default until your own data replaces it (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)) | **Category:** Content, SEO & AI Search | **Entry Level:** Advanced | **Funnel Stage:** Creation | **Best Fit Motions:** Mid-Market, Enterprise, Advisory | **Autonomy Tier:** `L2`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| Original data earns media coverage and links more readily than opinion | **Established in practice** | Content and PR practice. |
| Methodology transparency affects credibility | **Established in practice** | Publish sample size, dates, and method. |
| Pipeline effect | **Unknown until measured** | Track via SRA, account engagement, and asset use in deals. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Thesis

A single credible dataset can feed a quarter or two of distribution: the report, a benchmark tool, articles, posts, a webinar, sales one-pagers, and press. PB-44 plans the study backwards from the questions buyers and journalists ask, publishes the method honestly, and schedules derivative assets before launch.

## 2. When to Choose PB-44

**Choose it when:**
- There is a question your market wants answered and lacks data on.
- You can reach enough respondents or have anonymized product data.
- Budget for analysis and design.

**Do not choose it when:**
- Sample would be too small or biased to support claims.
- The 'research' is designed to reach a predetermined conclusion.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Research questions agreed with sales and PMM.
- [ ] Sample plan and method (survey panel, customer data, or both).
- [ ] Analyst or statistician review.
- [ ] Derivative asset calendar.
- [ ] PR plan.

## 4. Architecture

```mermaid
flowchart LR
    S0["Questions buyers and
journalists ask"]
    S1["Credible method
and sample"]
    S2["Report with published
methodology"]
    S3["Derivatives: tool, posts,
webinar, sales one-pagers"]
    S4["PR and distribution
over 6 months"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Report launch | Day 0 | Ungated summary + gated full report |
| Each month | Months 1–6 | Release one derivative asset |
| Sales asks for data | Any | Build one-pager from findings |

## 6. Branch Logic

```mermaid
flowchart TD
    R["Reader of a research asset"] --> Q1{"Asset type?"}
    Q1 -- "Ungated summary" --> N["Retarget with\nbenchmark tool"]
    Q1 -- "Full report download" --> L["Nurture lane,\nno SDR on download"]
    Q1 -- "Benchmark tool" --> S["Score-based follow-up\n(PB-02 style)"]
    L --> Q2{"Later high-intent action?"}
    S --> Q2
    Q2 -- "Yes" --> HR["Route per SOP 05"]
    Q2 -- "No" --> K["Keep nurturing"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nSurvey + posts"]
    L2["Level 2: Advanced\nAnnual study + kit"]
    L3["Level 3: Expert\nContinuous data product"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Small survey (planning default 150+ respondents) with honest method; report + 4 derivative posts. | Survey tool; analyst. | Report earns coverage or links. |
| **2. Advanced** | Annual study with a benchmark tool, webinar, sales kit, and PR; segment cuts by industry. | Larger sample; design; PR support. | Report becomes a reference cited by others. |
| **3. Expert** | Continuous data product (PB-45) plus annual report; findings feed AI-answer optimization (PB-51). | Product data access with privacy review. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

The benchmark tool and webinar carry the hand-raise offers (a readout of the buyer's own numbers against the benchmark).

## 9. Exclusions & Fatigue Controls

- Do not publish segment cuts with sample sizes too small to support them.
- Anonymize all customer data.

## 10. Measurement & Attribution Caveats

1. Coverage, links, and citations as reach indicators.
2. SRA mentions and sales asset usage in deals.
3. SQOs from benchmark-tool users.

## 11. Test Plan

1. Track derivative performance monthly; keep formats that drive tool use and SQOs.

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Advisory | Research becomes the flagship POV. |
| PLG | Use anonymized product usage data. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Unpublished or weak methodology.
2. One launch and no derivatives.
3. Gating everything.

## 14. Next Decision

- Repeat annually if the report became a reference; otherwise change the question.

## 15. YAML Spec

```yaml
playbook_id: PB-44
name: Original Research Report as a 6-Month Content Tentpole
status: ESTABLISHED
version: 1.0.0
category: Content, SEO & AI Search
entry_level: Advanced
autonomy_tier: L2_DRAFT_ONLY
funnel_stage: Creation
triggers:
- signal: Report launch
  rule: Day 0
  action: Ungated summary + gated full report
- signal: Each month
  rule: Months 1–6
  action: Release one derivative asset
- signal: Sales asks for data
  rule: Any
  action: Build one-pager from findings
levels:
  basic: Small survey (planning default 150+ respondents) with honest method; report + 4 derivative posts.
  advanced: Annual study with a benchmark tool, webinar, sales kit, and PR; segment cuts by industry.
  expert: Continuous data product (PB-45) plus annual report; findings feed AI-answer optimization (PB-51).
exclusions:
- Do not publish segment cuts with sample sizes too small to support them.
- Anonymize all customer data.
measurement:
  primary: Coverage, links, and citations as reach indicators.
```

---

## Related Playbooks & Templates

- [PB-45](./45-exp-live-benchmark-data-product.md) · [PB-02](./02-interactive-tool-magnet-to-retargeting-blitz.md) · [PB-61](./61-data-led-pr-and-earned-media.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
