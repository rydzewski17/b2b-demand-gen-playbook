# `[ESTABLISHED]` PB-89: Upgrade-Moment (Paywall) Experiments

> **Playbook ID:** `PB-89` | **Lifecycle Status:** `ESTABLISHED`: the mechanics are documented by platforms or are standard practice. Every threshold is a planning default until your own data replaces it (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)) | **Category:** Product-Led & Conversion | **Entry Level:** Advanced | **Funnel Stage:** Conversion | **Best Fit Motions:** PLG | **Autonomy Tier:** `L3`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| Upgrade prompts at value moments are standard PLG practice | **Established in practice** | See [Motion 02](../02-gtm-motions/02-plg-and-product-led-sales.md). |
| Aggressive paywalls can hurt activation | **Known risk** | Guardrail metrics. |
| Best placement for your product | **Unknown until measured** | Experiments. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Thesis

Upgrade prompts work at moments when users hit a real limit while getting value. PB-89 runs controlled experiments on limit levels, prompt copy, and timing, with activation and retention as guardrails.

## 2. When to Choose PB-89

**Choose it when:**
- Freemium or trial with limits.
- Experiment tooling.

**Do not choose it when:**
- Low traffic (too slow to test).

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Limit inventory.
- [ ] Experiment framework.
- [ ] Guardrails: activation, retention.

## 4. Architecture

```mermaid
flowchart LR
    S0["Limit moments"]
    S1["Prompt variants"]
    S2["Randomized exposure"]
    S3["Upgrades + guardrails"]
    S4["Adopt winners"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Limit hit | Any | Show prompt variant |
| Guardrail breach | Activation drop | Stop variant |

## 6. Branch Logic

```mermaid
flowchart TD
    L["Limit hit"] --> Q1{"Experiment arm"}
    Q1 -- "A" --> PA["Prompt A"]
    Q1 -- "B" --> PB["Prompt B"]
    PA --> M["Measure upgrades\n+ guardrails"]
    PB --> M
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nNot yet"]
    L2["Level 2: Advanced\nPrompt A/B"]
    L3["Level 3: Expert\nLimit + personalization"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Not recommended at Basic. | n/a | Limits and analytics exist. |
| **2. Advanced** | A/B tests on prompts and timing with guardrails. | Experiment tooling. | Steady wins. |
| **3. Expert** | Limit-level experiments and personalized prompts by usage pattern. | Advanced experimentation. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

Upgrade or talk-to-sales for PQLs.

## 9. Exclusions & Fatigue Controls

- Never block users mid-task without warning.

## 10. Measurement & Attribution Caveats

1. Upgrade rate; activation and retention guardrails.

## 11. Test Plan

1. Sequential A/B tests.

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Team plans | Prompt the admin, not every user. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Optimizing upgrades while churn rises.

## 14. Next Decision

- Ship winners; stop losers.

## 15. YAML Spec

```yaml
playbook_id: PB-89
name: Upgrade-Moment (Paywall) Experiments
status: ESTABLISHED
version: 1.0.0
category: Product-Led & Conversion
entry_level: Advanced
autonomy_tier: L3_SUPERVISED_CLOSED_LOOP
funnel_stage: Conversion
triggers:
- signal: Limit hit
  rule: Any
  action: Show prompt variant
- signal: Guardrail breach
  rule: Activation drop
  action: Stop variant
levels:
  basic: Not recommended at Basic.
  advanced: A/B tests on prompts and timing with guardrails.
  expert: Limit-level experiments and personalized prompts by usage pattern.
exclusions:
- Never block users mid-task without warning.
measurement:
  primary: Upgrade rate; activation and retention guardrails.
```

---

## Related Playbooks & Templates

- [PB-84](./84-reverse-trial.md) · [PB-17](./17-free-trial-activation-to-pql-handraiser.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
