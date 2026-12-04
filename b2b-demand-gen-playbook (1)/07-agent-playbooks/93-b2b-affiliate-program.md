# `[ESTABLISHED]` PB-93: B2B Affiliate Program

> **Playbook ID:** `PB-93` | **Lifecycle Status:** `ESTABLISHED`: the mechanics are documented by platforms or are standard practice. Every threshold is a planning default until your own data replaces it (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)) | **Category:** Partners & Ecosystem | **Entry Level:** Advanced | **Funnel Stage:** Creation → capture | **Best Fit Motions:** PLG, SMB | **Autonomy Tier:** `L3`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| Affiliate programs are common in SMB SaaS | **Established in practice** | Requires tracking and fraud controls. |
| Affiliates must disclose relationships | **Legal requirement** | Advertising disclosure rules. |
| Quality of affiliate-sourced customers | **Unknown until measured** | Track retention. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Thesis

Affiliates who review and teach tools in your category can send qualified signups if you pay on outcomes. PB-93 pays per qualified conversion (not clicks), enforces disclosure, and watches for fraud and brand-bidding abuse.

## 2. When to Choose PB-93

**Choose it when:**
- Self-serve signup or purchase.
- Publishers and creators cover your category.

**Do not choose it when:**
- Sales-led only.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Affiliate platform.
- [ ] Terms (payout on paid or qualified events).
- [ ] Fraud and brand-bidding rules.
- [ ] Disclosure requirements.

## 4. Architecture

```mermaid
flowchart LR
    S0["Recruit relevant affiliates"]
    S1["Tracking links"]
    S2["Pay on qualified or
paid conversions"]
    S3["Fraud and disclosure
checks"]
    S4["Retention by affiliate"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Affiliate bids on brand terms | Any | Enforce terms |
| Low-retention referrals | Per affiliate | Review or remove |

## 6. Branch Logic

```mermaid
flowchart TD
    C["Affiliate conversion"] --> Q1{"Qualified and\nnot fraudulent?"}
    Q1 -- "No" --> X["No payout"]
    Q1 -- "Yes" --> P["Payout"]
    P --> Q2{"Retained at 90 days?"}
    Q2 -- "No" --> R["Review affiliate"]
    Q2 -- "Yes" --> K["Keep"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nNot yet"]
    L2["Level 2: Advanced\nOutcome-based program"]
    L3["Level 3: Expert\nTiered + creators"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Not recommended at Basic. | n/a | Self-serve conversion tracked. |
| **2. Advanced** | Program with outcome payouts and fraud rules. | Platform; terms. | Affiliate customers retain. |
| **3. Expert** | Tiered affiliates, creator partnerships (PB-56), co-created content. | Program team. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

Signup or purchase via affiliate link.

## 9. Exclusions & Fatigue Controls

- Brand-term bidding by affiliates.
- Coupon-site abuse.

## 10. Measurement & Attribution Caveats

1. Paid customers and 90-day retention per affiliate.

## 11. Test Plan

1. Quarterly review.

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Mid-market | Pay on SQO instead. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Paying on clicks.
2. No fraud controls.

## 14. Next Decision

- Keep affiliates with retained customers.

## 15. YAML Spec

```yaml
playbook_id: PB-93
name: B2B Affiliate Program
status: ESTABLISHED
version: 1.0.0
category: Partners & Ecosystem
entry_level: Advanced
autonomy_tier: L3_SUPERVISED_CLOSED_LOOP
funnel_stage: Creation → capture
triggers:
- signal: Affiliate bids on brand terms
  rule: Any
  action: Enforce terms
- signal: Low-retention referrals
  rule: Per affiliate
  action: Review or remove
levels:
  basic: Not recommended at Basic.
  advanced: Program with outcome payouts and fraud rules.
  expert: Tiered affiliates, creator partnerships (PB-56), co-created content.
exclusions:
- Brand-term bidding by affiliates.
- Coupon-site abuse.
measurement:
  primary: Paid customers and 90-day retention per affiliate.
```

---

## Related Playbooks & Templates

- [PB-91](./91-agency-and-consultant-referral-partners.md) · [PB-56](./56-exp-b2b-creator-partnerships.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
