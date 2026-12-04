# `[ESTABLISHED]` PB-83: Launch Week (Daily Releases + Coordinated Distribution)

> **Playbook ID:** `PB-83` | **Lifecycle Status:** `ESTABLISHED`: the mechanics are documented by platforms or are standard practice. Every threshold is a planning default until your own data replaces it (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)) | **Category:** Events & Field | **Entry Level:** Advanced | **Funnel Stage:** Creation + expansion | **Best Fit Motions:** PLG, DevTools, SaaS | **Autonomy Tier:** `L2`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| Launch weeks concentrate attention | **Established in practice** | Popular among developer-focused companies. |
| Requires enough meaningful releases | **Constraint** | Do not pad. |
| Pipeline | **Unknown until measured** | Signups and expansion. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Thesis

One release gets a day of attention; five releases in a week, each with a story, get a week. PB-83 plans a launch week with daily announcements, demos, and content, and makes sure sales and CS can use each release with customers and prospects.

## 2. When to Choose PB-83

**Choose it when:**
- Several meaningful releases ready.
- Active audience (community, newsletter).

**Do not choose it when:**
- Releases are minor.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Release list with stories.
- [ ] Daily content plan.
- [ ] Sales and CS enablement.
- [ ] Expansion follow-up per release.

## 4. Architecture

```mermaid
flowchart LR
    S0["Release bundle"]
    S1["Daily announcements
with demos"]
    S2["Community and
social distribution"]
    S3["Sales and CS enablement"]
    S4["Signups and expansion
tracked"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Customer uses new feature | Product data | PB-14 adoption |
| Prospect signs up during week | Any | PB-17 track |

## 6. Branch Logic

```mermaid
flowchart TD
    V["Launch week visitor"] --> Q1{"Customer?"}
    Q1 -- "Yes" --> A["Adoption and expansion\n(PB-14)"]
    Q1 -- "No" --> Q2{"Signed up?"}
    Q2 -- "Yes" --> P["PB-17"]
    Q2 -- "No" --> R["Retarget with\nrelease demos"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nSingle launches"]
    L2["Level 2: Advanced\nLaunch week"]
    L3["Level 3: Expert\nWeek + live event"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Not recommended at Basic; run single launches. | n/a | Several releases per quarter. |
| **2. Advanced** | Annual or semiannual launch week with enablement. | Coordination. | Signups and adoption spike. |
| **3. Expert** | Launch week with live event, partners, and community challenges. | Event + community. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

Trial or demo of new capabilities.

## 9. Exclusions & Fatigue Controls

- Do not announce unreleased features as available.

## 10. Measurement & Attribution Caveats

1. Signups, adoption of new features, expansion pipeline.

## 11. Test Plan

1. Post-week review.

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Enterprise | Launch briefings for Tier 1 accounts. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Padding with minor releases.

## 14. Next Decision

- Repeat if adoption and signups rise.

## 15. YAML Spec

```yaml
playbook_id: PB-83
name: Launch Week (Daily Releases + Coordinated Distribution)
status: ESTABLISHED
version: 1.0.0
category: Events & Field
entry_level: Advanced
autonomy_tier: L2_DRAFT_ONLY
funnel_stage: Creation + expansion
triggers:
- signal: Customer uses new feature
  rule: Product data
  action: PB-14 adoption
- signal: Prospect signs up during week
  rule: Any
  action: PB-17 track
levels:
  basic: Not recommended at Basic; run single launches.
  advanced: Annual or semiannual launch week with enablement.
  expert: Launch week with live event, partners, and community challenges.
exclusions:
- Do not announce unreleased features as available.
measurement:
  primary: Signups, adoption of new features, expansion pipeline.
```

---

## Related Playbooks & Templates

- [PB-14](./14-customer-expansion-and-cross-sell-waterfall.md) · [PB-17](./17-free-trial-activation-to-pql-handraiser.md) · [PB-59](./59-short-form-clip-engine.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
