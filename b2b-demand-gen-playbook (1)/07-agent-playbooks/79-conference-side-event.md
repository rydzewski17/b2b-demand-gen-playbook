# `[ESTABLISHED]` PB-79: Conference Side Event (Breakfast, Happy Hour, Roundtable)

> **Playbook ID:** `PB-79` | **Lifecycle Status:** `ESTABLISHED`: the mechanics are documented by platforms or are standard practice. Every threshold is a planning default until your own data replaces it (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)) | **Category:** Events & Field | **Entry Level:** Basic | **Funnel Stage:** Creation | **Best Fit Motions:** All | **Autonomy Tier:** `L2`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| Side events near conferences are a common low-cost field tactic | **Established in practice** | Field marketing practice. |
| Attendance is less predictable than at dinners | **Known risk** | Over-invite and confirm. |
| Pipeline | **Unknown until measured** | Track attending accounts. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Thesis

The ICP is already in town. A breakfast or small roundtable nearby, with a strong topic or co-host, gets meaningful time with buyers at a fraction of booth cost. PB-79 uses PB-16's cohort follow-up in a lighter format.

## 2. When to Choose PB-79

**Choose it when:**
- Major conference with ICP attendance.
- A topic or co-host that draws.

**Do not choose it when:**
- Conference rules prohibit nearby events during sessions.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Venue near conference.
- [ ] Co-host or topic.
- [ ] Invite list from TAL.
- [ ] Cohort follow-up (PB-16).

## 4. Architecture

```mermaid
flowchart LR
    S0["Conference with ICP"]
    S1["Side event near venue"]
    S2["Invites to TAL attendees"]
    S3["Event with peer discussion"]
    S4["Cohort follow-up"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| RSVP | Any | Reminder + agenda |
| Attended | Any | PB-16 cohort follow-up |

## 6. Branch Logic

```mermaid
flowchart TD
    I["Invited"] --> Q1{"Attended?"}
    Q1 -- "Yes" --> F["PB-16 cohort follow-up"]
    Q1 -- "No" --> S["Summary note"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nOne breakfast"]
    L2["Level 2: Advanced\nCo-hosted, TAL invites"]
    L3["Level 3: Expert\nRecurring series"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | One breakfast at the main industry show. | Venue; invites. | Attendance OK. |
| **2. Advanced** | Co-hosted events with partners (PB-94); TAL-targeted invites. | Partners. | Opportunities measurable. |
| **3. Expert** | Recurring side-event series across key conferences. | Field team. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

1:1 follow-up session.

## 9. Exclusions & Fatigue Controls

- Competitors.

## 10. Measurement & Attribution Caveats

1. Attending TAL accounts and opportunities at 90 days.

## 11. Test Plan

1. Per-event review.

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Enterprise | Dinner format (PB-16). |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Generic happy hour without a topic.
2. No follow-up.

## 14. Next Decision

- Repeat at conferences with best results.

## 15. YAML Spec

```yaml
playbook_id: PB-79
name: Conference Side Event (Breakfast, Happy Hour, Roundtable)
status: ESTABLISHED
version: 1.0.0
category: Events & Field
entry_level: Basic
autonomy_tier: L2_DRAFT_ONLY
funnel_stage: Creation
triggers:
- signal: RSVP
  rule: Any
  action: Reminder + agenda
- signal: Attended
  rule: Any
  action: PB-16 cohort follow-up
levels:
  basic: One breakfast at the main industry show.
  advanced: Co-hosted events with partners (PB-94); TAL-targeted invites.
  expert: Recurring side-event series across key conferences.
exclusions:
- Competitors.
measurement:
  primary: Attending TAL accounts and opportunities at 90 days.
```

---

## Related Playbooks & Templates

- [PB-16](./16-executive-dinner-and-field-event-waterfall.md) · [PB-72](./72-third-party-event-attendee-outbound.md) · [PB-78](./78-trade-show-booth-waterfall.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
