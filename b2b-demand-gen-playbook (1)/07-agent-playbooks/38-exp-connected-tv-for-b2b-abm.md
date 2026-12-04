# `[EXPERIMENTAL]` PB-38: Connected TV for B2B Account-Based Awareness

> **Playbook ID:** `PB-38` | **Lifecycle Status:** `EXPERIMENTAL` (Sandbox 20% Pool): a hypothesis with a bounded test and pre-registered pass/fail rules | **Category:** ABM & Enterprise | **Entry Level:** Expert | **Funnel Stage:** Creation | **Best Fit Motions:** Enterprise ABM | **Autonomy Tier:** `L2`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| CTV programmatic buying with B2B audience overlays is sold by several vendors | **Vendor-dependent** | Targeting methods (IP, identity graphs) vary in accuracy and privacy compliance. |
| CTV is non-clickable; response is indirect | **Established** | Measure through account engagement, not clicks. |
| CTV lifts target-account engagement | **Hypothesis** | Tested here. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Hypothesis

**H1:** For Tier 1–2 accounts, a CTV awareness layer raises account engagement (site visits from matched accounts, branded search, ad engagement on other channels) compared with matched control accounts, enough to justify cost.

**What is uncertain:**
- Accuracy of mapping households to employees of target accounts (remote work).
- Privacy and consent compliance of the vendor's identity graph.
- Whether higher engagement leads to opportunities.

## 2. When to Choose PB-38

**Choose it when:**
- Enterprise TAL with high ACV.
- Strong video creative already exists.
- Account-level engagement measurement is in place (PB-23).

**Do not choose it when:**
- SMB or mid-market volumes.
- Vendor cannot document data sources and consent.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Vendor due diligence: data sources, consent, match method.
- [ ] TAL split into treatment and control.
- [ ] 15–30s brand creative.
- [ ] Account engagement baseline.

## 4. Architecture

```mermaid
flowchart LR
    S0["TAL split:
treatment vs control"]
    S1["Vendor maps accounts
to households/IPs"]
    S2["15-30s CTV creative"]
    S3["Measure account
engagement lift"]
    S4["Decide on opportunity
lift at 180 days"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Treatment account | Randomized | Serve CTV within frequency cap |
| Engagement lift | Weekly | Report vs control |
| Vendor match rate | At launch | Stop if below agreed floor |

## 6. Branch Logic

```mermaid
flowchart TD
    A["TAL account"] --> Q1{"Assigned to\ntreatment?"}
    Q1 -- "No" --> C["Control: no CTV"]
    Q1 -- "Yes" --> T["CTV served"]
    T --> M["Engagement and\nopportunity tracking"]
    C --> M
    M --> Q2{"Lift above MDE\nat 180 days?"}
    Q2 -- "Yes" --> G["Graduate"]
    Q2 -- "No" --> S["Stop"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nNot applicable"]
    L2["Level 2: Advanced\nNot applicable"]
    L3["Level 3: Expert\nRandomized account test"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Not applicable at Basic. | n/a | Enterprise TAL and account engagement measurement exist. |
| **2. Advanced** | Not applicable without a controlled design. | n/a | Advanced ABM (PB-23 Level 2) is running. |
| **3. Expert** | Randomized account test with vendor due diligence and 180-day opportunity readout. | PB-23 measurement; vendor contract with data terms. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

CTV creates no direct hand-raise. Hand-raises arrive through other channels; the test measures whether treatment accounts produce more.

## 9. Exclusions & Fatigue Controls

- Customers.
- Regions where the vendor's targeting method is not compliant.

## 10. Measurement & Attribution Caveats

1. Account engagement and opportunity lift vs control accounts.
2. Vendor-reported 'site visits' are directional only.
3. Long window (180 days).

## 11. Bounded Test

1. Randomize TAL into treatment and control.
2. Pre-register MDE, budget cap, window.
3. Read engagement at 90 days, opportunities at 180.

| Result | Decision |
| :--- | :--- |
| Pass: opportunity lift above MDE | Graduate for Tier 1 |
| Engagement lift only | Keep only if cheap; no scale |
| No lift | Stop |

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Very small TAL | Not testable; skip. |
| Global TAL | Check vendor coverage by region. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Buying CTV without a control group.
2. Trusting vendor site-visit attribution.
3. Skipping privacy due diligence.

## 14. Next Decision

- Graduate, keep as cheap awareness, or stop.

## 15. YAML Spec

```yaml
playbook_id: PB-38
name: Connected TV for B2B Account-Based Awareness
status: EXPERIMENTAL
version: 1.0.0
category: ABM & Enterprise
entry_level: Expert
autonomy_tier: L2_DRAFT_ONLY
funnel_stage: Creation
triggers:
- signal: Treatment account
  rule: Randomized
  action: Serve CTV within frequency cap
- signal: Engagement lift
  rule: Weekly
  action: Report vs control
- signal: Vendor match rate
  rule: At launch
  action: Stop if below agreed floor
levels:
  basic: Not applicable at Basic.
  advanced: Not applicable without a controlled design.
  expert: Randomized account test with vendor due diligence and 180-day opportunity readout.
exclusions:
- Customers.
- Regions where the vendor's targeting method is not compliant.
measurement:
  primary: Account engagement and opportunity lift vs control accounts.
budget_pool: SANDBOX_20_PCT
test:
  mde: null
  budget_cap_usd: null
  note: REQUIRED before launch
```

---

## Related Playbooks & Templates

- [PB-23](./23-tiered-abm-orchestration-1to1-1tofew-1tomany.md) · [PB-39](./39-programmatic-account-based-display.md) · [PB-01](./01-youtube-video-waterfall-to-handraiser.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
