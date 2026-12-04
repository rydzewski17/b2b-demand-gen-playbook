# `[ESTABLISHED]` PB-80: Hosted Virtual Summit (Multi-Speaker, Category-Level)

> **Playbook ID:** `PB-80` | **Lifecycle Status:** `ESTABLISHED`: the mechanics are documented by platforms or are standard practice. Every threshold is a planning default until your own data replaces it (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)) | **Category:** Events & Field | **Entry Level:** Advanced | **Funnel Stage:** Creation | **Best Fit Motions:** Mid-Market, Enterprise, PLG | **Autonomy Tier:** `L2`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| Virtual summits build registrant lists and content | **Established in practice** | Attendance rates vary widely. |
| Outside speakers bring their audiences | **Established in practice** | Speaker promotion matters. |
| Pipeline | **Unknown until measured** | Cohort tracking. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Thesis

A summit with respected outside speakers attracts people who would never attend a vendor webinar. PB-80 treats the summit as a content factory and audience builder: every session becomes clips, articles, and follow-up offers, and attendee behavior splits into cohorts like PB-06.

## 2. When to Choose PB-80

**Choose it when:**
- Speakers available.
- Category audience exists.

**Do not choose it when:**
- Can only fill the agenda with your own staff.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Speaker lineup.
- [ ] Platform.
- [ ] Promotion via speakers and partners.
- [ ] Session-based follow-up.

## 4. Architecture

```mermaid
flowchart LR
    S0["Outside speakers"]
    S1["Speaker and partner
promotion"]
    S2["Live summit"]
    S3["Session-based cohorts"]
    S4["Clips and content library"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Attended a session | Any | Session-specific follow-up |
| Registered no-show | Any | Replay with highlights |
| Asked question in Q&A | Any | Personal follow-up |

## 6. Branch Logic

```mermaid
flowchart TD
    R["Registrant"] --> Q1{"Attended?"}
    Q1 -- "No" --> RP["Replay highlights"]
    Q1 -- "Yes" --> Q2{"Asked a question\nor stayed 2+ sessions?"}
    Q2 -- "Yes" --> H["Personal follow-up"]
    Q2 -- "No" --> S["Session-topic nurture"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nRun PB-06 first"]
    L2["Level 2: Advanced\nAnnual summit"]
    L3["Level 3: Expert\nMedia brand"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Not recommended at Basic; run PB-06 first. | n/a | Webinar program works. |
| **2. Advanced** | Annual summit with 6–10 outside speakers and session cohorts. | Platform; production. | Registrants convert to pipeline. |
| **3. Expert** | Summit as a media brand with sponsors and a year-round content calendar. | Media team. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

Session-specific offer (assessment, working session).

## 9. Exclusions & Fatigue Controls

- Competitor attendees from follow-up.

## 10. Measurement & Attribution Caveats

1. Registrant-to-SQO cohort at 120 days.
2. Content reuse.

## 11. Test Plan

1. Post-event cohort review.

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| PLG | Product track with hands-on sessions. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. All-vendor speakers.
2. No content reuse.

## 14. Next Decision

- Repeat if cohorts convert.

## 15. YAML Spec

```yaml
playbook_id: PB-80
name: Hosted Virtual Summit (Multi-Speaker, Category-Level)
status: ESTABLISHED
version: 1.0.0
category: Events & Field
entry_level: Advanced
autonomy_tier: L2_DRAFT_ONLY
funnel_stage: Creation
triggers:
- signal: Attended a session
  rule: Any
  action: Session-specific follow-up
- signal: Registered no-show
  rule: Any
  action: Replay with highlights
- signal: Asked question in Q&A
  rule: Any
  action: Personal follow-up
levels:
  basic: Not recommended at Basic; run PB-06 first.
  advanced: Annual summit with 6–10 outside speakers and session cohorts.
  expert: Summit as a media brand with sponsors and a year-round content calendar.
exclusions:
- Competitor attendees from follow-up.
measurement:
  primary: Registrant-to-SQO cohort at 120 days.
```

---

## Related Playbooks & Templates

- [PB-06](./06-webinar-and-live-workshop-conversion-waterfall.md) · [PB-59](./59-short-form-clip-engine.md) · [PB-82](./82-hands-on-workshop-bootcamp.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
