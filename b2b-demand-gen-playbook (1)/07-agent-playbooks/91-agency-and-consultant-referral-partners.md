# `[ESTABLISHED]` PB-91: Agency & Consultant Referral Partner Program

> **Playbook ID:** `PB-91` | **Lifecycle Status:** `ESTABLISHED`: the mechanics are documented by platforms or are standard practice. Every threshold is a planning default until your own data replaces it (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)) | **Category:** Partners & Ecosystem | **Entry Level:** Advanced | **Funnel Stage:** Creation → capture | **Best Fit Motions:** SMB, Mid-Market, PLG | **Autonomy Tier:** `L2`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| Consultants and agencies influence tool choices | **Established in practice** | Common partner channel. |
| Referral fees must be disclosed where required and follow anti-bribery rules | **Legal requirement** | Legal review. |
| Partner-sourced pipeline quality | **Unknown until measured** | Track separately. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Thesis

Agencies and consultants are trusted advisers when buyers choose tools. PB-91 recruits the ones who serve your ICP, trains them, gives them co-branded assets, and pays clear referral terms, measuring partner-sourced pipeline separately.

## 2. When to Choose PB-91

**Choose it when:**
- Buyers use consultants or agencies.
- Product is something advisers can implement or recommend.

**Do not choose it when:**
- No adviser ecosystem.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Partner terms reviewed by legal.
- [ ] Enablement kit.
- [ ] Referral registration.
- [ ] Partner manager.

## 4. Architecture

```mermaid
flowchart LR
    S0["Recruit advisers
serving ICP"]
    S1["Enable: training,
assets, sandbox"]
    S2["Referral registration"]
    S3["Joint pursuit"]
    S4["Partner-sourced
pipeline tracked"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Referral registered | Any | Deal registration and AE pairing |
| Partner inactive 90 days | Any | Check in, re-enable |

## 6. Branch Logic

```mermaid
flowchart TD
    P["Partner referral"] --> Q1{"Registered\nand ICP?"}
    Q1 -- "No" --> X["Decline politely"]
    Q1 -- "Yes" --> D["Deal registration\n+ AE pairing"]
    D --> Q2{"Won?"}
    Q2 -- "Yes" --> F["Pay per terms"]
    Q2 -- "No" --> L["Share learnings"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nInformal referrals"]
    L2["Level 2: Advanced\nFormal program"]
    L3["Level 3: Expert\nTiered partners"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Not recommended at Basic; start with informal referrals. | n/a | Some advisers already refer. |
| **2. Advanced** | Formal program with terms, enablement, and registration. | Legal; partner manager. | Partner-sourced pipeline grows. |
| **3. Expert** | Tiered program, co-marketing funds, certified partners (PB-96). | Program budget. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

Registered referral.

## 9. Exclusions & Fatigue Controls

- Undisclosed fees where disclosure is required.

## 10. Measurement & Attribution Caveats

1. Partner-sourced SQOs, win rate, cycle time.

## 11. Test Plan

1. Quarterly partner review.

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Enterprise | Systems integrators. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Paying for unqualified referrals.
2. No enablement.

## 14. Next Decision

- Invest in partners with best pipeline.

## 15. YAML Spec

```yaml
playbook_id: PB-91
name: Agency & Consultant Referral Partner Program
status: ESTABLISHED
version: 1.0.0
category: Partners & Ecosystem
entry_level: Advanced
autonomy_tier: L2_DRAFT_ONLY
funnel_stage: Creation → capture
triggers:
- signal: Referral registered
  rule: Any
  action: Deal registration and AE pairing
- signal: Partner inactive 90 days
  rule: Any
  action: Check in, re-enable
levels:
  basic: Not recommended at Basic; start with informal referrals.
  advanced: Formal program with terms, enablement, and registration.
  expert: Tiered program, co-marketing funds, certified partners (PB-96).
exclusions:
- Undisclosed fees where disclosure is required.
measurement:
  primary: Partner-sourced SQOs, win rate, cycle time.
```

---

## Related Playbooks & Templates

- [PB-18](./18-integration-partner-and-marketplace-co-marketing.md) · [PB-93](./93-b2b-affiliate-program.md) · [PB-96](./96-customer-education-academy-and-certification.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
