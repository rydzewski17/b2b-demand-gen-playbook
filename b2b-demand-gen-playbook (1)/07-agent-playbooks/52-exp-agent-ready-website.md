# `[EXPERIMENTAL]` PB-52: Agent-Ready Website: Machine-Readable Pricing, Docs & Product Facts

> **Playbook ID:** `PB-52` | **Lifecycle Status:** `EXPERIMENTAL` (Sandbox 20% Pool): a hypothesis with a bounded test and pre-registered pass/fail rules | **Category:** AI-Native Experiments | **Entry Level:** Expert | **Funnel Stage:** Consideration | **Best Fit Motions:** All, especially PLG and technical | **Autonomy Tier:** `L2`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| Buyers and procurement teams increasingly use AI agents to gather vendor information | **Emerging practice** | Adoption varies; measure in SRA and referrer data. |
| Proposed conventions (e.g., llms.txt) for AI-readable site summaries exist but are not universal standards | **Emerging, not standardized** | Treat as low-cost experiments. |
| Structured, consistent product facts improve AI accuracy | **Hypothesis** | Tested here. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Hypothesis

**H1:** Publishing consistent, structured, machine-readable product facts (pricing, plans, limits, integrations, security posture) and AI-friendly summaries improves the accuracy of AI-assistant answers about the product and increases AI-referred qualified visits.

**What is uncertain:**
- Which AI systems read which formats.
- Whether conventions like llms.txt are used by major assistants.
- Risk of exposing information that should stay sales-led.

## 2. When to Choose PB-52

**Choose it when:**
- Pricing and plan facts can be public.
- PB-51 shows inaccuracies in AI answers.
- Engineering can maintain structured pages.

**Do not choose it when:**
- Pricing is negotiated and cannot be summarized.
- No owner to keep facts current (stale facts are worse than none).

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Single source of truth for product facts.
- [ ] Fact pages: pricing, limits, integrations, security, comparison facts.
- [ ] Structured data markup where applicable.
- [ ] AI summary file(s) as an experiment.
- [ ] PB-51 prompt panel as measurement.

## 4. Architecture

```mermaid
flowchart LR
    S0["Single source of
product facts"]
    S1["Plain fact pages +
structured data"]
    S2["AI summary file
(experimental)"]
    S3["Measure answer accuracy
with PB-51 panel"]
    S4["Track AI-referred
qualified visits"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Fact changes | Any release or price change | Update all fact pages same day |
| AI answer inaccuracy persists | PB-51 panel | Strengthen fact page and third-party sources |
| AI agent traffic detected | User-agent or referrer | Ensure pages are accessible to it |

## 6. Branch Logic

```mermaid
flowchart TD
    A["AI assistant answer\nabout your product"] --> Q1{"Accurate?"}
    Q1 -- "Yes" --> M["Monitor"]
    Q1 -- "No" --> Q2{"Is the fact on\nour site clearly?"}
    Q2 -- "No" --> P["Publish fact page"]
    Q2 -- "Yes" --> Q3{"Third-party sources\nwrong?"}
    Q3 -- "Yes" --> C["Request corrections"]
    Q3 -- "No" --> W["Wait and re-measure"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nClear pricing first"]
    L2["Level 2: Advanced\nMeasure first"]
    L3["Level 3: Expert\nFull agent-ready test"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Not applicable at Basic; publish clear pricing and FAQ pages first. | n/a | PB-51 baseline exists. |
| **2. Advanced** | Not applicable without measurement. | n/a | PB-51 Level 2 running. |
| **3. Expert** | Fact pages + structured data + AI summary file, measured against PB-51 baseline over 4 months. | Engineering; fact owner. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

AI-referred visitors are captured by PB-08 with a shortlist-proof page.

## 9. Exclusions & Fatigue Controls

- No hidden or cloaked content for bots.
- Do not publish facts sales cannot honor.

## 10. Measurement & Attribution Caveats

1. Accuracy share on the PB-51 panel.
2. AI-referred visits and SQOs.
3. Fact staleness incidents.

## 11. Bounded Test

1. Pre-register prompt panel and rubric.
2. Baseline 2 months; implement; measure 4 months.

| Result | Decision |
| :--- | :--- |
| Pass: accuracy and AI-referred SQOs rise | Graduate |
| Accuracy rises only | Keep (low cost) |
| No change | Keep fact pages, drop extra formats |

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Enterprise pricing | Publish packaging and drivers of cost, not prices. |
| DevTools | Combine with PB-48 docs. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Stale facts.
2. Cloaking different content for bots.
3. Treating emerging conventions as guaranteed standards.

## 14. Next Decision

- Graduate, keep low-cost parts, or drop.

## 15. YAML Spec

```yaml
playbook_id: PB-52
name: 'Agent-Ready Website: Machine-Readable Pricing, Docs & Product Facts'
status: EXPERIMENTAL
version: 1.0.0
category: AI-Native Experiments
entry_level: Expert
autonomy_tier: L2_DRAFT_ONLY
funnel_stage: Consideration
triggers:
- signal: Fact changes
  rule: Any release or price change
  action: Update all fact pages same day
- signal: AI answer inaccuracy persists
  rule: PB-51 panel
  action: Strengthen fact page and third-party sources
- signal: AI agent traffic detected
  rule: User-agent or referrer
  action: Ensure pages are accessible to it
levels:
  basic: Not applicable at Basic; publish clear pricing and FAQ pages first.
  advanced: Not applicable without measurement.
  expert: Fact pages + structured data + AI summary file, measured against PB-51 baseline over 4 months.
exclusions:
- No hidden or cloaked content for bots.
- Do not publish facts sales cannot honor.
measurement:
  primary: Accuracy share on the PB-51 panel.
budget_pool: SANDBOX_20_PCT
test:
  mde: null
  budget_cap_usd: null
  note: REQUIRED before launch
```

---

## Related Playbooks & Templates

- [PB-51](./51-exp-ai-answer-share-of-voice-and-gap-closing.md) · [PB-08](./08-exp-ai-search-geo-to-paid-capture-flywheel.md) · [PB-48](./48-developer-docs-as-acquisition.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
