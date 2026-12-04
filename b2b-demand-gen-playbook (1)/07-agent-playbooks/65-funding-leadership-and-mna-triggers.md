# `[ESTABLISHED]` PB-65: Funding, Leadership Change & M&A Triggers

> **Playbook ID:** `PB-65` | **Lifecycle Status:** `ESTABLISHED`: the mechanics are documented by platforms or are standard practice. Every threshold is a planning default until your own data replaces it (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)) | **Category:** Signal-Based Outbound | **Entry Level:** Basic | **Funnel Stage:** Creation | **Best Fit Motions:** All | **Autonomy Tier:** `L2`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| New leaders and funding often trigger new initiatives and budgets | **Established in practice** | Common sales trigger. |
| Everyone contacts newly funded companies | **Known risk** | Be more specific than competitors. |
| Conversion | **Unknown until measured** | Per trigger. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Thesis

New money, a new leader, or a merger changes priorities. The window is real but crowded: newly funded founders get dozens of emails. PB-65 waits for the right moment per trigger (e.g., new leaders often set plans in their first months) and leads with something specific to their situation.

## 2. When to Choose PB-65

**Choose it when:**
- Trigger data available.
- Your offer fits the post-trigger agenda.

**Do not choose it when:**
- You would only send generic congratulations-plus-pitch.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Trigger feeds.
- [ ] Timing rules per trigger.
- [ ] Message angles per trigger.
- [ ] Account air cover option.

## 4. Architecture

```mermaid
flowchart LR
    S0["Trigger detected"]
    S1["ICP and timing check"]
    S2["Air cover ads to account"]
    S3["Specific outreach at
the right moment"]
    S4["Track by trigger"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| New leader in buyer role | Planning default: 30–60 days after start | Outreach with a first-90-days resource |
| Funding round | Planning default: 2–6 weeks after | Outreach on scaling problem |
| Merger or acquisition | After close | Outreach on consolidation or integration |

## 6. Branch Logic

```mermaid
flowchart TD
    T["Trigger"] --> Q1{"ICP?"}
    Q1 -- "No" --> X["Ignore"]
    Q1 -- "Yes" --> Q2{"Trigger type"}
    Q2 -- "New leader" --> L["Wait 30-60 days,\nthen first-90-days resource"]
    Q2 -- "Funding" --> F["2-6 weeks, scaling angle"]
    Q2 -- "M and A" --> M["After close,\nconsolidation angle"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nManual triggers"]
    L2["Level 2: Advanced\nAutomated + timing"]
    L3["Level 3: Expert\nWeighted + exec notes"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Manual monitoring of TAL triggers; personal outreach. | TAL; news alerts. | Triggers produce meetings. |
| **2. Advanced** | Automated feeds with timing rules and drafts; account air cover. | Data source; ads. | Trigger types ranked. |
| **3. Expert** | Triggers weighted in PB-23 scoring; exec-to-exec notes for Tier 1 (PB-75). | Scoring; exec program. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

Meeting about their new agenda.

## 9. Exclusions & Fatigue Controls

- Customers (route to account owner).

## 10. Measurement & Attribution Caveats

1. Meeting rate per trigger type.

## 11. Test Plan

1. Quarterly comparison by trigger.

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Enterprise | New leader programs with exec sponsor. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Congratulations + pitch on day one.
2. Ignoring timing.

## 14. Next Decision

- Keep triggers with best rates.

## 15. YAML Spec

```yaml
playbook_id: PB-65
name: Funding, Leadership Change & M&A Triggers
status: ESTABLISHED
version: 1.0.0
category: Signal-Based Outbound
entry_level: Basic
autonomy_tier: L2_DRAFT_ONLY
funnel_stage: Creation
triggers:
- signal: New leader in buyer role
  rule: 'Planning default: 30–60 days after start'
  action: Outreach with a first-90-days resource
- signal: Funding round
  rule: 'Planning default: 2–6 weeks after'
  action: Outreach on scaling problem
- signal: Merger or acquisition
  rule: After close
  action: Outreach on consolidation or integration
levels:
  basic: Manual monitoring of TAL triggers; personal outreach.
  advanced: Automated feeds with timing rules and drafts; account air cover.
  expert: Triggers weighted in PB-23 scoring; exec-to-exec notes for Tier 1 (PB-75).
exclusions:
- Customers (route to account owner).
measurement:
  primary: Meeting rate per trigger type.
```

---

## Related Playbooks & Templates

- [PB-64](./64-hiring-signal-outbound.md) · [PB-63](./63-champion-job-change-follow.md) · [PB-75](./75-executive-sponsor-program.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
