# `[ESTABLISHED]` PB-104: Lead Scoring → Account Scoring Migration

> **Playbook ID:** `PB-104` | **Lifecycle Status:** `ESTABLISHED`: the mechanics are documented by platforms or are standard practice. Every threshold is a planning default until your own data replaces it (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)) | **Category:** Measurement & RevOps | **Entry Level:** Advanced | **Funnel Stage:** RevOps | **Best Fit Motions:** Mid-Market, Enterprise | **Autonomy Tier:** `L2`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| Account-level scoring suits buying committees | **Established in practice** | See [Methodology 02](../03-core-methodologies/02-signal-based-gtm-and-abx.md). |
| Scores must be validated against outcomes | **Known requirement** | Backtest. |
| Your score's predictive power | **Unknown until measured** | Backtest and monitor. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Thesis

Lead scores reward one busy researcher and miss a quietly engaged committee. PB-104 builds account scores from fit, engagement across people, and intent, then checks that higher scores actually preceded opportunities in your history before anyone relies on them.

## 2. When to Choose PB-104

**Choose it when:**
- Committee-based buying.
- Lead-to-account matching works.

**Do not choose it when:**
- Matching is unreliable.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Lead-to-account matching.
- [ ] Fit and engagement signals.
- [ ] 12 months of opportunity history.
- [ ] Backtest method.

## 4. Architecture

```mermaid
flowchart LR
    S0["Fit + engagement +
intent signals"]
    S1["Account score"]
    S2["Backtest vs past
opportunities"]
    S3["Thresholds for MQA"]
    S4["Monitor monthly"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Score drift | Predictive power falls | Re-fit weights |
| New signal source | Any | Backtest before adding |

## 6. Branch Logic

```mermaid
flowchart TD
    S["Score version"] --> Q1{"Backtest predicts\nopportunities?"}
    Q1 -- "No" --> R["Revise weights"]
    Q1 -- "Yes" --> D["Deploy with thresholds"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nNot yet"]
    L2["Level 2: Advanced\nRules-based, backtested"]
    L3["Level 3: Expert\nModel + monitoring"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Not recommended at Basic. | n/a | Matching works. |
| **2. Advanced** | Rules-based account score, backtested. | Data; RevOps. | Score predicts opportunities. |
| **3. Expert** | Model-based score with monitoring and signal lift weights (PB-67). | Data science. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

MQA definition (PB-23).

## 9. Exclusions & Fatigue Controls

- Do not include signals with unknown accuracy without testing.

## 10. Measurement & Attribution Caveats

1. Predictive power (e.g., opportunity rate by score band).

## 11. Test Plan

1. Backtest; then monitor.

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| SMB | Keep lead scoring with account context. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Untested scores.
2. Activity counts as intent.

## 14. Next Decision

- Re-fit quarterly.

## 15. YAML Spec

```yaml
playbook_id: PB-104
name: Lead Scoring → Account Scoring Migration
status: ESTABLISHED
version: 1.0.0
category: Measurement & RevOps
entry_level: Advanced
autonomy_tier: L2_DRAFT_ONLY
funnel_stage: RevOps
triggers:
- signal: Score drift
  rule: Predictive power falls
  action: Re-fit weights
- signal: New signal source
  rule: Any
  action: Backtest before adding
levels:
  basic: Not recommended at Basic.
  advanced: Rules-based account score, backtested.
  expert: Model-based score with monitoring and signal lift weights (PB-67).
exclusions:
- Do not include signals with unknown accuracy without testing.
measurement:
  primary: Predictive power (e.g., opportunity rate by score band).
```

---

## Related Playbooks & Templates

- [PB-23](./23-tiered-abm-orchestration-1to1-1tofew-1tomany.md) · [PB-67](./67-third-party-intent-surge-with-validation.md) · [PB-107](./107-waterfall-enrichment-and-crm-data-hygiene.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
