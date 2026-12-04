# `[ESTABLISHED]` PB-108: Creative Fatigue Monitoring & Refresh Loop

> **Playbook ID:** `PB-108` | **Lifecycle Status:** `ESTABLISHED`: the mechanics are documented by platforms or are standard practice. Every threshold is a planning default until your own data replaces it (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)) | **Category:** Measurement & RevOps | **Entry Level:** Basic | **Funnel Stage:** Operations (all paid playbooks) | **Best Fit Motions:** All paid | **Autonomy Tier:** `L3`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| Creative performance decays with repeated exposure | **Established in practice** | See [SOP 04](../05-sops/04-paid-creative-testing-sop.md). |
| Frequency is a leading indicator | **Established in practice** | Per-platform metrics. |
| Refresh timing for your audience | **Unknown until measured** | Monitor. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Thesis

Small B2B audiences see the same ads often, and performance decays. PB-108 monitors frequency and engagement trends per creative and swaps in pre-tested variants (from PB-59 and SOP 04) before costs climb, instead of reacting after the damage.

## 2. When to Choose PB-108

**Choose it when:**
- Any always-on paid playbook.

**Do not choose it when:**
- Never skip for paid.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Per-creative metrics.
- [ ] Fatigue thresholds.
- [ ] Variant library.

## 4. Architecture

```mermaid
flowchart LR
    S0["Per-creative metrics"]
    S1["Fatigue signals:
frequency, CTR decay"]
    S2["Swap in tested variant"]
    S3["Log and learn"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Frequency above threshold | Per platform | Swap variant |
| CTR down vs creative's first 2 weeks | Trend | Swap variant |

## 6. Branch Logic

```mermaid
flowchart TD
    C["Creative"] --> Q1{"Fatigue signal?"}
    Q1 -- "No" --> K["Keep"]
    Q1 -- "Yes" --> Q2{"Variant available?"}
    Q2 -- "Yes" --> S["Swap"]
    Q2 -- "No" --> P["Produce from\nclip library"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nMonthly review"]
    L2["Level 2: Advanced\nAlerts + library"]
    L3["Level 3: Expert\nAuto rotation"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Monthly manual review of frequency and CTR. | Reporting. | Review routine. |
| **2. Advanced** | Alerts on thresholds; variant library. | Automation. | Fewer fatigue drops. |
| **3. Expert** | Automated rotation within approved variant pools (L3). | Rules engine. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

Not applicable.

## 9. Exclusions & Fatigue Controls

- Do not rotate in unapproved claims.

## 10. Measurement & Attribution Caveats

1. Cost per SQO stability over time.

## 11. Test Plan

1. Monthly review.

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Small audiences | Lower thresholds. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Waiting until costs spike.
2. No variant library.

## 14. Next Decision

- Keep loop running.

## 15. YAML Spec

```yaml
playbook_id: PB-108
name: Creative Fatigue Monitoring & Refresh Loop
status: ESTABLISHED
version: 1.0.0
category: Measurement & RevOps
entry_level: Basic
autonomy_tier: L3_SUPERVISED_CLOSED_LOOP
funnel_stage: Operations (all paid playbooks)
triggers:
- signal: Frequency above threshold
  rule: Per platform
  action: Swap variant
- signal: CTR down vs creative's first 2 weeks
  rule: Trend
  action: Swap variant
levels:
  basic: Monthly manual review of frequency and CTR.
  advanced: Alerts on thresholds; variant library.
  expert: Automated rotation within approved variant pools (L3).
exclusions:
- Do not rotate in unapproved claims.
measurement:
  primary: Cost per SQO stability over time.
```

---

## Related Playbooks & Templates

- [PB-59](./59-short-form-clip-engine.md) · [PB-01](./01-youtube-video-waterfall-to-handraiser.md) · [PB-04](./04-linkedin-thought-leader-to-search-and-abx-harvest.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
