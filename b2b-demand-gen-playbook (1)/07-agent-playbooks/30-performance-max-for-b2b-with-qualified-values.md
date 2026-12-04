# `[ESTABLISHED]` PB-30: Performance Max for B2B Trained on Qualified-Lead Values

> **Playbook ID:** `PB-30` | **Lifecycle Status:** `ESTABLISHED`: Performance Max and offline conversion imports are documented Google Ads features; the B2B quality risk is widely reported by practitioners. Every threshold is a planning default until your own data replaces it (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)) | **Category:** Search & Paid Capture | **Entry Level:** Advanced | **Funnel Stage:** Capture and creation | **Best Fit Motions:** Mid-Market, SMB, PLG | **Autonomy Tier:** `L3`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| Performance Max optimizes across Google inventory toward the conversion goals you set | **Established (platform-documented)** | Google Ads documentation. |
| Offline conversion imports with values let bidding learn from qualified outcomes | **Established (platform-documented)** | Google Ads offline conversion documentation. |
| Optimizing to raw form fills attracts low-quality B2B leads | **Known risk** | Repo guidance in [Methodology 07](../03-core-methodologies/07-full-stack-agentic-demand-systems.md). |
| Net SQO lift versus Search alone | **Unknown until measured** | Requires a holdout or geo split. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Thesis

Performance Max will find whatever conversion you tell it to find, across Search, YouTube, Display, Discover, and Gmail. For B2B, that is dangerous with raw form fills and useful with qualified outcomes. PB-30 only switches PMax on when it can learn from **values on qualified outcomes** (ICP demo, SQO), keeps branded queries out, and judges it on incremental pipeline, not on the conversions it reports.

## 2. When to Choose PB-30

**Choose it when:**
- Offline conversion import of qualified outcomes is live and reliable.
- Enough qualified conversions per month for the algorithm to learn (check Google's current guidance).
- Search fundamentals (PB-05) are already in place.

**Do not choose it when:**
- Only raw form fills are tracked.
- Low qualified-conversion volume.
- No way to exclude brand traffic.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Value rules: e.g., ICP demo = 1x, SQO = higher multiple, non-ICP = 0 (set by finance).
- [ ] Offline conversion import running daily.
- [ ] Brand exclusions and account-level negatives as allowed by current platform settings.
- [ ] Asset groups by persona with approved claims.
- [ ] Holdout or geo-split plan.

## 4. Architecture

```mermaid
flowchart LR
    S0["Qualified-value rules
agreed with finance"]
    S1["Offline imports:
ICP demo, SQO values"]
    S2["PMax asset groups
by persona"]
    S3["Brand excluded,
placements reviewed"]
    S4["Judge on incremental
SQOs vs control"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Qualified conversions per month | Below learning threshold | Do not launch; use Search only |
| Non-ICP share of PMax leads | Rising above agreed limit | Lower value of form fills to zero; rely on SQO values |
| Brand share of PMax conversions | Visible in insights | Strengthen brand exclusion |
| Placement report shows junk inventory | Weekly review | Exclude placements where the platform allows |

## 6. Branch Logic

```mermaid
flowchart TD
    S["PMax review (weekly)"] --> Q1{"Learning from qualified\nvalues, not raw forms?"}
    Q1 -- "No" --> FIX["Pause scale.\nFix value rules"]
    Q1 -- "Yes" --> Q2{"Non-ICP lead share\nwithin limit?"}
    Q2 -- "No" --> TIGHT["Tighten assets and\naudience signals"]
    Q2 -- "Yes" --> Q3{"Holdout shows\nincremental SQOs?"}
    Q3 -- "Yes" --> SCALE["Scale in bounded steps"]
    Q3 -- "No" --> CUT["Reduce to minimum\nor stop"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nNot yet: build imports"]
    L2["Level 2: Advanced\nValue-trained, brand excluded"]
    L3["Level 3: Expert\nGeo-tested, revenue-trained"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Not recommended at Basic. Run Search (PB-05) and build offline imports first. | n/a | Offline imports of qualified outcomes are live. |
| **2. Advanced** | One PMax campaign with qualified-value bidding, brand excluded, persona asset groups, weekly lead-quality review. | Daily offline imports; value rules; brand exclusion. | Lead quality holds for 60 days and a holdout is feasible. |
| **3. Expert** | Geo-split incrementality measurement; value rules refined from closed-won data; automated quality alerts that pause asset groups breaching the non-ICP limit. | Geo split; revenue-loop imports; rules engine. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

PMax traffic lands on persona-matched pages with a single demo or pricing path; form fields capture company and role for qualification.

## 9. Exclusions & Fatigue Controls

- Exclude brand traffic.
- Exclude customer lists from acquisition.
- Exclude junk placements and app inventory where the platform allows.

## 10. Measurement & Attribution Caveats

1. Judge on incremental SQOs from a geo split or holdout, not on platform-reported conversions.
2. Track non-ICP lead share weekly.
3. PMax can cannibalize Search; compare total SQOs across both.

## 11. Test Plan

1. Split matched regions: PMax on vs off, Search unchanged, 8–12 weeks.
2. Compare total SQOs and cost per SQO.
3. Scale only if incremental.

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| PLG | Value = activated signup or PQL. |
| Enterprise | Usually not worth it; volumes too low. |
| SMB high volume | Good fit if values are reliable. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Optimizing to raw form fills.
2. Letting brand traffic inflate results.
3. No holdout, so cannibalized Search conversions look like new ones.

## 14. Next Decision

- Scale, hold at minimum, or stop based on the geo split.

## 15. YAML Spec

```yaml
playbook_id: PB-30
name: Performance Max for B2B Trained on Qualified-Lead Values
status: ESTABLISHED
version: 1.0.0
category: Search & Paid Capture
entry_level: Advanced
autonomy_tier: L3_SUPERVISED_CLOSED_LOOP
funnel_stage: Capture and creation
triggers:
- signal: Qualified conversions per month
  rule: Below learning threshold
  action: Do not launch; use Search only
- signal: Non-ICP share of PMax leads
  rule: Rising above agreed limit
  action: Lower value of form fills to zero; rely on SQO values
- signal: Brand share of PMax conversions
  rule: Visible in insights
  action: Strengthen brand exclusion
- signal: Placement report shows junk inventory
  rule: Weekly review
  action: Exclude placements where the platform allows
levels:
  basic: Not recommended at Basic. Run Search (PB-05) and build offline imports first.
  advanced: One PMax campaign with qualified-value bidding, brand excluded, persona asset groups, weekly lead-quality review.
  expert: Geo-split incrementality measurement; value rules refined from closed-won data; automated quality alerts that pause
    asset groups breaching the non-ICP limit.
exclusions:
- Exclude brand traffic.
- Exclude customer lists from acquisition.
- Exclude junk placements and app inventory where the platform allows.
measurement:
  primary: Judge on incremental SQOs from a geo split or holdout, not on platform-reported conversions.
```

---

## Related Playbooks & Templates

- [PB-05](./05-google-search-intent-ladder-and-rlsa-loop.md) · [PB-31](./31-google-demand-gen-campaigns-with-customer-match-seeds.md) · [PB-07](./07-exp-autonomous-full-stack-lp-and-ad-co-evolution.md) · [Methodology 08: Multi-Channel Paid Funnels](../03-core-methodologies/08-multi-channel-paid-funnels-and-orchestration.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
