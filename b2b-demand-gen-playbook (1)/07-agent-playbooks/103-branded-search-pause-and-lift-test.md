# `[ESTABLISHED]` PB-103: Branded Search Pause Test & Brand-Lift Tracking

> **Playbook ID:** `PB-103` | **Lifecycle Status:** `ESTABLISHED`: the mechanics are documented by platforms or are standard practice. Every threshold is a planning default until your own data replaces it (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)) | **Category:** Measurement & RevOps | **Entry Level:** Advanced | **Funnel Stage:** Measurement | **Best Fit Motions:** All | **Autonomy Tier:** `L2`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| Branded search pause tests are a common incrementality method | **Established in practice** | See [Analytics 02](../04-measurement-and-analytics/02-incrementality-and-mmm.md). |
| Competitor bidding changes the result | **Known factor** | Check auctions first (PB-28). |
| Your result | **Unknown until measured** | This is the measurement. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Thesis

Branded search often looks like your best channel because it catches people already looking for you. PB-103 tests whether the ads add anything over organic results, and tracks branded search volume as evidence that creation playbooks are working.

## 2. When to Choose PB-103

**Choose it when:**
- Material brand spend.
- Low or measured competitor bidding.

**Do not choose it when:**
- Heavy competitor bidding on your brand (defend instead).

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Auction check.
- [ ] Region or time split.
- [ ] Total brand traffic tracking (paid + organic).

## 4. Architecture

```mermaid
flowchart LR
    S0["Auction check"]
    S1["Pause in test regions"]
    S2["Compare total brand
conversions"]
    S3["Decide spend"]
    S4["Track brand volume monthly"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Competitor enters auction during test | Any | Stop test |
| Test end | Pre-registered | Decide |

## 6. Branch Logic

```mermaid
flowchart TD
    T["Pause test"] --> Q1{"Total brand\nconversions dropped?"}
    Q1 -- "Yes" --> K["Keep brand spend"]
    Q1 -- "No" --> R["Reduce spend"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nTrack brand volume"]
    L2["Level 2: Advanced\nPause test"]
    L3["Level 3: Expert\nModel vs creation spend"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Track branded search volume monthly. | Search console + ads data. | Baseline exists. |
| **2. Advanced** | Pause or bid-down test in matched regions. | Region split. | Decision made. |
| **3. Expert** | Brand volume modeled against creation spend (PB-106). | MMM. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

Not applicable.

## 9. Exclusions & Fatigue Controls

- Do not test during major launches.

## 10. Measurement & Attribution Caveats

1. Total brand conversions (paid + organic) by region.

## 11. Test Plan

1. 4-week regional pause.

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Low brand volume | Skip until volume grows. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Testing while competitors bid.
2. Counting only paid conversions.

## 14. Next Decision

- Set brand policy (PB-28).

## 15. YAML Spec

```yaml
playbook_id: PB-103
name: Branded Search Pause Test & Brand-Lift Tracking
status: ESTABLISHED
version: 1.0.0
category: Measurement & RevOps
entry_level: Advanced
autonomy_tier: L2_DRAFT_ONLY
funnel_stage: Measurement
triggers:
- signal: Competitor enters auction during test
  rule: Any
  action: Stop test
- signal: Test end
  rule: Pre-registered
  action: Decide
levels:
  basic: Track branded search volume monthly.
  advanced: Pause or bid-down test in matched regions.
  expert: Brand volume modeled against creation spend (PB-106).
exclusions:
- Do not test during major launches.
measurement:
  primary: Total brand conversions (paid + organic) by region.
```

---

## Related Playbooks & Templates

- [PB-28](./28-branded-search-defense-and-competitor-conquest.md) · [PB-102](./102-paid-social-geo-holdout-lift-test.md) · [PB-106](./106-exp-lightweight-mmm.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
