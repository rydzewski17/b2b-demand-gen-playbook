# `[ESTABLISHED]` PB-84: Reverse Trial (Full Features, Then Downgrade to Free)

> **Playbook ID:** `PB-84` | **Lifecycle Status:** `ESTABLISHED`: the mechanics are documented by platforms or are standard practice. Every threshold is a planning default until your own data replaces it (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)) | **Category:** Product-Led & Conversion | **Entry Level:** Advanced | **Funnel Stage:** Conversion | **Best Fit Motions:** PLG with freemium | **Autonomy Tier:** `L3`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| Reverse trials are a known PLG pricing pattern | **Established in practice** | See [Motion 02](../02-gtm-motions/02-plg-and-product-led-sales.md). |
| Loss aversion can increase upgrades | **Plausible** | Test in your product. |
| Effect on conversion and retention | **Unknown until measured** | Randomized test. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Thesis

Users who never see premium features cannot miss them. A reverse trial starts everyone on the paid tier for a set period, then moves them to free. PB-84 runs it as a randomized test against the current model and watches both upgrades and free-user retention.

## 2. When to Choose PB-84

**Choose it when:**
- Freemium model with clear premium features.
- Ability to randomize signup experience.

**Do not choose it when:**
- Premium features need setup users won't do in the trial window.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Premium feature list.
- [ ] Trial length (planning default 14 days).
- [ ] Downgrade messaging.
- [ ] Randomization.

## 4. Architecture

```mermaid
flowchart LR
    S0["Signup"]
    S1["Full premium access
for trial period"]
    S2["Premium value moments
highlighted"]
    S3["Downgrade to free
with clear choice"]
    S4["Compare upgrades and
retention vs control"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Premium feature used | Any | Highlight value |
| Trial ending | 3 days before | Show what will change |
| Downgraded | Any | Keep in free with limit-hit prompts |

## 6. Branch Logic

```mermaid
flowchart TD
    S["Signup"] --> Q1{"Arm"}
    Q1 -- "Control" --> F["Current model"]
    Q1 -- "Reverse trial" --> T["Premium for trial"]
    T --> Q2{"Used premium features?"}
    Q2 -- "Yes" --> U["Upgrade prompt at end"]
    Q2 -- "No" --> D["Downgrade quietly"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nNot yet"]
    L2["Level 2: Advanced\nRandomized test"]
    L3["Level 3: Expert\nPersonalized trial"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Not recommended at Basic. | n/a | Freemium with analytics. |
| **2. Advanced** | Randomized reverse trial vs control. | Randomization; analytics. | Result positive on upgrades and retention. |
| **3. Expert** | Personalized trial features by persona; PQL routing during trial (PB-17). | Persona data. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

Upgrade or 'talk to expert' during trial for PQLs.

## 9. Exclusions & Fatigue Controls

- Existing paid customers' new workspaces.

## 10. Measurement & Attribution Caveats

1. Upgrade rate and 90-day retention by arm.
2. Free-user engagement after downgrade.

## 11. Test Plan

1. 50/50 randomized for 8 weeks of signups.

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Team products | Trial unlocks team features. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Hidden downgrade that surprises users.
2. No control group.

## 14. Next Decision

- Adopt if upgrades rise without hurting retention.

## 15. YAML Spec

```yaml
playbook_id: PB-84
name: Reverse Trial (Full Features, Then Downgrade to Free)
status: ESTABLISHED
version: 1.0.0
category: Product-Led & Conversion
entry_level: Advanced
autonomy_tier: L3_SUPERVISED_CLOSED_LOOP
funnel_stage: Conversion
triggers:
- signal: Premium feature used
  rule: Any
  action: Highlight value
- signal: Trial ending
  rule: 3 days before
  action: Show what will change
- signal: Downgraded
  rule: Any
  action: Keep in free with limit-hit prompts
levels:
  basic: Not recommended at Basic.
  advanced: Randomized reverse trial vs control.
  expert: Personalized trial features by persona; PQL routing during trial (PB-17).
exclusions:
- Existing paid customers' new workspaces.
measurement:
  primary: Upgrade rate and 90-day retention by arm.
```

---

## Related Playbooks & Templates

- [PB-17](./17-free-trial-activation-to-pql-handraiser.md) · [PB-89](./89-upgrade-moment-paywall-experiments.md) · [PB-85](./85-invite-and-collaboration-viral-loop.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
