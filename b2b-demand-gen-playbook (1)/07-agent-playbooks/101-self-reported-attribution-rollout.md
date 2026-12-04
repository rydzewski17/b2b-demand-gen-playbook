# `[ESTABLISHED]` PB-101: Self-Reported Attribution (SRA) Rollout & Coding

> **Playbook ID:** `PB-101` | **Lifecycle Status:** `ESTABLISHED`: the mechanics are documented by platforms or are standard practice. Every threshold is a planning default until your own data replaces it (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)) | **Category:** Measurement & RevOps | **Entry Level:** Basic | **Funnel Stage:** Measurement | **Best Fit Motions:** All | **Autonomy Tier:** `L3`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| SRA captures dark-social and offline influence software misses | **Established in practice** | See [Analytics 01](../04-measurement-and-analytics/01-hybrid-attribution-framework.md). |
| Memory bias and form design affect answers | **Known limitation** | Use open text, code consistently. |
| Accuracy | **Directional** | Triangulate. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Thesis

Many of the playbooks here (podcasts, communities, creators, AI answers) leave no clicks. SRA is the simplest way to see them. PB-101 adds an open-text field to high-intent forms, codes answers into a stable taxonomy, and reports SRA next to software attribution.

## 2. When to Choose PB-101

**Choose it when:**
- Always; it is a prerequisite for many plays.

**Do not choose it when:**
- Never skip.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Open-text field on demo, pricing, contact forms.
- [ ] Coding taxonomy.
- [ ] Monthly coding (human or AI-assisted with review).
- [ ] Dashboard.

## 4. Architecture

```mermaid
flowchart LR
    S0["Open-text field on
hand-raiser forms"]
    S1["Monthly coding into
taxonomy"]
    S2["Report next to software
attribution"]
    S3["Feed channel decisions"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| New source appears often | Uncoded mentions | Add category |
| SRA and software disagree | Large gap | Investigate |

## 6. Branch Logic

```mermaid
flowchart TD
    R["SRA response"] --> Q1{"Codable?"}
    Q1 -- "Yes" --> C["Code to taxonomy"]
    Q1 -- "No" --> U["Unknown bucket"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nField + manual coding"]
    L2["Level 2: Advanced\nAssisted coding"]
    L3["Level 3: Expert\nTriangulated reporting"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Open-text field and monthly manual coding. | Form access. | Consistent data for 3 months. |
| **2. Advanced** | AI-assisted coding with human review; SRA dashboard by channel. | Tooling. | SRA used in budget decisions. |
| **3. Expert** | SRA combined with MTA and incrementality in triangulated reports (PB-102, PB-105). | Analytics. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

Not applicable.

## 9. Exclusions & Fatigue Controls

- Do not make the field multiple-choice only.

## 10. Measurement & Attribution Caveats

1. Share of responses coded; SRA share by channel.

## 11. Test Plan

1. Monthly review.

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Low volume | Code quarterly. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Dropdown-only fields.
2. Ignoring SRA when it conflicts with software.

## 14. Next Decision

- Use SRA in every channel review.

## 15. YAML Spec

```yaml
playbook_id: PB-101
name: Self-Reported Attribution (SRA) Rollout & Coding
status: ESTABLISHED
version: 1.0.0
category: Measurement & RevOps
entry_level: Basic
autonomy_tier: L3_SUPERVISED_CLOSED_LOOP
funnel_stage: Measurement
triggers:
- signal: New source appears often
  rule: Uncoded mentions
  action: Add category
- signal: SRA and software disagree
  rule: Large gap
  action: Investigate
levels:
  basic: Open-text field and monthly manual coding.
  advanced: AI-assisted coding with human review; SRA dashboard by channel.
  expert: SRA combined with MTA and incrementality in triangulated reports (PB-102, PB-105).
exclusions:
- Do not make the field multiple-choice only.
measurement:
  primary: Share of responses coded; SRA share by channel.
```

---

## Related Playbooks & Templates

- [PB-40](./40-podcast-host-read-ads-with-vanity-url.md) · [PB-26](./26-rented-community-expert-participation.md) · [PB-105](./105-monthly-marginal-cpa-budget-reallocation.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
