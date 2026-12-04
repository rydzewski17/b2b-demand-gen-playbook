# `[ESTABLISHED]` PB-98: Win-Loss Interview Program → Messaging & Playbook Loop

> **Playbook ID:** `PB-98` | **Lifecycle Status:** `ESTABLISHED`: the mechanics are documented by platforms or are standard practice. Every threshold is a planning default until your own data replaces it (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)) | **Category:** Customer & Expansion | **Entry Level:** Basic | **Funnel Stage:** Measurement + messaging | **Best Fit Motions:** All | **Autonomy Tier:** `L2`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| Win-loss interviews reveal real decision factors | **Established in practice** | Common PMM practice. |
| CRM loss reasons are often inaccurate | **Known issue** | Interviews correct them. |
| Effect on win rate | **Unknown until measured** | Track message changes. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Thesis

CRM says deals were lost on 'price'. Buyers often say something else. Interviews with recent winners and losers, ideally by someone neutral, reveal what actually decided the deal. PB-98 turns those findings into messaging changes, new assets, and better loss reasons for PB-13.

## 2. When to Choose PB-98

**Choose it when:**
- Enough closed deals to interview monthly.

**Do not choose it when:**
- No one to run interviews neutrally.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Interview guide.
- [ ] Neutral interviewer (PMM or third party).
- [ ] Findings log.
- [ ] Action owners.

## 4. Architecture

```mermaid
flowchart LR
    S0["Recent wins and losses"]
    S1["Neutral interviews"]
    S2["Findings log"]
    S3["Messaging and asset
changes"]
    S4["Loss reasons fed to PB-13"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Deal closed | Within 30 days | Invite to interview |
| Recurring finding | 3+ interviews | Action item |

## 6. Branch Logic

```mermaid
flowchart TD
    F["Finding"] --> Q1{"Recurring?"}
    Q1 -- "No" --> L["Log"]
    Q1 -- "Yes" --> Q2{"Type"}
    Q2 -- "Messaging" --> M["Update narrative"]
    Q2 -- "Asset gap" --> A["Build asset"]
    Q2 -- "Product" --> P["Send to product"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\n5 per quarter"]
    L2["Level 2: Advanced\nMonthly program"]
    L3["Level 3: Expert\nTranscripts + interviews"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | 5 interviews per quarter with a guide. | Interviewer. | Findings change something. |
| **2. Advanced** | Monthly interviews, findings log, action owners. | Program owner. | Win rate changes tracked. |
| **3. Expert** | Call transcripts mined alongside interviews; findings feed PB-109 and PB-53. | Transcript access. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

Not applicable; improves all hand-raiser paths.

## 9. Exclusions & Fatigue Controls

- No selling during interviews.

## 10. Measurement & Attribution Caveats

1. Actions taken; win rate trend in affected segments.

## 11. Test Plan

1. Quarterly review.

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Small company | Founder interviews. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Sales reps interviewing their own deals.
2. Findings without actions.

## 14. Next Decision

- Prioritize the most frequent findings.

## 15. YAML Spec

```yaml
playbook_id: PB-98
name: Win-Loss Interview Program → Messaging & Playbook Loop
status: ESTABLISHED
version: 1.0.0
category: Customer & Expansion
entry_level: Basic
autonomy_tier: L2_DRAFT_ONLY
funnel_stage: Measurement + messaging
triggers:
- signal: Deal closed
  rule: Within 30 days
  action: Invite to interview
- signal: Recurring finding
  rule: 3+ interviews
  action: Action item
levels:
  basic: 5 interviews per quarter with a guide.
  advanced: Monthly interviews, findings log, action owners.
  expert: Call transcripts mined alongside interviews; findings feed PB-109 and PB-53.
exclusions:
- No selling during interviews.
measurement:
  primary: Actions taken; win rate trend in affected segments.
```

---

## Related Playbooks & Templates

- [PB-13](./13-closed-lost-and-stalled-opportunity-reengagement.md) · [PB-53](./53-category-point-of-view-launch.md) · [PB-42](./42-bofu-pain-point-seo-pages.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
