# `[ESTABLISHED]` PB-61: Data-Led PR & Earned Media

> **Playbook ID:** `PB-61` | **Lifecycle Status:** `ESTABLISHED`: the mechanics are documented by platforms or are standard practice. Every threshold is a planning default until your own data replaces it (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)) | **Category:** Thought Leadership & Creators | **Entry Level:** Advanced | **Funnel Stage:** Creation | **Best Fit Motions:** Mid-Market, Enterprise | **Autonomy Tier:** `L2`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| Original data is a common hook for earned media | **Established in practice** | PR practice. |
| Earned mentions support search and AI-answer visibility | **Plausible, not fully documented** | Monitor with PB-51. |
| Pipeline effect | **Unknown until measured** | SRA, branded search. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Thesis

Journalists need data and clear stories. A finding from PB-44 or PB-45, packaged with a chart and a named spokesperson, earns coverage that ads cannot buy. PB-61 runs a steady pitch calendar from your data and tracks coverage through to branded search and SRA.

## 2. When to Choose PB-61

**Choose it when:**
- You have original data.
- A spokesperson is available.
- Target publications are identified.

**Do not choose it when:**
- No data or story.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Story list from data.
- [ ] Media list by beat.
- [ ] Spokesperson briefing.
- [ ] Coverage tracking.

## 4. Architecture

```mermaid
flowchart LR
    S0["Finding from
research or data"]
    S1["Story + chart +
spokesperson"]
    S2["Targeted pitches"]
    S3["Coverage and links"]
    S4["Branded search, SRA,
AI-answer mentions"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| New finding | Any | Pitch within 2 weeks |
| Coverage | Any | Share; add to sales assets |

## 6. Branch Logic

```mermaid
flowchart TD
    F["Finding"] --> Q1{"Newsworthy and\nsupported by data?"}
    Q1 -- "No" --> B["Use in blog only"]
    Q1 -- "Yes" --> P["Pitch to targeted outlets"]
    P --> Q2{"Covered?"}
    Q2 -- "Yes" --> A["Amplify + sales asset"]
    Q2 -- "No" --> R["Reframe once"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nGet data first"]
    L2["Level 2: Advanced\nQuarterly pitches"]
    L3["Level 3: Expert\nData newsroom"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Not applicable without data; start with PB-44. | n/a | Data exists. |
| **2. Advanced** | Quarterly data pitches with spokesperson. | PR support. | Regular coverage. |
| **3. Expert** | Always-on data newsroom linked to PB-45 and PB-51. | Live data. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

Coverage links to the research page with a readout offer.

## 9. Exclusions & Fatigue Controls

- No exaggerated claims beyond the data.

## 10. Measurement & Attribution Caveats

1. Coverage in target outlets.
2. Branded search after coverage.
3. SRA mentions.

## 11. Test Plan

1. Track per-story coverage and branded search.

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Regulated | Legal review of claims. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Pitching product news as stories.
2. Overstating data.

## 14. Next Decision

- Continue with story types that earn coverage.

## 15. YAML Spec

```yaml
playbook_id: PB-61
name: Data-Led PR & Earned Media
status: ESTABLISHED
version: 1.0.0
category: Thought Leadership & Creators
entry_level: Advanced
autonomy_tier: L2_DRAFT_ONLY
funnel_stage: Creation
triggers:
- signal: New finding
  rule: Any
  action: Pitch within 2 weeks
- signal: Coverage
  rule: Any
  action: Share; add to sales assets
levels:
  basic: Not applicable without data; start with PB-44.
  advanced: Quarterly data pitches with spokesperson.
  expert: Always-on data newsroom linked to PB-45 and PB-51.
exclusions:
- No exaggerated claims beyond the data.
measurement:
  primary: Coverage in target outlets.
```

---

## Related Playbooks & Templates

- [PB-44](./44-original-research-report-tentpole.md) · [PB-45](./45-exp-live-benchmark-data-product.md) · [PB-51](./51-exp-ai-answer-share-of-voice-and-gap-closing.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
