# `[ESTABLISHED]` PB-63: Champion Job-Change Follow (Former Users & Buyers)

> **Playbook ID:** `PB-63` | **Lifecycle Status:** `ESTABLISHED`: the mechanics are documented by platforms or are standard practice. Every threshold is a planning default until your own data replaces it (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)) | **Category:** Signal-Based Outbound | **Entry Level:** Basic | **Funnel Stage:** Creation | **Best Fit Motions:** All B2B with named users | **Autonomy Tier:** `L2`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| People who used a product before are more likely to bring it to a new employer | **Established in practice** | Common signal-based selling. |
| Job-change signals are available from data providers and LinkedIn | **Established in practice** | Check data terms. |
| Conversion rate | **Unknown until measured** | Track per signal. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Thesis

A champion who moves to a new company carries trust in your product with them. PB-63 watches for those moves and responds like a person, not a sequence: congratulations with no pitch, then a relevant offer once they have settled in, coordinated with the AE who knew them.

## 2. When to Choose PB-63

**Choose it when:**
- You have a list of champions and power users.
- A job-change data source is available.

**Do not choose it when:**
- No record of who the champions were.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Champion list from CRM and product usage.
- [ ] Job-change monitoring.
- [ ] ICP check for the new company.
- [ ] Personal note templates (edited by the sender).

## 4. Architecture

```mermaid
flowchart LR
    S0["Champion list"]
    S1["Job change detected"]
    S2["ICP check of new company"]
    S3["Congrats note,
no pitch"]
    S4["Offer after 30-60 days"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Champion moves to ICP company | Any | Congrats from the person who knew them |
| 30–60 days later | No reply needed | Relevant offer: what we did together, adapted |
| Moves to non-ICP company | Any | Congrats only |

## 6. Branch Logic

```mermaid
flowchart TD
    J["Job change detected"] --> Q1{"New company in ICP?"}
    Q1 -- "No" --> C["Congrats only"]
    Q1 -- "Yes" --> Q2{"Already a customer?"}
    Q2 -- "Yes" --> X["Inform account owner"]
    Q2 -- "No" --> N["Personal congrats\nfrom known contact"]
    N --> O["Offer at 30-60 days"]
    O --> Q3{"Interested?"}
    Q3 -- "Yes" --> HR["Meeting"]
    Q3 -- "No" --> K["Keep relationship"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nManual champion check"]
    L2["Level 2: Advanced\nAutomated alerts"]
    L3["Level 3: Expert\nChampion network"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Manual monthly check of top champions; personal notes. | Champion list. | Notes go out reliably. |
| **2. Advanced** | Automated job-change alerts; ICP check; AE tasks with drafts. | Data source; CRM tasks. | Meetings from champions measurable. |
| **3. Expert** | Champion network program: alumni community, early access, events; signals feed PB-23. | Program owner. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

A meeting with the person who knew them, about their new company's situation.

## 9. Exclusions & Fatigue Controls

- New company is a competitor or existing customer (route to account owner).

## 10. Measurement & Attribution Caveats

1. Meetings and SQOs per champion move.
2. Time from move to opportunity.

## 11. Test Plan

1. Track per quarter.

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| PLG | Use power users from product data. |
| Enterprise | Exec sponsors also. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Pitching in the congratulations message.
2. Sequence-style automation.

## 14. Next Decision

- Expand champion definition if conversion is good.

## 15. YAML Spec

```yaml
playbook_id: PB-63
name: Champion Job-Change Follow (Former Users & Buyers)
status: ESTABLISHED
version: 1.0.0
category: Signal-Based Outbound
entry_level: Basic
autonomy_tier: L2_DRAFT_ONLY
funnel_stage: Creation
triggers:
- signal: Champion moves to ICP company
  rule: Any
  action: Congrats from the person who knew them
- signal: 30–60 days later
  rule: No reply needed
  action: 'Relevant offer: what we did together, adapted'
- signal: Moves to non-ICP company
  rule: Any
  action: Congrats only
levels:
  basic: Manual monthly check of top champions; personal notes.
  advanced: Automated job-change alerts; ICP check; AE tasks with drafts.
  expert: 'Champion network program: alumni community, early access, events; signals feed PB-23.'
exclusions:
- New company is a competitor or existing customer (route to account owner).
measurement:
  primary: Meetings and SQOs per champion move.
```

---

## Related Playbooks & Templates

- [PB-13](./13-closed-lost-and-stalled-opportunity-reengagement.md) · [PB-15](./15-customer-advocacy-referral-flywheel.md) · [PB-23](./23-tiered-abm-orchestration-1to1-1tofew-1tomany.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
