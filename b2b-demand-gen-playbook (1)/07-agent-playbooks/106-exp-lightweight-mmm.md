# `[EXPERIMENTAL]` PB-106: Lightweight Marketing Mix Model for B2B

> **Playbook ID:** `PB-106` | **Lifecycle Status:** `EXPERIMENTAL` (Sandbox 20% Pool): a hypothesis with a bounded test and pre-registered pass/fail rules | **Category:** Measurement & RevOps | **Entry Level:** Expert | **Funnel Stage:** Measurement | **Best Fit Motions:** Mid-Market, SMB, PLG with multiple channels | **Autonomy Tier:** `L2`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| MMM estimates channel contribution from aggregate data | **Established method** | See [Analytics 02](../04-measurement-and-analytics/02-incrementality-and-mmm.md). |
| B2B data is sparse and lagged | **Known limitation** | Calibrate with experiments. |
| Model improves decisions vs rules of thumb | **Hypothesis** | Tested here. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Hypothesis

**H1:** A lightweight MMM, calibrated with geo and pause tests, produces budget allocations that deliver more SQOs at constant spend than the current allocation process over two quarters.

**What is uncertain:**
- Data sufficiency.
- Lag structure for long B2B cycles.
- Overfitting.

## 2. When to Choose PB-106

**Choose it when:**
- 2+ years of weekly spend and pipeline data.
- Several channels.

**Do not choose it when:**
- Short history or few channels.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Weekly spend and pipeline.
- [ ] Incrementality calibration points.
- [ ] Open-source MMM tooling or analyst.
- [ ] Pre-registered evaluation.

## 4. Architecture

```mermaid
flowchart LR
    S0["Weekly spend + pipeline"]
    S1["Fit model"]
    S2["Calibrate with tests"]
    S3["Recommend allocation"]
    S4["Compare outcomes vs
current process"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Model disagrees with test | Any | Recalibrate |
| Quarter end | Any | Evaluate |

## 6. Branch Logic

```mermaid
flowchart TD
    M["Model recommendation"] --> Q1{"Consistent with\nincrementality tests?"}
    Q1 -- "No" --> R["Recalibrate"]
    Q1 -- "Yes" --> A["Apply to half of\nbudget changes"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nNot applicable"]
    L2["Level 2: Advanced\nNot applicable"]
    L3["Level 3: Expert\nCalibrated MMM"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Not applicable at Basic. | n/a | Data history exists. |
| **2. Advanced** | Not applicable without tests. | n/a | PB-102/103 results. |
| **3. Expert** | Model + calibration + two-quarter evaluation. | Analyst. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

Not applicable.

## 9. Exclusions & Fatigue Controls

- Do not let the model override experiment results.

## 10. Measurement & Attribution Caveats

1. SQOs at constant spend vs prior process.

## 11. Bounded Test

1. Pre-register evaluation; apply model to a share of decisions for two quarters.

| Result | Decision |
| :--- | :--- |
| Pass: more SQOs at constant spend | Graduate |
| Fail | Return to PB-105 rules |
| Inconclusive | Extend one quarter |

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Low data | Use quarterly data with caution. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Trusting an uncalibrated model.
2. Overfitting.

## 14. Next Decision

- Graduate, revert, or extend.

## 15. YAML Spec

```yaml
playbook_id: PB-106
name: Lightweight Marketing Mix Model for B2B
status: EXPERIMENTAL
version: 1.0.0
category: Measurement & RevOps
entry_level: Expert
autonomy_tier: L2_DRAFT_ONLY
funnel_stage: Measurement
triggers:
- signal: Model disagrees with test
  rule: Any
  action: Recalibrate
- signal: Quarter end
  rule: Any
  action: Evaluate
levels:
  basic: Not applicable at Basic.
  advanced: Not applicable without tests.
  expert: Model + calibration + two-quarter evaluation.
exclusions:
- Do not let the model override experiment results.
measurement:
  primary: SQOs at constant spend vs prior process.
budget_pool: SANDBOX_20_PCT
test:
  mde: null
  budget_cap_usd: null
  note: REQUIRED before launch
```

---

## Related Playbooks & Templates

- [PB-102](./102-paid-social-geo-holdout-lift-test.md) · [PB-103](./103-branded-search-pause-and-lift-test.md) · [PB-105](./105-monthly-marginal-cpa-budget-reallocation.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
