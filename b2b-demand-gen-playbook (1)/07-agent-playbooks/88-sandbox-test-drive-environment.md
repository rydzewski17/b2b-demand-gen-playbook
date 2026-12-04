# `[ESTABLISHED]` PB-88: Sandbox / Test-Drive Environment with Sample Data

> **Playbook ID:** `PB-88` | **Lifecycle Status:** `ESTABLISHED`: the mechanics are documented by platforms or are standard practice. Every threshold is a planning default until your own data replaces it (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)) | **Category:** Product-Led & Conversion | **Entry Level:** Advanced | **Funnel Stage:** Consideration → conversion | **Best Fit Motions:** PLG/PLS, Mid-Market, DevTools | **Autonomy Tier:** `L3`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| Pre-loaded environments reduce time to value for evaluators | **Established in practice** | Common for complex products. |
| Sample data must be realistic | **Known requirement** | Never use real customer data. |
| Effect on SQOs | **Unknown until measured** | Compare sandbox users. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Thesis

Some products need data and setup before they show value. A sandbox loaded with realistic sample data lets evaluators try real workflows in minutes. PB-88 tracks what they try and offers a guided session matched to their workflow.

## 2. When to Choose PB-88

**Choose it when:**
- Product needs data to show value.
- Engineering can maintain sandbox.

**Do not choose it when:**
- Product is simple enough for a regular trial.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Sample dataset.
- [ ] Sandbox provisioning.
- [ ] Workflow tracking.
- [ ] Guided session offer.

## 4. Architecture

```mermaid
flowchart LR
    S0["Request sandbox"]
    S1["Pre-loaded environment"]
    S2["Guided tasks"]
    S3["Workflow signals"]
    S4["Guided session offer"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Completed guided task | Any | Offer session on that workflow |
| Inactive after day 2 | Any | Help email |

## 6. Branch Logic

```mermaid
flowchart TD
    S["Sandbox user"] --> Q1{"Completed a task?"}
    Q1 -- "Yes" --> O["Session offer for\nthat workflow"]
    Q1 -- "No" --> H["Help email"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nTours first"]
    L2["Level 2: Advanced\nShared sandbox"]
    L3["Level 3: Expert\nIndustry sandboxes"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Not recommended at Basic; use tours (PB-49). | n/a | Tours show demand. |
| **2. Advanced** | Shared sandbox with sample data and task tracking. | Engineering. | Sandbox users convert. |
| **3. Expert** | Personalized sandboxes by industry; PQL routing. | Provisioning. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

Guided session request.

## 9. Exclusions & Fatigue Controls

- No real customer data.

## 10. Measurement & Attribution Caveats

1. Task completion; sessions; SQOs.

## 11. Test Plan

1. Compare sandbox vs tour users.

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| DevTools | API sandbox with keys. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Empty sandbox.
2. No guidance.

## 14. Next Decision

- Scale if conversion is good.

## 15. YAML Spec

```yaml
playbook_id: PB-88
name: Sandbox / Test-Drive Environment with Sample Data
status: ESTABLISHED
version: 1.0.0
category: Product-Led & Conversion
entry_level: Advanced
autonomy_tier: L3_SUPERVISED_CLOSED_LOOP
funnel_stage: Consideration → conversion
triggers:
- signal: Completed guided task
  rule: Any
  action: Offer session on that workflow
- signal: Inactive after day 2
  rule: Any
  action: Help email
levels:
  basic: Not recommended at Basic; use tours (PB-49).
  advanced: Shared sandbox with sample data and task tracking.
  expert: Personalized sandboxes by industry; PQL routing.
exclusions:
- No real customer data.
measurement:
  primary: Task completion; sessions; SQOs.
```

---

## Related Playbooks & Templates

- [PB-49](./49-interactive-demo-gallery.md) · [PB-17](./17-free-trial-activation-to-pql-handraiser.md) · [PB-48](./48-developer-docs-as-acquisition.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
