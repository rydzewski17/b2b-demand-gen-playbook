# `[ESTABLISHED]` PB-39: Programmatic Account-Based Display (ABM DSP) with Control Accounts

> **Playbook ID:** `PB-39` | **Lifecycle Status:** `ESTABLISHED`: account-based display platforms are a mature category; their account-match accuracy and impact vary. Every threshold is a planning default until your own data replaces it (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)) | **Category:** ABM & Enterprise | **Entry Level:** Advanced | **Funnel Stage:** Creation → consideration | **Best Fit Motions:** Enterprise ABM, Mid-Market TAL | **Autonomy Tier:** `L3`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| ABM ad platforms target by company via IP and identity data | **Established in practice; accuracy varies** | Ask vendors for match methodology. |
| Display impressions alone rarely create pipeline | **Known risk** | Measure against controls. |
| Lift in account progression | **Unknown until measured** | Holdout required. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Thesis

ABM display keeps your name and proof in front of target accounts between sales touches. It is cheap per impression and easy to over-credit, because vendors report 'influenced pipeline' on accounts sales was already working. PB-39 runs it as **air cover tied to account stage**, with a held-out set of accounts so its effect can be read.

## 2. When to Choose PB-39

**Choose it when:**
- TAL of hundreds or more accounts.
- Stage-specific creative exists.
- PB-23 account stages are defined.

**Do not choose it when:**
- TAL too small for a control group.
- No account stage data.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] TAL with tiers and stages.
- [ ] Control share.
- [ ] Creative by stage.
- [ ] Vendor match-rate report.

## 4. Architecture

```mermaid
flowchart LR
    S0["TAL with stages"]
    S1["Random control share
held out"]
    S2["Stage-matched display
and native creative"]
    S3["Engagement into
PB-23 score"]
    S4["Compare stage progression
vs control"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Account stage change | Score crosses threshold | Swap creative to next stage |
| Open opportunity | CRM | Switch to PB-24 air cover creative |
| Low match rate | Vendor report | Remove account or escalate |

## 6. Branch Logic

```mermaid
flowchart TD
    A["TAL account"] --> Q1{"In control group?"}
    Q1 -- "Yes" --> C["No display"]
    Q1 -- "No" --> Q2{"Account stage"}
    Q2 -- "Unaware or aware" --> AW["Problem and POV creative"]
    Q2 -- "Engaged" --> EN["Proof and offer creative"]
    Q2 -- "Opportunity" --> OP["PB-24 air cover"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nNot yet"]
    L2["Level 2: Advanced\nStage creative + control"]
    L3["Level 3: Expert\nLift-based allocation"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Not recommended at Basic. | n/a | PB-23 Level 2 is running. |
| **2. Advanced** | Stage-matched creative to Tier 2–3 accounts with a 20% control. | Account stages; vendor contract. | Control comparison shows progression lift. |
| **3. Expert** | Display spend allocated automatically to stages and tiers where lift is proven; vendor engagement feeds account score with confidence weighting. | Proven lift; scoring pipeline. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

Display creates no direct hand-raise; it supports stage progression measured in PB-23.

## 9. Exclusions & Fatigue Controls

- Customers, open opps (move to PB-24 creative), competitors.

## 10. Measurement & Attribution Caveats

1. Stage progression and opportunity rate vs control.
2. Vendor 'influenced pipeline' is not evidence.
3. Match rate reported each month.

## 11. Test Plan

1. 20% random control for two quarters; compare opportunities per account.

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Enterprise Tier 1 | Use LinkedIn and 1:1 plays instead; display adds little. |
| Mid-market TAL | Good fit for scale. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. No control group.
2. Same creative for every stage.
3. Paying for accounts the vendor cannot match.

## 14. Next Decision

- Keep, shrink to proven stages, or stop.

## 15. YAML Spec

```yaml
playbook_id: PB-39
name: Programmatic Account-Based Display (ABM DSP) with Control Accounts
status: ESTABLISHED
version: 1.0.0
category: ABM & Enterprise
entry_level: Advanced
autonomy_tier: L3_SUPERVISED_CLOSED_LOOP
funnel_stage: Creation → consideration
triggers:
- signal: Account stage change
  rule: Score crosses threshold
  action: Swap creative to next stage
- signal: Open opportunity
  rule: CRM
  action: Switch to PB-24 air cover creative
- signal: Low match rate
  rule: Vendor report
  action: Remove account or escalate
levels:
  basic: Not recommended at Basic.
  advanced: Stage-matched creative to Tier 2–3 accounts with a 20% control.
  expert: Display spend allocated automatically to stages and tiers where lift is proven; vendor engagement feeds account
    score with confidence weighting.
exclusions:
- Customers, open opps (move to PB-24 creative), competitors.
measurement:
  primary: Stage progression and opportunity rate vs control.
```

---

## Related Playbooks & Templates

- [PB-23](./23-tiered-abm-orchestration-1to1-1tofew-1tomany.md) · [PB-24](./24-in-pipeline-deal-acceleration-and-multithreading.md) · [PB-38](./38-exp-connected-tv-for-b2b-abm.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
