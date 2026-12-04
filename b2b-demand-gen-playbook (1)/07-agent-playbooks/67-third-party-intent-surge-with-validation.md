# `[ESTABLISHED]` PB-67: Third-Party Intent Surge with Validation & Holdout

> **Playbook ID:** `PB-67` | **Lifecycle Status:** `ESTABLISHED`: third-party intent data products are widely sold; their accuracy and predictive value vary by vendor and category. Every threshold is a planning default until your own data replaces it (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)) | **Category:** Signal-Based Outbound | **Entry Level:** Advanced | **Funnel Stage:** Creation → consideration | **Best Fit Motions:** Mid-Market, Enterprise | **Autonomy Tier:** `L3`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| Intent vendors infer topic research from content consumption across networks | **Established in practice; methods vary** | Ask vendors for methodology. |
| Intent surges are noisy | **Known risk** | Validate with first-party signals. |
| Predictive value for your category | **Unknown until measured** | Holdout required. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Thesis

Third-party intent can tell you which accounts are researching a topic before they visit your site, but it is noisy. PB-67 uses it as one input: surges are validated against first-party engagement and fit, and a held-out set of surging accounts is never worked so you can see whether the signal predicts anything.

## 2. When to Choose PB-67

**Choose it when:**
- Intent data license.
- TAL and first-party engagement tracking.

**Do not choose it when:**
- No way to validate or hold out.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Intent topics mapped to your problems.
- [ ] Validation rule (fit + first-party signal).
- [ ] Holdout share.
- [ ] Plays per validated surge.

## 4. Architecture

```mermaid
flowchart LR
    S0["Intent surge"]
    S1["Fit + first-party
validation"]
    S2["Holdout share kept
unworked"]
    S3["Validated: ads + SDR
research"]
    S4["Compare meetings vs holdout"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Surge on core topic | Score above vendor threshold | Validate |
| Validated surge | Fit + first-party signal | Ads + SDR research task |
| Surge only, no first-party | Any | Light ads only |

## 6. Branch Logic

```mermaid
flowchart TD
    S["Intent surge"] --> Q1{"ICP fit?"}
    Q1 -- "No" --> X["Ignore"]
    Q1 -- "Yes" --> Q2{"In holdout?"}
    Q2 -- "Yes" --> H["No action, track"]
    Q2 -- "No" --> Q3{"First-party signal too?"}
    Q3 -- "Yes" --> F["Ads + SDR research"]
    Q3 -- "No" --> L["Light ads only"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nNot yet"]
    L2["Level 2: Advanced\nValidated + holdout"]
    L3["Level 3: Expert\nLift-weighted scoring"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Not recommended at Basic. | n/a | License and TAL exist. |
| **2. Advanced** | Validated surges to ads + SDR with a 20% holdout. | Validation rule; holdout. | Holdout shows predictive value. |
| **3. Expert** | Intent weighted in PB-23 score according to measured lift; feeds PB-10. | Scoring. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

Outreach about the topic, never about 'your research activity'.

## 9. Exclusions & Fatigue Controls

- Customers.
- Never cite intent data in outreach.

## 10. Measurement & Attribution Caveats

1. Meetings per 100 surging accounts vs holdout.
2. Validation rate.

## 11. Test Plan

1. 20% holdout for two quarters.

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Enterprise | Tier 1 only with exec plays. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Treating every surge as hot.
2. No holdout.
3. Citing intent data.

## 14. Next Decision

- Renew the license only if holdout shows lift.

## 15. YAML Spec

```yaml
playbook_id: PB-67
name: Third-Party Intent Surge with Validation & Holdout
status: ESTABLISHED
version: 1.0.0
category: Signal-Based Outbound
entry_level: Advanced
autonomy_tier: L3_SUPERVISED_CLOSED_LOOP
funnel_stage: Creation → consideration
triggers:
- signal: Surge on core topic
  rule: Score above vendor threshold
  action: Validate
- signal: Validated surge
  rule: Fit + first-party signal
  action: Ads + SDR research task
- signal: Surge only, no first-party
  rule: Any
  action: Light ads only
levels:
  basic: Not recommended at Basic.
  advanced: Validated surges to ads + SDR with a 20% holdout.
  expert: Intent weighted in PB-23 score according to measured lift; feeds PB-10.
exclusions:
- Customers.
- Never cite intent data in outreach.
measurement:
  primary: Meetings per 100 surging accounts vs holdout.
```

---

## Related Playbooks & Templates

- [PB-10](./10-exp-dark-funnel-trigger-to-instant-surround-sound.md) · [PB-23](./23-tiered-abm-orchestration-1to1-1tofew-1tomany.md) · [PB-32](./32-review-site-category-capture-and-intent-retargeting.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
