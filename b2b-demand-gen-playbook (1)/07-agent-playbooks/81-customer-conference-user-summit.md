# `[ESTABLISHED]` PB-81: Customer Conference / User Summit (Customers + Prospects)

> **Playbook ID:** `PB-81` | **Lifecycle Status:** `ESTABLISHED`: the mechanics are documented by platforms or are standard practice. Every threshold is a planning default until your own data replaces it (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)) | **Category:** Events & Field | **Entry Level:** Expert | **Funnel Stage:** Expansion + creation | **Best Fit Motions:** Mid-Market, Enterprise, PLG at scale | **Autonomy Tier:** `L2`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| User conferences drive advocacy and expansion | **Established in practice** | Common for established vendors. |
| High cost and effort | **Known constraint** | Requires a meaningful customer base. |
| Pipeline | **Unknown until measured** | Track attending accounts. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Thesis

Prospects trust customers more than vendors. A user summit where customers present how they succeed, with prospects invited, combines proof, community, and expansion. PB-81 designs the agenda around customer stories and runs separate tracks for customers (adoption, roadmap) and prospects (peer proof).

## 2. When to Choose PB-81

**Choose it when:**
- Large enough customer base to fill an event.
- Customers willing to present (PB-15).

**Do not choose it when:**
- Small customer base.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Customer speakers.
- [ ] Tracks for customers and prospects.
- [ ] Expansion and prospect follow-up plans.

## 4. Architecture

```mermaid
flowchart LR
    S0["Customer speakers"]
    S1["Tracks: adoption,
roadmap, peer proof"]
    S2["Prospects invited
to peer sessions"]
    S3["Expansion follow-up
(PB-14)"]
    S4["Prospect follow-up
(PB-16 cohorts)"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Prospect attended peer session | Any | Reference call offer |
| Customer attended advanced session | Any | Expansion conversation via CSM |

## 6. Branch Logic

```mermaid
flowchart TD
    A["Attendee"] --> Q1{"Customer?"}
    Q1 -- "Yes" --> E["PB-14 expansion\n+ PB-15 advocacy"]
    Q1 -- "No" --> P["Prospect: reference\ncall + PB-16 follow-up"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nNot applicable"]
    L2["Level 2: Advanced\nRegional user groups"]
    L3["Level 3: Expert\nFlagship conference"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Not applicable at Basic. | n/a | Customer base established. |
| **2. Advanced** | Customer day or regional user group meetups. | Customer advocates. | Attendance and outcomes good. |
| **3. Expert** | Annual flagship conference with tracks, partners, and prospect program. | Event team; budget. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

Prospect reference calls and meetings; customer expansion conversations.

## 9. Exclusions & Fatigue Controls

- Competitors.

## 10. Measurement & Attribution Caveats

1. Expansion and new pipeline from attending accounts at 180 days.

## 11. Test Plan

1. Annual comparison vs matched accounts.

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| PLG | Community-led user conference. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Vendor keynote-heavy agenda.
2. No prospect follow-up.

## 14. Next Decision

- Continue if attending accounts outperform.

## 15. YAML Spec

```yaml
playbook_id: PB-81
name: Customer Conference / User Summit (Customers + Prospects)
status: ESTABLISHED
version: 1.0.0
category: Events & Field
entry_level: Expert
autonomy_tier: L2_DRAFT_ONLY
funnel_stage: Expansion + creation
triggers:
- signal: Prospect attended peer session
  rule: Any
  action: Reference call offer
- signal: Customer attended advanced session
  rule: Any
  action: Expansion conversation via CSM
levels:
  basic: Not applicable at Basic.
  advanced: Customer day or regional user group meetups.
  expert: Annual flagship conference with tracks, partners, and prospect program.
exclusions:
- Competitors.
measurement:
  primary: Expansion and new pipeline from attending accounts at 180 days.
```

---

## Related Playbooks & Templates

- [PB-14](./14-customer-expansion-and-cross-sell-waterfall.md) · [PB-15](./15-customer-advocacy-referral-flywheel.md) · [PB-16](./16-executive-dinner-and-field-event-waterfall.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
