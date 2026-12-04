# `[ESTABLISHED]` PB-58: Prospect-as-Guest Podcast (ABM Media Play)

> **Playbook ID:** `PB-58` | **Lifecycle Status:** `ESTABLISHED`: the mechanics are documented by platforms or are standard practice. Every threshold is a planning default until your own data replaces it (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)) | **Category:** ABM & Enterprise | **Entry Level:** Advanced | **Funnel Stage:** Creation → relationship | **Best Fit Motions:** Enterprise ABM, Advisory | **Autonomy Tier:** `L2`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| Hosting a show creates a reason to contact senior people | **Established in practice** | Common ABM media tactic. |
| Guests may perceive it as a sales trap | **Known risk** | Keep the show genuinely editorial. |
| Pipeline from guest accounts | **Unknown until measured** | Compare with matched accounts. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Thesis

Senior buyers rarely take sales meetings but often accept invitations to share their expertise. Your own show gives a genuine reason to meet: the guest gets a platform, you get a relationship. PB-58 keeps the show editorial (guests from customers, prospects, and neutral experts) and never turns the recording into a pitch.

## 2. When to Choose PB-58

**Choose it when:**
- Tier 1 accounts with senior people who value visibility.
- A credible host.
- Production capacity for 2–4 episodes a month.

**Do not choose it when:**
- The show would be an obvious sales funnel.
- No host with genuine curiosity.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Editorial theme tied to ICP problems.
- [ ] Guest mix rule (e.g., at least half not target accounts).
- [ ] Production workflow.
- [ ] Follow-up rules for AEs.

## 4. Architecture

```mermaid
flowchart LR
    S0["Editorial theme"]
    S1["Guest mix: customers,
prospects, experts"]
    S2["Recorded conversation,
no pitch"]
    S3["Guest gets clips
and promotion"]
    S4["Relationship follow-up
only if guest wants"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Episode published | Any | Send guest clips and thanks |
| Guest asks about your product | Any | AE conversation |
| Guest account later engages | PB-23 | Inform AE |

## 6. Branch Logic

```mermaid
flowchart TD
    G["Guest from target account"] --> Q1{"Recorded?"}
    Q1 -- "Yes" --> T["Thank, share clips"]
    T --> Q2{"Guest asked about\nwhat you do?"}
    Q2 -- "Yes" --> AE["AE conversation"]
    Q2 -- "No" --> R["Relationship only.\nInvite to events later"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nNot yet"]
    L2["Level 2: Advanced\nMonthly mixed show"]
    L3["Level 3: Expert\nShow + account plans"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Not recommended at Basic. | n/a | Credible host and theme exist. |
| **2. Advanced** | Monthly show with mixed guests and clip distribution. | Production. | Guests accept; episodes get audience. |
| **3. Expert** | Show integrated with PB-23 account plans; guest network forms an advisory community (PB-95). | ABM program. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

Only when the guest asks. The show's public audience gets a resource link.

## 9. Exclusions & Fatigue Controls

- No sales outreach citing the recording without the guest's interest.

## 10. Measurement & Attribution Caveats

1. Guest acceptance rate.
2. Opportunities from guest accounts vs matched accounts within 12 months.

## 11. Test Plan

1. Annual comparison of guest accounts vs matched accounts.

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Advisory | Show is the firm's main BD channel. |
| Mid-market | Customers as guests to build proof. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Pitching guests on air.
2. Only target-account guests (reads as a trap).

## 14. Next Decision

- Continue if guests and audience grow.

## 15. YAML Spec

```yaml
playbook_id: PB-58
name: Prospect-as-Guest Podcast (ABM Media Play)
status: ESTABLISHED
version: 1.0.0
category: ABM & Enterprise
entry_level: Advanced
autonomy_tier: L2_DRAFT_ONLY
funnel_stage: Creation → relationship
triggers:
- signal: Episode published
  rule: Any
  action: Send guest clips and thanks
- signal: Guest asks about your product
  rule: Any
  action: AE conversation
- signal: Guest account later engages
  rule: PB-23
  action: Inform AE
levels:
  basic: Not recommended at Basic.
  advanced: Monthly show with mixed guests and clip distribution.
  expert: Show integrated with PB-23 account plans; guest network forms an advisory community (PB-95).
exclusions:
- No sales outreach citing the recording without the guest's interest.
measurement:
  primary: Guest acceptance rate.
```

---

## Related Playbooks & Templates

- [PB-57](./57-podcast-guest-tour.md) · [PB-23](./23-tiered-abm-orchestration-1to1-1tofew-1tomany.md) · [PB-95](./95-customer-advisory-board.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
