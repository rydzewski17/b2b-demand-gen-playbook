# `[ESTABLISHED]` PB-77: Insight-Led Strategic Account Point of View

> **Playbook ID:** `PB-77` | **Lifecycle Status:** `ESTABLISHED`: the mechanics are documented by platforms or are standard practice. Every threshold is a planning default until your own data replaces it (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)) | **Category:** ABM & Enterprise | **Entry Level:** Expert | **Funnel Stage:** Creation (Tier 1) | **Best Fit Motions:** Enterprise, Advisory | **Autonomy Tier:** `L2`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| Insight-led selling opens executive conversations | **Established in practice** | Common in enterprise and consulting sales. |
| Research quality determines credibility | **Known requirement** | Use public sources and verify. |
| Effect | **Unknown until measured** | Small samples. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Thesis

A senior executive will make time for a specific, well-researched view of their own situation: 'Here is what we see in your public data, here is what peers did, here is what it could mean for you'. PB-77 builds that for a few Tier 1 accounts per quarter, with AI-assisted research verified by humans.

## 2. When to Choose PB-77

**Choose it when:**
- Tier 1 accounts with public information.
- Expert who can form a credible view.

**Do not choose it when:**
- View would be generic.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Public sources: filings, earnings calls, job posts, press.
- [ ] Peer benchmarks (PB-44/45).
- [ ] Expert author.
- [ ] Exec sponsor for delivery (PB-75).

## 4. Architecture

```mermaid
flowchart LR
    S0["Tier 1 account"]
    S1["Research from
public sources"]
    S2["Specific POV:
situation, peers, options"]
    S3["Delivered exec-to-exec"]
    S4["Working session offer"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Earnings call mentions relevant priority | Any | Draft POV |
| New executive in role | PB-65 | POV as first-90-days brief |

## 6. Branch Logic

```mermaid
flowchart TD
    A["Tier 1 account"] --> Q1{"Specific insight found?"}
    Q1 -- "No" --> W["Wait for trigger"]
    Q1 -- "Yes" --> P["Build POV, verify facts"]
    P --> D["Deliver exec-to-exec"]
    D --> Q2{"Session accepted?"}
    Q2 -- "Yes" --> S["Working session"]
    Q2 -- "No" --> K["Keep relationship"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nNot applicable"]
    L2["Level 2: Advanced\nNot applicable"]
    L3["Level 3: Expert\nQuarterly POVs"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Not applicable at Basic. | n/a | Tier 1 program exists. |
| **2. Advanced** | Not applicable without expert and exec sponsor. | n/a | PB-75 running. |
| **3. Expert** | 3–5 POVs per quarter, AI-assisted research with human verification. | Expert; sponsor. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

Working session accepted.

## 9. Exclusions & Fatigue Controls

- No non-public information.

## 10. Measurement & Attribution Caveats

1. Session acceptance and opportunities from POV accounts.

## 11. Test Plan

1. Track per quarter.

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Advisory | POV is the main BD tool. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Generic POV.
2. Unverified facts.

## 14. Next Decision

- Continue where sessions convert.

## 15. YAML Spec

```yaml
playbook_id: PB-77
name: Insight-Led Strategic Account Point of View
status: ESTABLISHED
version: 1.0.0
category: ABM & Enterprise
entry_level: Expert
autonomy_tier: L2_DRAFT_ONLY
funnel_stage: Creation (Tier 1)
triggers:
- signal: Earnings call mentions relevant priority
  rule: Any
  action: Draft POV
- signal: New executive in role
  rule: PB-65
  action: POV as first-90-days brief
levels:
  basic: Not applicable at Basic.
  advanced: Not applicable without expert and exec sponsor.
  expert: 3–5 POVs per quarter, AI-assisted research with human verification.
exclusions:
- No non-public information.
measurement:
  primary: Session acceptance and opportunities from POV accounts.
```

---

## Related Playbooks & Templates

- [PB-75](./75-executive-sponsor-program.md) · [PB-23](./23-tiered-abm-orchestration-1to1-1tofew-1tomany.md) · [PB-110](./110-exp-ai-generated-account-research-brief-offer.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
