# `[ESTABLISHED]` PB-94: Complementary Vendor Content Swap & Co-Hosted Webinar

> **Playbook ID:** `PB-94` | **Lifecycle Status:** `ESTABLISHED`: the mechanics are documented by platforms or are standard practice. Every threshold is a planning default until your own data replaces it (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)) | **Category:** Partners & Ecosystem | **Entry Level:** Basic | **Funnel Stage:** Creation | **Best Fit Motions:** All | **Autonomy Tier:** `L2`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| Co-marketing with complementary vendors is common | **Established in practice** | See PB-18. |
| Lead sharing requires consent | **Legal requirement** | Registration forms must disclose sharing. |
| Pipeline | **Unknown until measured** | Track co-marketing cohorts. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Thesis

A complementary vendor has your ICP's attention and no reason to compete. A co-hosted webinar or content swap doubles reach for both. PB-94 is the lightweight version of PB-18, without a technical integration.

## 2. When to Choose PB-94

**Choose it when:**
- A non-competing vendor shares your ICP.
- Both can promote.

**Do not choose it when:**
- Overlap is unclear or vendor competes.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Partner agreement on topic, promotion, and lead sharing with consent.
- [ ] Joint content.
- [ ] Follow-up rules.

## 4. Architecture

```mermaid
flowchart LR
    S0["Complementary vendor"]
    S1["Joint topic"]
    S2["Both promote"]
    S3["Consented registrant sharing"]
    S4["Separate follow-ups"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Registration | Consent captured | Shared per agreement |
| Attended | Any | PB-06 cohort follow-up |

## 6. Branch Logic

```mermaid
flowchart TD
    R["Registrant"] --> Q1{"Consented to\nboth vendors?"}
    Q1 -- "No" --> O["Only the vendor\nthey chose"]
    Q1 -- "Yes" --> B["Both follow up,\ncoordinated"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nOne webinar"]
    L2["Level 2: Advanced\nQuarterly swaps"]
    L3["Level 3: Expert\nPartner network"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | One co-hosted webinar. | Partner; consent language. | Registrations from partner audience. |
| **2. Advanced** | Quarterly swaps with 2–3 partners. | Partner pipeline. | Cohorts convert. |
| **3. Expert** | Partner network events and joint research (PB-44). | Partnerships. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

Session-specific offer.

## 9. Exclusions & Fatigue Controls

- Sharing registrants without consent.

## 10. Measurement & Attribution Caveats

1. New ICP registrants from partner; SQOs at 120 days.

## 11. Test Plan

1. Per-event review.

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Enterprise | Co-hosted executive dinner. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Sharing leads without consent.
2. One-sided promotion.

## 14. Next Decision

- Repeat with partners who bring ICP audiences.

## 15. YAML Spec

```yaml
playbook_id: PB-94
name: Complementary Vendor Content Swap & Co-Hosted Webinar
status: ESTABLISHED
version: 1.0.0
category: Partners & Ecosystem
entry_level: Basic
autonomy_tier: L2_DRAFT_ONLY
funnel_stage: Creation
triggers:
- signal: Registration
  rule: Consent captured
  action: Shared per agreement
- signal: Attended
  rule: Any
  action: PB-06 cohort follow-up
levels:
  basic: One co-hosted webinar.
  advanced: Quarterly swaps with 2–3 partners.
  expert: Partner network events and joint research (PB-44).
exclusions:
- Sharing registrants without consent.
measurement:
  primary: New ICP registrants from partner; SQOs at 120 days.
```

---

## Related Playbooks & Templates

- [PB-18](./18-integration-partner-and-marketplace-co-marketing.md) · [PB-06](./06-webinar-and-live-workshop-conversion-waterfall.md) · [PB-79](./79-conference-side-event.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
