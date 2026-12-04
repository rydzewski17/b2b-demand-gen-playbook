# `[ESTABLISHED]` PB-66: Technographic Change Trigger (Tool Added, Removed, or Renewing)

> **Playbook ID:** `PB-66` | **Lifecycle Status:** `ESTABLISHED`: the mechanics are documented by platforms or are standard practice. Every threshold is a planning default until your own data replaces it (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)) | **Category:** Signal-Based Outbound | **Entry Level:** Advanced | **Funnel Stage:** Creation → capture | **Best Fit Motions:** Mid-Market, Enterprise | **Autonomy Tier:** `L2`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| Technographic data reveals installed tools | **Established in practice; accuracy varies** | Verify with sales conversations. |
| Complementary tool adoption indicates readiness | **Plausible** | Category-dependent. |
| Conversion | **Unknown until measured** | Per change type. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Thesis

When an account adds a tool that works with yours, removes a competitor, or approaches a competitor's renewal, its readiness changes. PB-66 watches those changes, verifies them (technographic data can be wrong), and runs the matching play: integration story, switch story, or renewal-window story.

## 2. When to Choose PB-66

**Choose it when:**
- Technographic data covers your category.
- Integrations or competitive displacement are important.

**Do not choose it when:**
- Data accuracy is too low for your category.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Technographic data source.
- [ ] Change types and plays.
- [ ] Verification step.

## 4. Architecture

```mermaid
flowchart LR
    S0["Tool change detected"]
    S1["Verify (job posts,
site, sales)"]
    S2["Map to play:
integration, switch, renewal"]
    S3["Outreach + air cover"]
    S4["Track by change type"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Complementary tool added | Verified | Integration story (PB-18) |
| Competitor removed | Verified | Fast outreach: what are they using now? |
| Competitor renewal approaching | Estimated date | PB-03 / PB-13 switch window |

## 6. Branch Logic

```mermaid
flowchart TD
    C["Tech change"] --> Q1{"Verified?"}
    Q1 -- "No" --> X["Hold"]
    Q1 -- "Yes" --> Q2{"Change type"}
    Q2 -- "Complement added" --> I["Integration play"]
    Q2 -- "Competitor dropped" --> D["Fast discovery outreach"]
    Q2 -- "Renewal window" --> R["Switch-window play"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nNot yet"]
    L2["Level 2: Advanced\nWeekly verified review"]
    L3["Level 3: Expert\nAutomated triggers"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Not recommended at Basic. | n/a | Data source and plays exist. |
| **2. Advanced** | Weekly change review with verification and mapped plays. | Technographic data. | Plays produce meetings. |
| **3. Expert** | Changes feed PB-23 scores and trigger PB-10 blitzes automatically. | Scoring. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

Meeting about integration, replacement, or switch.

## 9. Exclusions & Fatigue Controls

- Customers.
- Unverified signals.

## 10. Measurement & Attribution Caveats

1. Meeting rate per change type.
2. Data accuracy rate from verification.

## 11. Test Plan

1. Quarterly review.

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| PLG | Integration-triggered in-app prompts. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Acting on unverified data.
2. Mentioning surveillance-like detail.

## 14. Next Decision

- Keep change types with best rates.

## 15. YAML Spec

```yaml
playbook_id: PB-66
name: Technographic Change Trigger (Tool Added, Removed, or Renewing)
status: ESTABLISHED
version: 1.0.0
category: Signal-Based Outbound
entry_level: Advanced
autonomy_tier: L2_DRAFT_ONLY
funnel_stage: Creation → capture
triggers:
- signal: Complementary tool added
  rule: Verified
  action: Integration story (PB-18)
- signal: Competitor removed
  rule: Verified
  action: 'Fast outreach: what are they using now?'
- signal: Competitor renewal approaching
  rule: Estimated date
  action: PB-03 / PB-13 switch window
levels:
  basic: Not recommended at Basic.
  advanced: Weekly change review with verification and mapped plays.
  expert: Changes feed PB-23 scores and trigger PB-10 blitzes automatically.
exclusions:
- Customers.
- Unverified signals.
measurement:
  primary: Meeting rate per change type.
```

---

## Related Playbooks & Templates

- [PB-03](./03-competitor-displacement-surround-sound.md) · [PB-18](./18-integration-partner-and-marketplace-co-marketing.md) · [PB-13](./13-closed-lost-and-stalled-opportunity-reengagement.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
