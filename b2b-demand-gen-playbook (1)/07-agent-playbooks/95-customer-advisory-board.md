# `[ESTABLISHED]` PB-95: Customer Advisory Board (CAB)

> **Playbook ID:** `PB-95` | **Lifecycle Status:** `ESTABLISHED`: the mechanics are documented by platforms or are standard practice. Every threshold is a planning default until your own data replaces it (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)) | **Category:** Customer & Expansion | **Entry Level:** Expert | **Funnel Stage:** Expansion + proof | **Best Fit Motions:** Enterprise, Mid-Market | **Autonomy Tier:** `L2`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| Advisory boards are standard for enterprise vendors | **Established in practice** | Common practice. |
| Members expect real influence | **Known requirement** | Show what changed because of them. |
| Effect on retention and references | **Unknown until measured** | Track members vs non-members. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Thesis

Strategic customers who help shape the roadmap become invested in your success. A CAB meets a few times a year, discusses real decisions, and sees outcomes. Marketing gains positioning insight and willing references; it must never feel like a sales event.

## 2. When to Choose PB-95

**Choose it when:**
- Strategic customers willing to commit time.
- Product leadership will listen and act.

**Do not choose it when:**
- Feedback would be ignored.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Charter and member criteria.
- [ ] Agenda on real decisions.
- [ ] Follow-up showing actions taken.

## 4. Architecture

```mermaid
flowchart LR
    S0["Select members"]
    S1["Meetings on real
decisions"]
    S2["Report back what changed"]
    S3["Advocacy opportunities
(PB-15)"]
    S4["Positioning insight"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Meeting | Quarterly or semiannual | Agenda + pre-reads |
| Action taken from input | Any | Tell members |

## 6. Branch Logic

```mermaid
flowchart TD
    M["Member input"] --> Q1{"Acted on?"}
    Q1 -- "Yes" --> T["Tell members"]
    Q1 -- "No" --> E["Explain why"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nNot applicable"]
    L2["Level 2: Advanced\nAdvisory calls"]
    L3["Level 3: Expert\nFormal CAB"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Not applicable at Basic. | n/a | Strategic customers exist. |
| **2. Advanced** | Informal advisory calls with 5 customers. | Product + CS time. | Insights used. |
| **3. Expert** | Formal CAB with charter, meetings, and reporting. | Executive commitment. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

Advocacy rungs (PB-15) for willing members.

## 9. Exclusions & Fatigue Controls

- No sales pitches in CAB meetings.

## 10. Measurement & Attribution Caveats

1. Member retention and expansion; references provided.

## 11. Test Plan

1. Annual review.

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Mid-market | Virtual CAB. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Using CAB as a sales event.
2. Ignoring input.

## 14. Next Decision

- Renew membership annually.

## 15. YAML Spec

```yaml
playbook_id: PB-95
name: Customer Advisory Board (CAB)
status: ESTABLISHED
version: 1.0.0
category: Customer & Expansion
entry_level: Expert
autonomy_tier: L2_DRAFT_ONLY
funnel_stage: Expansion + proof
triggers:
- signal: Meeting
  rule: Quarterly or semiannual
  action: Agenda + pre-reads
- signal: Action taken from input
  rule: Any
  action: Tell members
levels:
  basic: Not applicable at Basic.
  advanced: Informal advisory calls with 5 customers.
  expert: Formal CAB with charter, meetings, and reporting.
exclusions:
- No sales pitches in CAB meetings.
measurement:
  primary: Member retention and expansion; references provided.
```

---

## Related Playbooks & Templates

- [PB-15](./15-customer-advocacy-referral-flywheel.md) · [PB-14](./14-customer-expansion-and-cross-sell-waterfall.md) · [PB-27](./27-exp-owned-community-to-account-signal-pipeline.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
