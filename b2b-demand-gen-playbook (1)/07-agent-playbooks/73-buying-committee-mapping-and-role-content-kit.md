# `[ESTABLISHED]` PB-73: Buying-Committee Mapping & Role-Based Content Kit

> **Playbook ID:** `PB-73` | **Lifecycle Status:** `ESTABLISHED`: the mechanics are documented by platforms or are standard practice. Every threshold is a planning default until your own data replaces it (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)) | **Category:** ABM & Enterprise | **Entry Level:** Advanced | **Funnel Stage:** Consideration → opportunity | **Best Fit Motions:** Mid-Market, Enterprise | **Autonomy Tier:** `L2`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| B2B purchases involve several stakeholders with different concerns | **Established in practice** | See [Foundations 02](../01-foundations/02-icp-buying-committees-tam.md). |
| Role-specific messaging improves relevance | **Established in practice** | Standard ABM practice. |
| Effect on win rate | **Unknown until measured** | Compare multithreaded vs single-threaded deals. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Thesis

Each role in a buying committee asks a different question: the champion 'will this make me look good?', finance 'what does it cost and return?', IT 'is it secure and will it integrate?', end users 'will it make my day easier?'. PB-73 maps the roles per account and builds a one-page asset for each question, so the champion can sell internally.

## 2. When to Choose PB-73

**Choose it when:**
- Deals involve 3+ roles.
- You can identify roles per account.

**Do not choose it when:**
- Single-decision-maker sales.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Role taxonomy from [Template 01](../06-templates/01-icp-and-buying-committee-canvas.md).
- [ ] Per-account role map.
- [ ] One-pager per role with approved claims.
- [ ] Delivery rules (via champion or role-targeted ads).

## 4. Architecture

```mermaid
flowchart LR
    S0["Role taxonomy"]
    S1["Account role map"]
    S2["One-pager per role
question"]
    S3["Delivered via champion
or role ads"]
    S4["Track roles engaged
per account"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Role missing from engagement | Stage 2+ deal | Deliver role asset via champion (PB-24) |
| New role appears | Contact added | Send matching asset through AE |

## 6. Branch Logic

```mermaid
flowchart TD
    A["Account"] --> Q1{"Roles mapped?"}
    Q1 -- "No" --> M["Map from CRM,\nresearch, champion"]
    Q1 -- "Yes" --> Q2{"Each role engaged?"}
    Q2 -- "Yes" --> K["Maintain"]
    Q2 -- "No" --> D["Deliver role asset\nvia champion or ads"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\n4 core one-pagers"]
    L2["Level 2: Advanced\nRole maps + role ads"]
    L3["Level 3: Expert\nPersonalized per account"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Role taxonomy and 4 core one-pagers (champion, finance, IT, user). | PMM time. | AEs use the kit. |
| **2. Advanced** | Per-account role maps; role-targeted LinkedIn ads; engagement tracked by role. | CRM roles; ads. | Multithreading rises. |
| **3. Expert** | Role assets personalized per account and industry; role coverage in PB-23 scoring and PB-24 gaps. | Personalization; scoring. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

A new role joining the conversation is the signal; meeting with that role follows.

## 9. Exclusions & Fatigue Controls

- Do not contact roles behind the champion's back on open deals.

## 10. Measurement & Attribution Caveats

1. Roles engaged per opportunity.
2. Win rate by number of roles engaged.

## 11. Test Plan

1. Compare deals with and without kit use over two quarters.

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Mid-market | Champion + finance only. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Generic assets labelled by role.
2. Bypassing the champion.

## 14. Next Decision

- Refresh assets each quarter from win-loss.

## 15. YAML Spec

```yaml
playbook_id: PB-73
name: Buying-Committee Mapping & Role-Based Content Kit
status: ESTABLISHED
version: 1.0.0
category: ABM & Enterprise
entry_level: Advanced
autonomy_tier: L2_DRAFT_ONLY
funnel_stage: Consideration → opportunity
triggers:
- signal: Role missing from engagement
  rule: Stage 2+ deal
  action: Deliver role asset via champion (PB-24)
- signal: New role appears
  rule: Contact added
  action: Send matching asset through AE
levels:
  basic: Role taxonomy and 4 core one-pagers (champion, finance, IT, user).
  advanced: Per-account role maps; role-targeted LinkedIn ads; engagement tracked by role.
  expert: Role assets personalized per account and industry; role coverage in PB-23 scoring and PB-24 gaps.
exclusions:
- Do not contact roles behind the champion's back on open deals.
measurement:
  primary: Roles engaged per opportunity.
```

---

## Related Playbooks & Templates

- [PB-24](./24-in-pipeline-deal-acceleration-and-multithreading.md) · [PB-23](./23-tiered-abm-orchestration-1to1-1tofew-1tomany.md) · [PB-98](./98-win-loss-interview-program.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
