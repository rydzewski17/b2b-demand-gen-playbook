# `[EXPERIMENTAL]` PB-113: Build-in-Public Founder Narrative

> **Playbook ID:** `PB-113` | **Lifecycle Status:** `EXPERIMENTAL` (Sandbox 20% Pool): a hypothesis with a bounded test and pre-registered pass/fail rules | **Category:** Thought Leadership & Creators | **Entry Level:** Basic | **Funnel Stage:** Creation | **Best Fit Motions:** PLG, SMB, early-stage startups | **Autonomy Tier:** `L2` (the founder decides what to share)

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| Building in public is popular with early-stage founders | **Established as a practice; effect unproven in B2B** | Varies by audience. |
| Sharing metrics has competitive and investor-relations risks | **Known risk** | Founder and board decide. |
| Transparency produces more qualified demand | **Hypothesis** | Tested here. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Hypothesis

**H1:** For early-stage B2B products whose buyers are founders or operators, a build-in-public series (real numbers, decisions, mistakes) produces more qualified signups per post than standard founder thought leadership.

**What is uncertain:**
- Whether buyers care.
- Competitive exposure.
- Sustaining honesty when numbers are bad.

## 2. When to Choose PB-113

**Choose it when:**
- Founder comfortable sharing.
- Buyers are founders or operators.

**Do not choose it when:**
- Board or investors object.
- Enterprise buyers who value discretion.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Sharing boundaries agreed with founder and board.
- [ ] Post series plan.
- [ ] Tracking links and SRA.

## 4. Architecture

```mermaid
flowchart LR
    S0["Sharing boundaries"]
    S1["Weekly build updates"]
    S2["Track signups and SRA"]
    S3["Compare with standard
founder posts"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Post drives signups | Tracking link | Note topic |
| Sensitive data request | Any | Decline per boundaries |

## 6. Branch Logic

```mermaid
flowchart TD
    P["Post"] --> Q1{"Type"}
    Q1 -- "Build in public" --> B["Track signups"]
    Q1 -- "Standard" --> S["Track signups"]
    B --> C["Compare per post"]
    S --> C
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nAlternating posts"]
    L2["Level 2: Advanced\nSeries + dashboard"]
    L3["Level 3: Expert\nOngoing narrative"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Alternate build-in-public and standard posts for 8 weeks. | Founder; tracking. | Comparison possible. |
| **2. Advanced** | Series with public dashboard of selected metrics. | Boundaries. | Readout passes. |
| **3. Expert** | Ongoing narrative integrated with launch weeks (PB-83). | Graduated test. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

Signup or demo via tracked links.

## 9. Exclusions & Fatigue Controls

- Customer data, confidential numbers outside boundaries.

## 10. Measurement & Attribution Caveats

1. Qualified signups per post by type; SRA.

## 11. Bounded Test

1. Pre-register; alternate post types for 8 weeks.

| Result | Decision |
| :--- | :--- |
| Pass | Graduate |
| Fail | Return to PB-54 |
| Inconclusive | Extend |

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Enterprise | Not recommended. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Sharing customer information.
2. Vanity metrics only.

## 14. Next Decision

- Graduate or return to PB-54.

## 15. YAML Spec

```yaml
playbook_id: PB-113
name: Build-in-Public Founder Narrative
status: EXPERIMENTAL
version: 1.0.0
category: Thought Leadership & Creators
entry_level: Basic
autonomy_tier: L2_DRAFT_ONLY
funnel_stage: Creation
triggers:
- signal: Post drives signups
  rule: Tracking link
  action: Note topic
- signal: Sensitive data request
  rule: Any
  action: Decline per boundaries
levels:
  basic: Alternate build-in-public and standard posts for 8 weeks.
  advanced: Series with public dashboard of selected metrics.
  expert: Ongoing narrative integrated with launch weeks (PB-83).
exclusions:
- Customer data, confidential numbers outside boundaries.
measurement:
  primary: Qualified signups per post by type; SRA.
budget_pool: SANDBOX_20_PCT
test:
  mde: null
  budget_cap_usd: null
  note: REQUIRED before launch
```

---

## Related Playbooks & Templates

- [PB-54](./54-founder-and-executive-linkedin-content-system.md) · [PB-83](./83-launch-week-campaign.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
