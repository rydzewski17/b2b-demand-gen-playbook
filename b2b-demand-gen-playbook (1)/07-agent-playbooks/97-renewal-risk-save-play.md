# `[ESTABLISHED]` PB-97: Renewal-Risk Save Play (Marketing-Assisted)

> **Playbook ID:** `PB-97` | **Lifecycle Status:** `ESTABLISHED`: the mechanics are documented by platforms or are standard practice. Every threshold is a planning default until your own data replaces it (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)) | **Category:** Customer & Expansion | **Entry Level:** Advanced | **Funnel Stage:** Retention | **Best Fit Motions:** All recurring-revenue | **Autonomy Tier:** `L2`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| Health scores and usage trends signal risk | **Established in practice** | CS practice. |
| Marketing can support retention with content and events | **Established in practice** | Common. |
| Save rate effect | **Unknown until measured** | Compare at-risk accounts treated vs not. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Thesis

Retention is the cheapest growth. When an account's health drops before renewal, PB-97 helps CS with a value review (what they got), targeted education for under-used features, and an exec sponsor note, before any discussion of price.

## 2. When to Choose PB-97

**Choose it when:**
- Health scores exist.
- CS owns renewals.

**Do not choose it when:**
- No health data.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Health signals.
- [ ] Value review template.
- [ ] Education content.
- [ ] Exec sponsor (PB-75).

## 4. Architecture

```mermaid
flowchart LR
    S0["Health drop before renewal"]
    S1["CS diagnoses cause"]
    S2["Value review +
targeted education"]
    S3["Exec sponsor note
if strategic"]
    S4["Track saves"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Health drop | 120 days before renewal | CS review |
| Champion left | Any | New champion plan (PB-63 inverse) |

## 6. Branch Logic

```mermaid
flowchart TD
    A["At-risk account"] --> Q1{"Cause"}
    Q1 -- "Low adoption" --> E["Education + value review"]
    Q1 -- "Champion left" --> C["New champion plan"]
    Q1 -- "Product gap" --> P["Roadmap conversation"]
    Q1 -- "Budget" --> V["Value review first"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nCS value reviews"]
    L2["Level 2: Advanced\nMarketing assists"]
    L3["Level 3: Expert\nPredictive program"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | CS-led value reviews for at-risk accounts. | Health data. | Saves tracked. |
| **2. Advanced** | Marketing-supplied education and value templates; exec notes. | Content; sponsors. | Save rate measurable. |
| **3. Expert** | Predictive risk scoring; automated adoption campaigns; churn reasons feed product. | Data science. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

Renewal conversation scheduled with value review.

## 9. Exclusions & Fatigue Controls

- No expansion offers to at-risk accounts (PB-14 rule).

## 10. Measurement & Attribution Caveats

1. Gross retention of at-risk cohort; save rate.

## 11. Test Plan

1. Compare treated vs untreated at-risk accounts (randomize if ethical and feasible).

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| PLG | Automated in-app re-engagement. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Discounting first.
2. Upselling at-risk accounts.

## 14. Next Decision

- Keep tactics with best save rates.

## 15. YAML Spec

```yaml
playbook_id: PB-97
name: Renewal-Risk Save Play (Marketing-Assisted)
status: ESTABLISHED
version: 1.0.0
category: Customer & Expansion
entry_level: Advanced
autonomy_tier: L2_DRAFT_ONLY
funnel_stage: Retention
triggers:
- signal: Health drop
  rule: 120 days before renewal
  action: CS review
- signal: Champion left
  rule: Any
  action: New champion plan (PB-63 inverse)
levels:
  basic: CS-led value reviews for at-risk accounts.
  advanced: Marketing-supplied education and value templates; exec notes.
  expert: Predictive risk scoring; automated adoption campaigns; churn reasons feed product.
exclusions:
- No expansion offers to at-risk accounts (PB-14 rule).
measurement:
  primary: Gross retention of at-risk cohort; save rate.
```

---

## Related Playbooks & Templates

- [PB-14](./14-customer-expansion-and-cross-sell-waterfall.md) · [PB-75](./75-executive-sponsor-program.md) · [PB-96](./96-customer-education-academy-and-certification.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
