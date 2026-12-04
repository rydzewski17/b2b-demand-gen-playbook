# `[ESTABLISHED]` PB-31: Google Demand Gen Campaigns Seeded with Customer Match & Qualified Converters

> **Playbook ID:** `PB-31` | **Lifecycle Status:** `ESTABLISHED`: Demand Gen campaigns, Customer Match, and lookalike segments are documented Google Ads features; eligibility rules apply. Every threshold is a planning default until your own data replaces it (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)) | **Category:** Video & Paid Social | **Entry Level:** Advanced | **Funnel Stage:** Creation | **Best Fit Motions:** Mid-Market, SMB, PLG | **Autonomy Tier:** `L3`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| Demand Gen campaigns serve on YouTube, Discover, and Gmail with lookalike segments from seed lists | **Established (platform-documented)** | Google Ads documentation; check current eligibility for Customer Match. |
| Seed quality drives lookalike quality | **Established in practice** | Seeds of best customers outperform seeds of all leads in practitioner reports; verify in your account. |
| Pipeline effect | **Unknown until measured** | Holdout required. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Thesis

Your best customers and recent SQOs are the clearest description of who to reach next. Demand Gen campaigns can turn a consented first-party list into a lookalike audience across YouTube, Discover, and Gmail. PB-31 builds seeds from **qualified** outcomes only, pairs them with creative made for each surface, and feeds engaged viewers into PB-01-style sequences.

## 2. When to Choose PB-31

**Choose it when:**
- You have a consented customer or SQO list large enough for the platform's minimum.
- Customer Match is available to your account.
- You can produce short video and image creative.

**Do not choose it when:**
- Seed list is mostly unqualified leads.
- No consent basis for using the list.
- No retargeting sequence to receive engaged viewers.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Seed lists: top customers by value, last 180 days of SQOs (consented, hashed).
- [ ] Exclusion lists: customers for acquisition, open opps.
- [ ] Creative per surface: vertical video, square image, Gmail card.
- [ ] Qualified-value bidding (see PB-30).
- [ ] Receiving sequence (PB-01 Stage 2 or PB-12).

## 4. Architecture

```mermaid
flowchart LR
    S0["Consented seed lists:
best customers, SQOs"]
    S1["Lookalike segments
in Demand Gen"]
    S2["Surface-native creative:
YouTube, Discover, Gmail"]
    S3["Engaged viewers to
PB-01 Stage 2"]
    S4["Judge on qualified
pipeline vs holdout"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Seed list refresh | Monthly | Rebuild from latest SQOs and customers |
| Lookalike reach too broad | Non-ICP share above limit | Use narrower lookalike setting or smaller seed |
| Video viewers | Counted view | Add to PB-01 Stage 2 pool |

## 6. Branch Logic

```mermaid
flowchart TD
    V["User reached by Demand Gen"] --> Q1{"Engaged?\n(counted view or click)"}
    Q1 -- "No" --> CAP["Frequency cap,\nno follow-up spend"]
    Q1 -- "Yes" --> Q2{"Visited site?"}
    Q2 -- "Yes" --> R1["Site retargeting\n(PB-12 or PB-33)"]
    Q2 -- "No" --> R2["Video sequence\n(PB-01 Stage 2)"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nWait for qualified seeds"]
    L2["Level 2: Advanced\nBest-customer lookalikes"]
    L3["Level 3: Expert\nSegment seeds + holdout"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Not recommended until seeds are qualified; start with PB-01 custom intent. | n/a | A qualified seed list meets platform minimums. |
| **2. Advanced** | One Demand Gen campaign with a best-customer seed, surface-native creative, and qualified-value bidding. | Consented seeds, value rules, receiving sequence. | Lookalike leads qualify at a rate similar to other creation channels. |
| **3. Expert** | Separate seeds per segment (vertical, size), automated monthly refresh, and a geo holdout for incrementality. | Data pipeline to hash and refresh seeds; geo split. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

Engaged viewers enter the PB-01 sequence or PB-12 recovery; direct clicks go to a mid-step asset, not a demo form.

## 9. Exclusions & Fatigue Controls

- Customers and open opportunities.
- Consent-withdrawn records removed at each refresh.
- Mobile app placements where the platform allows exclusion.

## 10. Measurement & Attribution Caveats

1. Judge on qualified pipeline from engaged users, compared with a holdout region.
2. Lookalike reach reported by the platform is not ICP fit; measure ICP match of resulting leads.
3. View-through conversions are directional only.

## 11. Test Plan

1. Run in half of matched regions for 8–12 weeks.
2. Compare SQOs per region.
3. Keep, refine seeds, or stop.

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| PLG | Seed from activated, paying users. |
| Enterprise | Seed from TAL contacts; expect small, slow volumes. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Seeding from all leads.
2. Ignoring consent.
3. No receiving sequence.

## 14. Next Decision

- Keep, change seed definition, or stop.

## 15. YAML Spec

```yaml
playbook_id: PB-31
name: Google Demand Gen Campaigns Seeded with Customer Match & Qualified Converters
status: ESTABLISHED
version: 1.0.0
category: Video & Paid Social
entry_level: Advanced
autonomy_tier: L3_SUPERVISED_CLOSED_LOOP
funnel_stage: Creation
triggers:
- signal: Seed list refresh
  rule: Monthly
  action: Rebuild from latest SQOs and customers
- signal: Lookalike reach too broad
  rule: Non-ICP share above limit
  action: Use narrower lookalike setting or smaller seed
- signal: Video viewers
  rule: Counted view
  action: Add to PB-01 Stage 2 pool
levels:
  basic: Not recommended until seeds are qualified; start with PB-01 custom intent.
  advanced: One Demand Gen campaign with a best-customer seed, surface-native creative, and qualified-value bidding.
  expert: Separate seeds per segment (vertical, size), automated monthly refresh, and a geo holdout for incrementality.
exclusions:
- Customers and open opportunities.
- Consent-withdrawn records removed at each refresh.
- Mobile app placements where the platform allows exclusion.
measurement:
  primary: Judge on qualified pipeline from engaged users, compared with a holdout region.
```

---

## Related Playbooks & Templates

- [PB-01](./01-youtube-video-waterfall-to-handraiser.md) · [PB-30](./30-performance-max-for-b2b-with-qualified-values.md) · [PB-12](./12-high-intent-page-abandonment-recovery.md) · [PB-33](./33-cross-channel-retargeting-recency-ladder.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
