# `[ESTABLISHED]` PB-92: Cloud Marketplace Listing & Co-Sell

> **Playbook ID:** `PB-92` | **Lifecycle Status:** `ESTABLISHED`: the mechanics are documented by platforms or are standard practice. Every threshold is a planning default until your own data replaces it (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)) | **Category:** Partners & Ecosystem | **Entry Level:** Expert | **Funnel Stage:** Capture → conversion | **Best Fit Motions:** Enterprise, Mid-Market (cloud-native products) | **Autonomy Tier:** `L2`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| Cloud marketplaces let buyers purchase third-party software through their cloud account | **Established in practice** | Program rules differ by provider. |
| Some buyers can apply marketplace purchases toward cloud spending commitments | **Provider- and contract-dependent** | Verify with each provider's current program terms. |
| Effect on cycle time and win rate | **Unknown until measured** | Compare marketplace vs direct deals. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Thesis

Enterprise buyers with cloud commitments may prefer buying through their cloud marketplace: procurement is simpler and spend may count toward existing commitments. PB-92 lists the product, enables private offers, and works co-sell programs, while measuring whether marketplace deals close faster.

## 2. When to Choose PB-92

**Choose it when:**
- Product runs on or integrates with a major cloud.
- Enterprise buyers with cloud agreements.

**Do not choose it when:**
- Product not cloud-related; buyers do not use marketplaces.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Listing and private-offer capability.
- [ ] Co-sell program eligibility (provider-specific).
- [ ] Sales training on marketplace process.
- [ ] Deal tagging.

## 4. Architecture

```mermaid
flowchart LR
    S0["Marketplace listing"]
    S1["Private offers enabled"]
    S2["Co-sell registration
where eligible"]
    S3["Sales offers marketplace
purchase option"]
    S4["Track cycle time vs direct"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Buyer has cloud agreement | Discovery | Offer marketplace purchase |
| Co-sell opportunity | Provider program | Register and coordinate |

## 6. Branch Logic

```mermaid
flowchart TD
    D["Enterprise deal"] --> Q1{"Buyer has relevant\ncloud agreement?"}
    Q1 -- "No" --> DIR["Direct purchase"]
    Q1 -- "Yes" --> M["Offer marketplace\nprivate offer"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nNot applicable"]
    L2["Level 2: Advanced\nNot applicable"]
    L3["Level 3: Expert\nFull marketplace motion"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Not applicable at Basic. | n/a | Enterprise cloud buyers. |
| **2. Advanced** | Not applicable without listing. | n/a | Listing approved. |
| **3. Expert** | Listing, private offers, co-sell, sales enablement, deal tagging. | Partner team. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

Private offer request.

## 9. Exclusions & Fatigue Controls

- Do not promise spend-commitment treatment without verifying the buyer's contract.

## 10. Measurement & Attribution Caveats

1. Cycle time and win rate for marketplace vs direct deals.

## 11. Test Plan

1. Annual comparison.

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Mid-market | Public listing only. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Listing without sales enablement.

## 14. Next Decision

- Expand if cycle time improves.

## 15. YAML Spec

```yaml
playbook_id: PB-92
name: Cloud Marketplace Listing & Co-Sell
status: ESTABLISHED
version: 1.0.0
category: Partners & Ecosystem
entry_level: Expert
autonomy_tier: L2_DRAFT_ONLY
funnel_stage: Capture → conversion
triggers:
- signal: Buyer has cloud agreement
  rule: Discovery
  action: Offer marketplace purchase
- signal: Co-sell opportunity
  rule: Provider program
  action: Register and coordinate
levels:
  basic: Not applicable at Basic.
  advanced: Not applicable without listing.
  expert: Listing, private offers, co-sell, sales enablement, deal tagging.
exclusions:
- Do not promise spend-commitment treatment without verifying the buyer's contract.
measurement:
  primary: Cycle time and win rate for marketplace vs direct deals.
```

---

## Related Playbooks & Templates

- [PB-18](./18-integration-partner-and-marketplace-co-marketing.md) · [PB-24](./24-in-pipeline-deal-acceleration-and-multithreading.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
