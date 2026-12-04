# `[ESTABLISHED]` PB-78: Trade Show Booth Waterfall (Pre / At / Post)

> **Playbook ID:** `PB-78` | **Lifecycle Status:** `ESTABLISHED`: the mechanics are documented by platforms or are standard practice. Every threshold is a planning default until your own data replaces it (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)) | **Category:** Events & Field | **Entry Level:** Basic | **Funnel Stage:** Creation → hand-raiser | **Best Fit Motions:** All with trade-show markets | **Autonomy Tier:** `L2`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| Trade shows concentrate buyers | **Established in practice** | Varies by industry. |
| Badge scans without qualification produce low-quality leads | **Known risk** | Qualify at the booth. |
| Event ROI | **Unknown until measured** | Track meetings and opportunities. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Thesis

A booth without a plan collects badge scans of people who wanted a pen. PB-78 runs the show as a campaign: book meetings before, give a reason to visit (a live teardown, a benchmark readout), qualify every scan with a quick note, and follow up within 48 hours by tier.

## 2. When to Choose PB-78

**Choose it when:**
- ICP attends the show.
- Budget for booth and staff.

**Do not choose it when:**
- Show audience is mostly non-ICP.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Pre-event meeting plan (PB-72).
- [ ] Booth hook (demo, teardown, benchmark).
- [ ] Scan qualification fields.
- [ ] Follow-up by tier.

## 4. Architecture

```mermaid
flowchart LR
    S0["Pre-event meetings"]
    S1["Booth hook:
teardown or benchmark"]
    S2["Scan + quick qualifier"]
    S3["Tiered follow-up
in 48 hours"]
    S4["Track opps at 90 days"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Scan with 'evaluating now' | Booth qualifier | Sales follow-up in 24h |
| Scan with 'interested later' | Qualifier | Nurture with event content |
| Scan for swag only | Qualifier | No follow-up |

## 6. Branch Logic

```mermaid
flowchart TD
    S["Booth scan"] --> Q1{"Qualifier"}
    Q1 -- "Evaluating now" --> H["Sales within 24h"]
    Q1 -- "Later" --> N["Event-content nurture"]
    Q1 -- "Swag only" --> X["No follow-up"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nHook + qualifier"]
    L2["Level 2: Advanced\nMeetings + tiers"]
    L3["Level 3: Expert\nIntegrated portfolio"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Booth with hook and scan qualifier; 48-hour follow-up. | Booth; staff. | Scans qualified consistently. |
| **2. Advanced** | Pre-booked meetings, account ads in event city, tiered follow-up. | Coordination. | Opportunities per event measurable. |
| **3. Expert** | Event selection by TAL attendance; integrated side events and executive dinners. | Portfolio data. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

'Evaluating now' scans and booked meetings.

## 9. Exclusions & Fatigue Controls

- Competitor staff.
- Swag-only scans.

## 10. Measurement & Attribution Caveats

1. Meetings and opportunities per event at 90 days; cost per opportunity.

## 11. Test Plan

1. Per-event post-mortem.

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Small budget | Meetings-only, no booth (PB-72). |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Uploading all scans as MQLs.
2. Slow follow-up.

## 14. Next Decision

- Keep shows with acceptable cost per opportunity.

## 15. YAML Spec

```yaml
playbook_id: PB-78
name: Trade Show Booth Waterfall (Pre / At / Post)
status: ESTABLISHED
version: 1.0.0
category: Events & Field
entry_level: Basic
autonomy_tier: L2_DRAFT_ONLY
funnel_stage: Creation → hand-raiser
triggers:
- signal: Scan with 'evaluating now'
  rule: Booth qualifier
  action: Sales follow-up in 24h
- signal: Scan with 'interested later'
  rule: Qualifier
  action: Nurture with event content
- signal: Scan for swag only
  rule: Qualifier
  action: No follow-up
levels:
  basic: Booth with hook and scan qualifier; 48-hour follow-up.
  advanced: Pre-booked meetings, account ads in event city, tiered follow-up.
  expert: Event selection by TAL attendance; integrated side events and executive dinners.
exclusions:
- Competitor staff.
- Swag-only scans.
measurement:
  primary: Meetings and opportunities per event at 90 days; cost per opportunity.
```

---

## Related Playbooks & Templates

- [PB-72](./72-third-party-event-attendee-outbound.md) · [PB-79](./79-conference-side-event.md) · [PB-16](./16-executive-dinner-and-field-event-waterfall.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
