# `[ESTABLISHED]` PB-62: Analyst Relations → Shortlist Inclusion

> **Playbook ID:** `PB-62` | **Lifecycle Status:** `ESTABLISHED`: the mechanics are documented by platforms or are standard practice. Every threshold is a planning default until your own data replaces it (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)) | **Category:** Thought Leadership & Creators | **Entry Level:** Expert | **Funnel Stage:** Consideration | **Best Fit Motions:** Enterprise | **Autonomy Tier:** `L2`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| Enterprise buyers consult analyst research during vendor selection | **Established in practice** | Varies by category. |
| Analyst firms' evaluation processes have their own rules and fees | **Firm-specific** | Follow each firm's policy. |
| Pipeline effect | **Unknown until measured** | Win-loss interviews and SRA. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Thesis

In enterprise categories, analysts influence which vendors get shortlisted. PB-62 builds a briefing cadence, supplies customer references, and makes sure analysts can describe your product accurately. It does not try to buy placements.

## 2. When to Choose PB-62

**Choose it when:**
- Enterprise buyers in your category reference analysts.
- You have customer references and a clear roadmap story.

**Do not choose it when:**
- Category has no analyst coverage.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Analyst list by relevance.
- [ ] Briefing deck with proof.
- [ ] Customer reference program (PB-15).
- [ ] Win-loss question on analyst influence.

## 4. Architecture

```mermaid
flowchart LR
    S0["Analyst map"]
    S1["Regular briefings with
proof and references"]
    S2["Accurate descriptions in
research"]
    S3["Shortlist inclusion"]
    S4["Win-loss tracks influence"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Evaluation cycle announced | Any | Prepare submission early |
| Inaccurate description | Any | Request correction with evidence |

## 6. Branch Logic

```mermaid
flowchart TD
    A["Analyst"] --> Q1{"Covers our category\nfor our buyers?"}
    Q1 -- "No" --> X["Monitor only"]
    Q1 -- "Yes" --> B["Briefing cadence"]
    B --> Q2{"Described accurately?"}
    Q2 -- "No" --> C["Correct with evidence"]
    Q2 -- "Yes" --> K["Maintain"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nNot yet"]
    L2["Level 2: Advanced\nTwice-yearly briefings"]
    L3["Level 3: Expert\nFull AR program"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Not applicable at Basic. | n/a | Enterprise motion established. |
| **2. Advanced** | Briefings with top 3 analysts twice a year. | AR owner; references. | Accurate coverage. |
| **3. Expert** | Full AR program with evaluation submissions, customer references, and win-loss tracking. | Budget and references. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

Indirect; buyers contact you after shortlisting.

## 9. Exclusions & Fatigue Controls

- Do not misrepresent capabilities or roadmap.

## 10. Measurement & Attribution Caveats

1. Win-loss: analyst influence mentions.
2. Shortlist presence.

## 11. Test Plan

1. Annual review via win-loss.

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Mid-market | Peer review sites (PB-32) matter more. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Overpromising roadmap.
2. Briefing without references.

## 14. Next Decision

- Continue with analysts that buyers cite.

## 15. YAML Spec

```yaml
playbook_id: PB-62
name: Analyst Relations → Shortlist Inclusion
status: ESTABLISHED
version: 1.0.0
category: Thought Leadership & Creators
entry_level: Expert
autonomy_tier: L2_DRAFT_ONLY
funnel_stage: Consideration
triggers:
- signal: Evaluation cycle announced
  rule: Any
  action: Prepare submission early
- signal: Inaccurate description
  rule: Any
  action: Request correction with evidence
levels:
  basic: Not applicable at Basic.
  advanced: Briefings with top 3 analysts twice a year.
  expert: Full AR program with evaluation submissions, customer references, and win-loss tracking.
exclusions:
- Do not misrepresent capabilities or roadmap.
measurement:
  primary: 'Win-loss: analyst influence mentions.'
```

---

## Related Playbooks & Templates

- [PB-32](./32-review-site-category-capture-and-intent-retargeting.md) · [PB-15](./15-customer-advocacy-referral-flywheel.md) · [PB-98](./98-win-loss-interview-program.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
