# `[ESTABLISHED]` PB-82: Hands-On Workshop / Bootcamp

> **Playbook ID:** `PB-82` | **Lifecycle Status:** `ESTABLISHED`: the mechanics are documented by platforms or are standard practice. Every threshold is a planning default until your own data replaces it (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)) | **Category:** Events & Field | **Entry Level:** Advanced | **Funnel Stage:** Consideration → activation | **Best Fit Motions:** PLG, DevTools, Mid-Market | **Autonomy Tier:** `L2`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| Hands-on sessions create activation and skill | **Established in practice** | Common in developer and PLG marketing. |
| Attendance drop-off from registration | **Known risk** | Reminders and cohorts. |
| Pipeline | **Unknown until measured** | Activation to PQL. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Thesis

People trust tools they have successfully used. A workshop where attendees build something real in 60–90 minutes produces activated users, not just registrants. PB-82 runs workshops on practical skills, with the product as the natural tool.

## 2. When to Choose PB-82

**Choose it when:**
- Free tier or sandbox exists.
- Skill people want to learn.

**Do not choose it when:**
- Product requires setup attendees cannot do in the session.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Workshop curriculum.
- [ ] Sandbox accounts.
- [ ] Facilitator and helpers.
- [ ] Activation tracking (PB-17).

## 4. Architecture

```mermaid
flowchart LR
    S0["Practical skill topic"]
    S1["Registration + sandbox
prep"]
    S2["Hands-on session"]
    S3["Activation tracked"]
    S4["PQL follow-up (PB-17)"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Completed exercise | Any | PB-17 activation track |
| Dropped mid-session | Any | Recording + help offer |

## 6. Branch Logic

```mermaid
flowchart TD
    A["Attendee"] --> Q1{"Completed exercise?"}
    Q1 -- "Yes" --> P["PB-17 PQL track"]
    Q1 -- "No" --> H["Help offer + recording"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nMonthly workshop"]
    L2["Level 2: Advanced\nSeries + PQL tracking"]
    L3["Level 3: Expert\nCertification path"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Monthly live workshop on one skill. | Facilitator; sandbox. | Completion measurable. |
| **2. Advanced** | Workshop series with cohorts; completion to PQL tracking. | PB-17 integration. | Workshop PQLs convert. |
| **3. Expert** | Certification path (PB-96) and partner-delivered workshops. | Curriculum team. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

PQL path from PB-17.

## 9. Exclusions & Fatigue Controls

- Competitor staff.

## 10. Measurement & Attribution Caveats

1. Completion rate; PQLs and paid conversions from attendees.

## 11. Test Plan

1. Per-series review.

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Enterprise | Private workshop for one account's team. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Demo disguised as a workshop.

## 14. Next Decision

- Scale topics with best completion-to-PQL.

## 15. YAML Spec

```yaml
playbook_id: PB-82
name: Hands-On Workshop / Bootcamp
status: ESTABLISHED
version: 1.0.0
category: Events & Field
entry_level: Advanced
autonomy_tier: L2_DRAFT_ONLY
funnel_stage: Consideration → activation
triggers:
- signal: Completed exercise
  rule: Any
  action: PB-17 activation track
- signal: Dropped mid-session
  rule: Any
  action: Recording + help offer
levels:
  basic: Monthly live workshop on one skill.
  advanced: Workshop series with cohorts; completion to PQL tracking.
  expert: Certification path (PB-96) and partner-delivered workshops.
exclusions:
- Competitor staff.
measurement:
  primary: Completion rate; PQLs and paid conversions from attendees.
```

---

## Related Playbooks & Templates

- [PB-17](./17-free-trial-activation-to-pql-handraiser.md) · [PB-06](./06-webinar-and-live-workshop-conversion-waterfall.md) · [PB-96](./96-customer-education-academy-and-certification.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
