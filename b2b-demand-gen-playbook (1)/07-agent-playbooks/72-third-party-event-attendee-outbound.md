# `[ESTABLISHED]` PB-72: Third-Party Conference Pre/Post Outreach (Attendee & Speaker Signals)

> **Playbook ID:** `PB-72` | **Lifecycle Status:** `ESTABLISHED`: the mechanics are documented by platforms or are standard practice. Every threshold is a planning default until your own data replaces it (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)) | **Category:** Events & Field | **Entry Level:** Basic | **Funnel Stage:** Creation → hand-raiser | **Best Fit Motions:** All with conference-heavy markets | **Autonomy Tier:** `L2`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| Conferences concentrate ICP buyers in one place and time | **Established in practice** | Common field marketing. |
| Attendee lists are only available through lawful channels (sponsorship, opt-in scans) | **Legal and contractual requirement** | Never buy scraped attendee lists. |
| Meeting yield | **Unknown until measured** | Per event. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Thesis

An industry conference is a deadline that creates meetings: 'We will both be in Chicago next week'. PB-72 identifies TAL accounts and speakers attending, books meetings beforehand, and follows up afterwards with content from the event, using only lawful data.

## 2. When to Choose PB-72

**Choose it when:**
- ICP attends specific conferences.
- Your team attends.

**Do not choose it when:**
- Only purchased, non-consented lists available.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Event list.
- [ ] Lawful attendee signals: public speaker lists, sponsor lists, social posts, opt-in scans.
- [ ] Meeting slots.
- [ ] Post-event content.

## 4. Architecture

```mermaid
flowchart LR
    S0["Target conferences"]
    S1["Lawful attendee signals:
speakers, posts, sponsors"]
    S2["Pre-event meeting
invites"]
    S3["On-site meetings"]
    S4["Post-event follow-up
with event content"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| TAL contact posts they are attending | Any | Invite to meet |
| Speaker from TAL | Any | Comment on their talk, invite |
| Badge scan (opt-in) | Any | Follow-up within 48 hours |

## 6. Branch Logic

```mermaid
flowchart TD
    C["Contact attending"] --> Q1{"TAL account?"}
    Q1 -- "No" --> X["Booth traffic only"]
    Q1 -- "Yes" --> Q2{"Meeting booked\nbefore event?"}
    Q2 -- "Yes" --> M["Meeting on site"]
    Q2 -- "No" --> F["Post-event follow-up\nwith session takeaways"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nPre-event invites"]
    L2["Level 2: Advanced\nMeeting program"]
    L3["Level 3: Expert\nEvent portfolio by TAL"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Pre-event outreach to TAL attendees found via public posts and speaker lists. | TAL; team attending. | Meetings booked. |
| **2. Advanced** | Meeting program with exec involvement; post-event content; account air cover in event city. | Coordination. | Meeting-to-opportunity rate measurable. |
| **3. Expert** | Event portfolio chosen by TAL attendance data; side events (PB-79) and booth (PB-78) integrated. | Event analytics. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

Booked meeting at the event or a post-event session.

## 9. Exclusions & Fatigue Controls

- Scraped or purchased attendee lists without consent.
- Customers (invite to customer events instead).

## 10. Measurement & Attribution Caveats

1. Meetings per event; opportunities per meeting within 90 days.

## 11. Test Plan

1. Per-event review.

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| No booth | Meetings-only presence. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Buying attendee lists.
2. Generic 'visit our booth' emails.

## 14. Next Decision

- Keep events with best meeting-to-opportunity rates.

## 15. YAML Spec

```yaml
playbook_id: PB-72
name: Third-Party Conference Pre/Post Outreach (Attendee & Speaker Signals)
status: ESTABLISHED
version: 1.0.0
category: Events & Field
entry_level: Basic
autonomy_tier: L2_DRAFT_ONLY
funnel_stage: Creation → hand-raiser
triggers:
- signal: TAL contact posts they are attending
  rule: Any
  action: Invite to meet
- signal: Speaker from TAL
  rule: Any
  action: Comment on their talk, invite
- signal: Badge scan (opt-in)
  rule: Any
  action: Follow-up within 48 hours
levels:
  basic: Pre-event outreach to TAL attendees found via public posts and speaker lists.
  advanced: Meeting program with exec involvement; post-event content; account air cover in event city.
  expert: Event portfolio chosen by TAL attendance data; side events (PB-79) and booth (PB-78) integrated.
exclusions:
- Scraped or purchased attendee lists without consent.
- Customers (invite to customer events instead).
measurement:
  primary: Meetings per event; opportunities per meeting within 90 days.
```

---

## Related Playbooks & Templates

- [PB-78](./78-trade-show-booth-waterfall.md) · [PB-79](./79-conference-side-event.md) · [PB-16](./16-executive-dinner-and-field-event-waterfall.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
