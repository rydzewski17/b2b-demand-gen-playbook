# `[ESTABLISHED]` PB-86: Self-Serve Pricing Page & Quote Builder

> **Playbook ID:** `PB-86` | **Lifecycle Status:** `ESTABLISHED`: the mechanics are documented by platforms or are standard practice. Every threshold is a planning default until your own data replaces it (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)) | **Category:** Product-Led & Conversion | **Entry Level:** Advanced | **Funnel Stage:** Capture → conversion | **Best Fit Motions:** SMB, Mid-Market, PLG/PLS | **Autonomy Tier:** `L2`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| Many buyers prefer to see pricing before sales contact | **Established in practice** | Common buyer preference. |
| Transparent pricing can shorten cycles | **Plausible** | Test with your segment. |
| Effect on SQOs | **Unknown until measured** | Compare before/after or A/B. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Thesis

Buyers who cannot see a price often leave to find a vendor who shows one. A quote builder that lets them configure seats, modules, and terms, and shows a price or range, keeps them evaluating. Complex cases still route to sales, with the configuration attached.

## 2. When to Choose PB-86

**Choose it when:**
- Pricing can be expressed as rules.
- Sales agrees to publish ranges at least.

**Do not choose it when:**
- Every deal is custom-priced.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Pricing rules.
- [ ] Builder UI.
- [ ] Configuration handoff to CRM.
- [ ] Legal approval.

## 4. Architecture

```mermaid
flowchart LR
    S0["Pricing rules"]
    S1["Interactive builder"]
    S2["Price or range shown"]
    S3["Buy online or
send config to sales"]
    S4["Track conversions"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Configuration completed | Any | Offer buy or sales review |
| Large configuration | Above threshold | Route to sales with config |

## 6. Branch Logic

```mermaid
flowchart TD
    B["Builder used"] --> Q1{"Config within\nself-serve limits?"}
    Q1 -- "Yes" --> S["Buy online"]
    Q1 -- "No" --> R["Sales review\nwith config"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nPricing page"]
    L2["Level 2: Advanced\nQuote builder"]
    L3["Level 3: Expert\nData-based estimates"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Published pricing page with tiers or ranges. | Approval. | Visitors use pricing. |
| **2. Advanced** | Interactive builder with CRM handoff. | Development. | Configurations convert. |
| **3. Expert** | Builder with usage-based estimates from the buyer's data and PB-21 chat assist. | Integrations. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

Sales review request with configuration attached.

## 9. Exclusions & Fatigue Controls

- Do not show prices sales cannot honor.

## 10. Measurement & Attribution Caveats

1. Configuration completion and conversion; SQOs with configs.

## 11. Test Plan

1. A/B builder vs static pricing.

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Enterprise | Show packaging and drivers, not exact price. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Builder that ends in 'contact us' for everyone.

## 14. Next Decision

- Expand self-serve limits if conversion is healthy.

## 15. YAML Spec

```yaml
playbook_id: PB-86
name: Self-Serve Pricing Page & Quote Builder
status: ESTABLISHED
version: 1.0.0
category: Product-Led & Conversion
entry_level: Advanced
autonomy_tier: L2_DRAFT_ONLY
funnel_stage: Capture → conversion
triggers:
- signal: Configuration completed
  rule: Any
  action: Offer buy or sales review
- signal: Large configuration
  rule: Above threshold
  action: Route to sales with config
levels:
  basic: Published pricing page with tiers or ranges.
  advanced: Interactive builder with CRM handoff.
  expert: Builder with usage-based estimates from the buyer's data and PB-21 chat assist.
exclusions:
- Do not show prices sales cannot honor.
measurement:
  primary: Configuration completion and conversion; SQOs with configs.
```

---

## Related Playbooks & Templates

- [PB-12](./12-high-intent-page-abandonment-recovery.md) · [PB-21](./21-exp-ai-chat-concierge-inbound-qualification.md) · [PB-87](./87-demo-request-form-and-instant-scheduler.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
