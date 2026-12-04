# `[ESTABLISHED]` PB-99: Shared Messaging Channels for Late-Stage Deals & Onboarding

> **Playbook ID:** `PB-99` | **Lifecycle Status:** `ESTABLISHED`: the mechanics are documented by platforms or are standard practice. Every threshold is a planning default until your own data replaces it (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)) | **Category:** Communities & Peer | **Entry Level:** Advanced | **Funnel Stage:** Opportunity → onboarding | **Best Fit Motions:** Mid-Market, Enterprise, PLG/PLS | **Autonomy Tier:** `L2`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| Shared channels between companies are supported by major workplace chat tools | **Established (platform features)** | Check each buyer's security policy. |
| Responsiveness influences vendor choice | **Established in practice** | Common observation. |
| Effect on cycle time | **Unknown until measured** | Compare deals. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Thesis

Late-stage buyers have many small questions. A shared channel with the right experts answers them in hours, not days, and shows how you will treat them as a customer. PB-99 opens channels only with buyer agreement and closes them cleanly.

## 2. When to Choose PB-99

**Choose it when:**
- Buyers use compatible chat tools and allow shared channels.

**Do not choose it when:**
- Buyer security policy forbids it.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Channel guidelines.
- [ ] Expert roster.
- [ ] Response time commitment.

## 4. Architecture

```mermaid
flowchart LR
    S0["Buyer agrees"]
    S1["Shared channel opened"]
    S2["Experts answer fast"]
    S3["Continues into onboarding"]
    S4["Track cycle time"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Question unanswered 4 business hours | Planning default | Escalate |
| Deal lost | Any | Close channel politely |

## 6. Branch Logic

```mermaid
flowchart TD
    D["Late-stage deal"] --> Q1{"Buyer allows\nshared channel?"}
    Q1 -- "No" --> E["Email + calls"]
    Q1 -- "Yes" --> C["Open channel"]
    C --> Q2{"Won?"}
    Q2 -- "Yes" --> O["Onboarding channel"]
    Q2 -- "No" --> X["Close politely"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nNot yet"]
    L2["Level 2: Advanced\nStage 3+ channels"]
    L3["Level 3: Expert\nSummaries + expansion"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Not recommended at Basic. | n/a | Late-stage deal volume. |
| **2. Advanced** | Channels for Stage 3+ deals with expert roster. | Tooling; roster. | Cycle time measurable. |
| **3. Expert** | Channel insights summarized for AEs; channel continues into PB-14 expansion. | AI summaries. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

Questions in channel signal engagement; tracked as roles engaged.

## 9. Exclusions & Fatigue Controls

- Sensitive data in channels against policy.

## 10. Measurement & Attribution Caveats

1. Cycle time; questions answered; win rate.

## 11. Test Plan

1. Compare channel vs non-channel deals.

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| PLG | Shared channels for large team signups. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Slow answers in a channel meant to show speed.

## 14. Next Decision

- Standardize if cycle time drops.

## 15. YAML Spec

```yaml
playbook_id: PB-99
name: Shared Messaging Channels for Late-Stage Deals & Onboarding
status: ESTABLISHED
version: 1.0.0
category: Communities & Peer
entry_level: Advanced
autonomy_tier: L2_DRAFT_ONLY
funnel_stage: Opportunity → onboarding
triggers:
- signal: Question unanswered 4 business hours
  rule: Planning default
  action: Escalate
- signal: Deal lost
  rule: Any
  action: Close channel politely
levels:
  basic: Not recommended at Basic.
  advanced: Channels for Stage 3+ deals with expert roster.
  expert: Channel insights summarized for AEs; channel continues into PB-14 expansion.
exclusions:
- Sensitive data in channels against policy.
measurement:
  primary: Cycle time; questions answered; win rate.
```

---

## Related Playbooks & Templates

- [PB-24](./24-in-pipeline-deal-acceleration-and-multithreading.md) · [PB-76](./76-mutual-action-plan-and-digital-sales-room.md) · [PB-14](./14-customer-expansion-and-cross-sell-waterfall.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
