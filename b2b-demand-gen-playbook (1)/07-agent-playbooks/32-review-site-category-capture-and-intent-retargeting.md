# `[ESTABLISHED]` PB-32: Review-Site Category Capture & Buyer-Intent Retargeting

> **Playbook ID:** `PB-32` | **Lifecycle Status:** `ESTABLISHED`: review-site profiles, sponsored placements, and buyer-intent data products are standard offerings; their terms vary by site. Every threshold is a planning default until your own data replaces it (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)) | **Category:** Search & Paid Capture | **Entry Level:** Advanced | **Funnel Stage:** Capture / late consideration | **Best Fit Motions:** SMB, Mid-Market, PLG | **Autonomy Tier:** `L2`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| Buyers consult review sites during evaluation | **Established in practice** | Common B2B behavior; check SRA for your category. |
| Review sites sell sponsored placements and buyer-intent data | **Platform-dependent** | Read each site's terms on how intent data may be used. |
| Incentivized reviews are restricted | **Platform policy** | Each site has rules on incentives and disclosure. |
| Pipeline effect of intent data | **Unknown until measured** | Compare accounts that showed intent and were worked vs not. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Thesis

When buyers shortlist, many open a review site's category or comparison page. If your profile is thin, your reviews are old, or you are absent from the comparison, you lose before you know you were considered. PB-32 makes the profile complete and current (fed by PB-15 advocacy), then, where you license it, uses the site's intent data on **accounts** to time ads and outreach without citing the browsing.

## 2. When to Choose PB-32

**Choose it when:**
- Your category has an active review-site presence.
- You have customers willing to review (PB-15).
- Budget for intent data is available (optional).

**Do not choose it when:**
- Category is not represented on review sites.
- Reviews would be mostly negative (fix product or service first).

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Profile audit: screenshots, pricing info, integrations, comparison pairs.
- [ ] Review pipeline from PB-15 following site rules.
- [ ] Intent data terms (if licensed) and an account-matching process.
- [ ] Comparison page per frequent pair.

## 4. Architecture

```mermaid
flowchart LR
    S0["Complete and current
profile"]
    S1["Steady verified reviews
via PB-15"]
    S2["Sponsored placement
(optional)"]
    S3["Account intent data
(if licensed)"]
    S4["Account ads + SDR task
without citing the visit"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Account viewed your profile or category | Intent signal from licensed data | Add account to LinkedIn list; SDR research task |
| Account compared you with a competitor | Comparison intent | Route to PB-03 switch-proof sequence |
| Review count stale | No new reviews in 60 days | Trigger PB-15 Rung 1 asks |

## 6. Branch Logic

```mermaid
flowchart TD
    I["Intent signal (account level)"] --> Q1{"ICP Tier 1 or 2?"}
    Q1 -- "No" --> L["Log only"]
    Q1 -- "Yes" --> Q2{"Comparing with\na competitor?"}
    Q2 -- "Yes" --> C["PB-03 switch-proof ads\n+ comparison page"]
    Q2 -- "No" --> G["Category ads with proof\n+ SDR research task"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nProfile + reviews"]
    L2["Level 2: Advanced\nPlacement + intent"]
    L3["Level 3: Expert\nIntent in account score"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Complete profile, monthly review asks, comparison pages for top pairs. | Profile access; PB-15 basics. | Review velocity is steady and profile traffic measurable. |
| **2. Advanced** | Sponsored category placement; licensed account intent feeding LinkedIn lists and SDR research tasks. | Intent license; account match; SDR process. | Intent accounts show higher meeting rates than matched non-intent accounts. |
| **3. Expert** | Intent signals combined with first-party signals in the PB-23 account score; automatic PB-03 routing for comparison intent. | Account scoring pipeline. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

Profile visitors who click through land on a page matching their review-site context (pricing, comparison, or category); intent accounts get offers through ads and SDR research, never a 'we saw you on' message.

## 9. Exclusions & Fatigue Controls

- Customers.
- Accounts with open opportunities (notify AE instead).
- Never cite review-site browsing in outreach.

## 10. Measurement & Attribution Caveats

1. Compare meetings per account for intent-flagged accounts worked vs matched intent accounts held out.
2. Review-site referral traffic and SRA mentions.
3. Do not count profile views as leads.

## 11. Test Plan

1. Hold out 20% of intent-flagged accounts from outreach for one quarter.
2. Compare meetings and opportunities.

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| PLG | Reviews drive signups; link profile to free trial. |
| Enterprise | Review sites matter less; focus on peer references. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Incentivizing reviews against site rules.
2. Citing browsing behavior in outreach.
3. Paying for intent without a holdout.

## 14. Next Decision

- Keep or drop the intent license based on the holdout.

## 15. YAML Spec

```yaml
playbook_id: PB-32
name: Review-Site Category Capture & Buyer-Intent Retargeting
status: ESTABLISHED
version: 1.0.0
category: Search & Paid Capture
entry_level: Advanced
autonomy_tier: L2_DRAFT_ONLY
funnel_stage: Capture / late consideration
triggers:
- signal: Account viewed your profile or category
  rule: Intent signal from licensed data
  action: Add account to LinkedIn list; SDR research task
- signal: Account compared you with a competitor
  rule: Comparison intent
  action: Route to PB-03 switch-proof sequence
- signal: Review count stale
  rule: No new reviews in 60 days
  action: Trigger PB-15 Rung 1 asks
levels:
  basic: Complete profile, monthly review asks, comparison pages for top pairs.
  advanced: Sponsored category placement; licensed account intent feeding LinkedIn lists and SDR research tasks.
  expert: Intent signals combined with first-party signals in the PB-23 account score; automatic PB-03 routing for comparison
    intent.
exclusions:
- Customers.
- Accounts with open opportunities (notify AE instead).
- Never cite review-site browsing in outreach.
measurement:
  primary: Compare meetings per account for intent-flagged accounts worked vs matched intent accounts held out.
```

---

## Related Playbooks & Templates

- [PB-03](./03-competitor-displacement-surround-sound.md) · [PB-15](./15-customer-advocacy-referral-flywheel.md) · [PB-23](./23-tiered-abm-orchestration-1to1-1tofew-1tomany.md) · [PB-67](./67-third-party-intent-surge-with-validation.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
