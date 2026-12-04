# `[EXPERIMENTAL]` PB-110: AI-Generated Account Research Brief as an Offer

> **Playbook ID:** `PB-110` | **Lifecycle Status:** `EXPERIMENTAL` (Sandbox 20% Pool): a hypothesis with a bounded test and pre-registered pass/fail rules | **Category:** AI-Native Experiments | **Entry Level:** Expert | **Funnel Stage:** Creation (Tier 1–2) | **Best Fit Motions:** Mid-Market, Enterprise, Advisory | **Autonomy Tier:** `L2`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| AI can draft account research quickly | **Established capability** | Accuracy must be verified. |
| Personalized insight opens executive conversations | **Established in practice** | See PB-77. |
| AI-drafted briefs at Tier 2 scale open more meetings | **Hypothesis** | Tested here. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Hypothesis

**H1:** Offering Tier 2 accounts a short, human-verified, AI-drafted research brief on their situation opens more qualified meetings than standard signal-based outreach.

**What is uncertain:**
- Accuracy at scale.
- Whether briefs feel generic.
- Verification time.

## 2. When to Choose PB-110

**Choose it when:**
- Tier 2 accounts with public information.
- Expert reviewers.

**Do not choose it when:**
- No capacity to verify every brief.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Approved sources.
- [ ] Brief template.
- [ ] Fact-check process.
- [ ] Randomized design.

## 4. Architecture

```mermaid
flowchart LR
    S0["Tier 2 account"]
    S1["AI draft from public
sources"]
    S2["Human verification"]
    S3["Offer brief in outreach"]
    S4["Compare meetings vs control"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Brief requested | Any | Deliver within agreed time |
| Verification fails | Any | Do not send |

## 6. Branch Logic

```mermaid
flowchart TD
    A["Tier 2 account"] --> Q1{"Arm"}
    Q1 -- "Control" --> C["Standard outreach"]
    Q1 -- "Treatment" --> B["Brief offer"]
    B --> Q2{"Verified?"}
    Q2 -- "No" --> X["Do not send"]
    Q2 -- "Yes" --> S["Send"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nNot applicable"]
    L2["Level 2: Advanced\nNot applicable"]
    L3["Level 3: Expert\nRandomized brief test"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Not applicable at Basic. | n/a | Verification capacity. |
| **2. Advanced** | Not applicable without PB-77 experience. | n/a | Manual POVs work. |
| **3. Expert** | Randomized test with verified AI briefs. | Reviewers. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

Meeting to discuss the brief.

## 9. Exclusions & Fatigue Controls

- Unverified facts.
- Non-public data.

## 10. Measurement & Attribution Caveats

1. Qualified meetings per 100 accounts by arm; error rate.

## 11. Bounded Test

1. Pre-register; 8–12 weeks.

| Result | Decision |
| :--- | :--- |
| Pass | Graduate |
| Fail | Stop |
| Any factual error sent | Pause and fix process |

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Advisory | Brief = diagnostic preview. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Sending unverified briefs.

## 14. Next Decision

- Graduate or stop.

## 15. YAML Spec

```yaml
playbook_id: PB-110
name: AI-Generated Account Research Brief as an Offer
status: EXPERIMENTAL
version: 1.0.0
category: AI-Native Experiments
entry_level: Expert
autonomy_tier: L2_DRAFT_ONLY
funnel_stage: Creation (Tier 1–2)
triggers:
- signal: Brief requested
  rule: Any
  action: Deliver within agreed time
- signal: Verification fails
  rule: Any
  action: Do not send
levels:
  basic: Not applicable at Basic.
  advanced: Not applicable without PB-77 experience.
  expert: Randomized test with verified AI briefs.
exclusions:
- Unverified facts.
- Non-public data.
measurement:
  primary: Qualified meetings per 100 accounts by arm; error rate.
budget_pool: SANDBOX_20_PCT
test:
  mde: null
  budget_cap_usd: null
  note: REQUIRED before launch
```

---

## Related Playbooks & Templates

- [PB-77](./77-insight-led-strategic-account-pov.md) · [PB-70](./70-exp-ai-researched-outbound-with-human-review.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
