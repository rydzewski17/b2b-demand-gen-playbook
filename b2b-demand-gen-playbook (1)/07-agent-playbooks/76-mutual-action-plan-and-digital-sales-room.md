# `[ESTABLISHED]` PB-76: Mutual Action Plan & Digital Sales Room

> **Playbook ID:** `PB-76` | **Lifecycle Status:** `ESTABLISHED`: the mechanics are documented by platforms or are standard practice. Every threshold is a planning default until your own data replaces it (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)) | **Category:** ABM & Enterprise | **Entry Level:** Advanced | **Funnel Stage:** Opportunity | **Best Fit Motions:** Mid-Market, Enterprise | **Autonomy Tier:** `L2`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| Mutual action plans are a standard enterprise sales practice | **Established in practice** | Common in complex sales methods. |
| Digital sales rooms centralize deal content | **Established in practice** | Several platforms. |
| Effect on slippage | **Unknown until measured** | Compare deals with and without. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Thesis

Complex deals slip because nobody owns the next step on the buyer's side. A mutual action plan written with the champion (security review by date X, business case by date Y, legal by date Z) makes the path visible. A digital sales room holds the plan and assets in one place. Marketing supplies the assets each step needs.

## 2. When to Choose PB-76

**Choose it when:**
- Deals with 3+ steps after technical win.
- Champions willing to co-own a plan.

**Do not choose it when:**
- Transactional sales.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Plan template.
- [ ] Digital sales room or shared doc.
- [ ] Asset library mapped to plan steps (PB-24).

## 4. Architecture

```mermaid
flowchart LR
    S0["Champion agrees to plan"]
    S1["Steps, owners, dates"]
    S2["Assets per step in
shared room"]
    S3["Weekly plan review"]
    S4["Track slippage"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Step overdue | Any | AE + champion review; PB-24 gap check |
| New stakeholder added to room | Any | Send role asset |

## 6. Branch Logic

```mermaid
flowchart TD
    P["Plan step due"] --> Q1{"Complete?"}
    Q1 -- "Yes" --> N["Next step"]
    Q1 -- "No" --> Q2{"Blocked by a gap?"}
    Q2 -- "Yes" --> G["PB-24 gap asset"]
    Q2 -- "No" --> R["Re-date with champion"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nShared doc plans"]
    L2["Level 2: Advanced\nSales rooms"]
    L3["Level 3: Expert\nLinked to forecast"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Shared doc plan for deals above a size threshold. | Template. | Plans used in most large deals. |
| **2. Advanced** | Digital sales room with assets per step; engagement visible. | Platform. | Slippage measurable. |
| **3. Expert** | Plans linked to account hub (PB-74) and forecast; AI summaries of room activity for AEs. | Integrations. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

Plan agreement itself is the commitment signal.

## 9. Exclusions & Fatigue Controls

- Do not track buyer activity in ways not disclosed.

## 10. Measurement & Attribution Caveats

1. Close-date slippage for plan vs no-plan deals.

## 11. Test Plan

1. Two-quarter comparison.

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Mid-market | Short 4-step plan. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Vendor-only plans the buyer never agreed to.

## 14. Next Decision

- Make standard above deal-size threshold if slippage drops.

## 15. YAML Spec

```yaml
playbook_id: PB-76
name: Mutual Action Plan & Digital Sales Room
status: ESTABLISHED
version: 1.0.0
category: ABM & Enterprise
entry_level: Advanced
autonomy_tier: L2_DRAFT_ONLY
funnel_stage: Opportunity
triggers:
- signal: Step overdue
  rule: Any
  action: AE + champion review; PB-24 gap check
- signal: New stakeholder added to room
  rule: Any
  action: Send role asset
levels:
  basic: Shared doc plan for deals above a size threshold.
  advanced: Digital sales room with assets per step; engagement visible.
  expert: Plans linked to account hub (PB-74) and forecast; AI summaries of room activity for AEs.
exclusions:
- Do not track buyer activity in ways not disclosed.
measurement:
  primary: Close-date slippage for plan vs no-plan deals.
```

---

## Related Playbooks & Templates

- [PB-24](./24-in-pipeline-deal-acceleration-and-multithreading.md) · [PB-74](./74-account-specific-microsite-hub.md) · [PB-73](./73-buying-committee-mapping-and-role-content-kit.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
