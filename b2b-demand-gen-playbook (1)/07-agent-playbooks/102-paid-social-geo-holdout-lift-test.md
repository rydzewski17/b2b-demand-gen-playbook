# `[ESTABLISHED]` PB-102: Paid Social Geo-Holdout Lift Test

> **Playbook ID:** `PB-102` | **Lifecycle Status:** `ESTABLISHED`: the mechanics are documented by platforms or are standard practice. Every threshold is a planning default until your own data replaces it (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)) | **Category:** Measurement & RevOps | **Entry Level:** Advanced | **Funnel Stage:** Measurement | **Best Fit Motions:** Mid-Market, SMB, PLG | **Autonomy Tier:** `L2`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| Geo holdouts are a standard incrementality method | **Established in practice** | See [Analytics 02](../04-measurement-and-analytics/02-incrementality-and-mmm.md). |
| B2B volumes make geo tests noisy | **Known limitation** | Use enough regions and time. |
| Your channel's lift | **Unknown until measured** | This is the measurement. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Thesis

Platform dashboards claim credit for conversions that would have happened anyway. A geo holdout turns a channel off in some regions and compares pipeline. PB-102 designs the test carefully (matched regions, enough time) so B2B's low volumes still give a usable answer.

## 2. When to Choose PB-102

**Choose it when:**
- Channel spend is large enough to matter.
- Pipeline can be split by region.

**Do not choose it when:**
- Too few regions or too little pipeline (consider longer windows).

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Region list with pipeline history.
- [ ] Matching method.
- [ ] Test window.
- [ ] Pre-registered MDE.

## 4. Architecture

```mermaid
flowchart LR
    S0["Matched regions"]
    S1["Channel off in test regions"]
    S2["Run full window"]
    S3["Compare pipeline"]
    S4["Adjust budget"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Test start | Pre-registered | Pause channel in test regions |
| Window end | Pre-registered | Analyze |

## 6. Branch Logic

```mermaid
flowchart TD
    T["Test result"] --> Q1{"Lift above MDE?"}
    Q1 -- "Yes" --> K["Keep or scale"]
    Q1 -- "No, precise" --> C["Cut"]
    Q1 -- "Inconclusive" --> E["Extend or redesign"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nSRA first"]
    L2["Level 2: Advanced\nAnnual geo test"]
    L3["Level 3: Expert\nRolling test calendar"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Not recommended at Basic; start with SRA (PB-101). | n/a | SRA in place. |
| **2. Advanced** | One geo test per year on the largest paid channel. | Analyst; region data. | Usable result. |
| **3. Expert** | Rolling test calendar feeding MMM (PB-106) and budget loop (PB-105). | Analytics team. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

Not applicable.

## 9. Exclusions & Fatigue Controls

- Do not change other channels in test regions during the test.

## 10. Measurement & Attribution Caveats

1. Pipeline lift with confidence interval.

## 11. Test Plan

1. Pre-register and run per design.

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Enterprise | Account-level holdouts instead (PB-23). |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Too short.
2. Changing other variables mid-test.

## 14. Next Decision

- Budget decision per result.

## 15. YAML Spec

```yaml
playbook_id: PB-102
name: Paid Social Geo-Holdout Lift Test
status: ESTABLISHED
version: 1.0.0
category: Measurement & RevOps
entry_level: Advanced
autonomy_tier: L2_DRAFT_ONLY
funnel_stage: Measurement
triggers:
- signal: Test start
  rule: Pre-registered
  action: Pause channel in test regions
- signal: Window end
  rule: Pre-registered
  action: Analyze
levels:
  basic: Not recommended at Basic; start with SRA (PB-101).
  advanced: One geo test per year on the largest paid channel.
  expert: Rolling test calendar feeding MMM (PB-106) and budget loop (PB-105).
exclusions:
- Do not change other channels in test regions during the test.
measurement:
  primary: Pipeline lift with confidence interval.
```

---

## Related Playbooks & Templates

- [PB-101](./101-self-reported-attribution-rollout.md) · [PB-103](./103-branded-search-pause-and-lift-test.md) · [PB-105](./105-monthly-marginal-cpa-budget-reallocation.md) · [PB-106](./106-exp-lightweight-mmm.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
