# `[ESTABLISHED]` PB-105: Monthly Marginal-CPA Budget Reallocation Loop

> **Playbook ID:** `PB-105` | **Lifecycle Status:** `ESTABLISHED`: the mechanics are documented by platforms or are standard practice. Every threshold is a planning default until your own data replaces it (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)) | **Category:** Measurement & RevOps | **Entry Level:** Expert | **Funnel Stage:** RevOps / planning | **Best Fit Motions:** All with multiple paid playbooks | **Autonomy Tier:** `L2`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| Marginal cost (next dollar) differs from average cost | **Established principle** | See [Foundations 04](../01-foundations/04-unit-economics-funnel-math.md). |
| Measurement must be triangulated | **Repo principle** | SRA + software + incrementality. |
| Your marginal curves | **Unknown until measured** | Estimated from tests and history. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Thesis

Average cost per SQO hides the fact that the last dollar in a saturated channel buys much less than the first dollar in a new one. PB-105 runs a monthly review that estimates marginal cost per SQO for each running playbook and shifts budget in bounded steps.

## 2. When to Choose PB-105

**Choose it when:**
- Several paid playbooks running.
- Measurement from PB-101 to PB-103 available.

**Do not choose it when:**
- Only one channel.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Spend and SQO by playbook.
- [ ] Incrementality results.
- [ ] SRA.
- [ ] Bounded step rule (e.g., max 15% shift).

## 4. Architecture

```mermaid
flowchart LR
    S0["Spend and SQOs
by playbook"]
    S1["Estimate marginal cost"]
    S2["Compare with target"]
    S3["Shift budget in
bounded steps"]
    S4["Log decisions"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Marginal cost above 1.4x target | Two reviews | Reduce |
| Marginal cost below target with room | Any | Increase within bound |

## 6. Branch Logic

```mermaid
flowchart TD
    P["Playbook"] --> Q1{"Marginal cost\nvs target"}
    Q1 -- "Below" --> U["Increase within bound"]
    Q1 -- "Near" --> H["Hold"]
    Q1 -- "Above for 2 reviews" --> D["Decrease"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nNot applicable"]
    L2["Level 2: Advanced\nNot applicable"]
    L3["Level 3: Expert\nMonthly marginal loop"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Not applicable at Basic. | n/a | Several paid playbooks. |
| **2. Advanced** | Not applicable without incrementality. | n/a | PB-102 or PB-103 results. |
| **3. Expert** | Monthly loop with marginal estimates, bounded shifts, and decision log. | Analytics. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

Not applicable.

## 9. Exclusions & Fatigue Controls

- Do not move sandbox experiment budget into core without graduation.

## 10. Measurement & Attribution Caveats

1. Total SQOs at constant spend over time.

## 11. Test Plan

1. Quarterly review of reallocation outcomes.

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Small budget | Quarterly loop. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Using average cost.
2. Big swings.

## 14. Next Decision

- Continue monthly.

## 15. YAML Spec

```yaml
playbook_id: PB-105
name: Monthly Marginal-CPA Budget Reallocation Loop
status: ESTABLISHED
version: 1.0.0
category: Measurement & RevOps
entry_level: Expert
autonomy_tier: L2_DRAFT_ONLY
funnel_stage: RevOps / planning
triggers:
- signal: Marginal cost above 1.4x target
  rule: Two reviews
  action: Reduce
- signal: Marginal cost below target with room
  rule: Any
  action: Increase within bound
levels:
  basic: Not applicable at Basic.
  advanced: Not applicable without incrementality.
  expert: Monthly loop with marginal estimates, bounded shifts, and decision log.
exclusions:
- Do not move sandbox experiment budget into core without graduation.
measurement:
  primary: Total SQOs at constant spend over time.
```

---

## Related Playbooks & Templates

- [PB-102](./102-paid-social-geo-holdout-lift-test.md) · [PB-103](./103-branded-search-pause-and-lift-test.md) · [PB-106](./106-exp-lightweight-mmm.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
