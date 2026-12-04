# `[ESTABLISHED]` PB-75: Executive Sponsor Program (Exec-to-Exec)

> **Playbook ID:** `PB-75` | **Lifecycle Status:** `ESTABLISHED`: the mechanics are documented by platforms or are standard practice. Every threshold is a planning default until your own data replaces it (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)) | **Category:** ABM & Enterprise | **Entry Level:** Expert | **Funnel Stage:** Opportunity → expansion | **Best Fit Motions:** Enterprise | **Autonomy Tier:** `L2`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| Executive engagement is common in enterprise sales | **Established in practice** | See [Motion 01](../02-gtm-motions/01-enterprise-abm-sales-led.md). |
| Executive time is scarce | **Constraint** | Ration by tier and moment. |
| Effect on win rate | **Unknown until measured** | Compare sponsored vs non-sponsored deals. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Thesis

Senior buyers want to know someone senior on the vendor side is accountable. PB-75 pairs executives with Tier 1 accounts, and uses them at specific moments: first meeting with the economic buyer, business case review, escalation, renewal. It does not use them for generic check-ins.

## 2. When to Choose PB-75

**Choose it when:**
- Enterprise deals with economic buyers at VP+ level.
- Executives agree to time commitment.

**Do not choose it when:**
- Executives cannot commit time.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Sponsor-account pairing.
- [ ] Moment list.
- [ ] Briefing template from AE.

## 4. Architecture

```mermaid
flowchart LR
    S0["Tier 1 account"]
    S1["Executive sponsor paired"]
    S2["Engaged at defined
moments only"]
    S3["AE briefs before
each touch"]
    S4["Track sponsored outcomes"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Economic buyer meeting | Stage 2+ | Sponsor attends or sends note |
| Deal stalled at Stage 3+ | PB-24 momentum gap | Sponsor note |
| Renewal in 120 days | Customer | Sponsor check-in |

## 6. Branch Logic

```mermaid
flowchart TD
    D["Tier 1 deal moment"] --> Q1{"Defined sponsor moment?"}
    Q1 -- "No" --> X["AE handles"]
    Q1 -- "Yes" --> B["AE briefs sponsor"]
    B --> S["Sponsor touch"]
    S --> L["Log outcome"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nNot applicable"]
    L2["Level 2: Advanced\nNot applicable"]
    L3["Level 3: Expert\nFull sponsor program"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Not applicable at Basic. | n/a | Enterprise motion exists. |
| **2. Advanced** | Not applicable without Tier 1 program. | n/a | PB-23 Tier 1 running. |
| **3. Expert** | Sponsor pairing for Tier 1, defined moments, briefing template, outcome tracking. | Exec commitment. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

Economic buyer engagement; tracked as role engaged.

## 9. Exclusions & Fatigue Controls

- No sponsor touches without AE briefing.

## 10. Measurement & Attribution Caveats

1. Win rate and cycle time for sponsored vs comparable non-sponsored deals.

## 11. Test Plan

1. Annual review.

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Large customers | Sponsor continues post-sale (PB-14). |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Generic exec check-ins.
2. Unbriefed sponsors.

## 14. Next Decision

- Continue for accounts where sponsors moved deals.

## 15. YAML Spec

```yaml
playbook_id: PB-75
name: Executive Sponsor Program (Exec-to-Exec)
status: ESTABLISHED
version: 1.0.0
category: ABM & Enterprise
entry_level: Expert
autonomy_tier: L2_DRAFT_ONLY
funnel_stage: Opportunity → expansion
triggers:
- signal: Economic buyer meeting
  rule: Stage 2+
  action: Sponsor attends or sends note
- signal: Deal stalled at Stage 3+
  rule: PB-24 momentum gap
  action: Sponsor note
- signal: Renewal in 120 days
  rule: Customer
  action: Sponsor check-in
levels:
  basic: Not applicable at Basic.
  advanced: Not applicable without Tier 1 program.
  expert: Sponsor pairing for Tier 1, defined moments, briefing template, outcome tracking.
exclusions:
- No sponsor touches without AE briefing.
measurement:
  primary: Win rate and cycle time for sponsored vs comparable non-sponsored deals.
```

---

## Related Playbooks & Templates

- [PB-24](./24-in-pipeline-deal-acceleration-and-multithreading.md) · [PB-23](./23-tiered-abm-orchestration-1to1-1tofew-1tomany.md) · [PB-65](./65-funding-leadership-and-mna-triggers.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
