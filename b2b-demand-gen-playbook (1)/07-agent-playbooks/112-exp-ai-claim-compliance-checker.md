# `[EXPERIMENTAL]` PB-112: AI Pre-Publish Claim & Brand Compliance Checker

> **Playbook ID:** `PB-112` | **Lifecycle Status:** `EXPERIMENTAL` (Sandbox 20% Pool): a hypothesis with a bounded test and pre-registered pass/fail rules | **Category:** AI-Native Experiments | **Entry Level:** Advanced | **Funnel Stage:** Operations (all playbooks) | **Best Fit Motions:** All | **Autonomy Tier:** `L2`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| Agents can compare text to rule lists | **Established capability** | False positives and misses occur. |
| Unsupported claims are a legal and brand risk | **Known risk** | Every playbook requires claim_id. |
| AI checker reduces errors reaching publication | **Hypothesis** | Tested here. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Hypothesis

**H1:** An AI checker that flags claims without a claim_id, banned phrases, and missing disclosures, used before human review, reduces errors reaching publication compared with human review alone, without slowing publishing materially.

**What is uncertain:**
- False-positive rate.
- Missed subtle claims.
- Reviewer over-reliance.

## 2. When to Choose PB-112

**Choose it when:**
- High content volume.
- Claim-evidence library exists.

**Do not choose it when:**
- No claim library to check against.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Claim-evidence library.
- [ ] Brand and disclosure rules.
- [ ] Review workflow.
- [ ] Error audit method.

## 4. Architecture

```mermaid
flowchart LR
    S0["Draft asset"]
    S1["AI check vs claims
and rules"]
    S2["Flags to human reviewer"]
    S3["Publish"]
    S4["Audit errors in sample"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Uncited numeric claim | Any | Block until claim_id added |
| Missing disclosure | Sponsored content | Block |

## 6. Branch Logic

```mermaid
flowchart TD
    D["Draft"] --> Q1{"Arm"}
    Q1 -- "Human only" --> H["Human review"]
    Q1 -- "AI + human" --> A["AI check, then human"]
    H --> P["Publish"]
    A --> P
    P --> AU["Audit sample for errors"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nManual checklist"]
    L2["Level 2: Advanced\nRandomized test"]
    L3["Level 3: Expert\nMandatory gate"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Not applicable at Basic; use a manual checklist. | n/a | Claim library exists. |
| **2. Advanced** | Randomized comparison on content batches. | Tooling. | Readout passes. |
| **3. Expert** | Checker as mandatory pre-flight gate in every playbook. | Graduated test. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

Not applicable.

## 9. Exclusions & Fatigue Controls

- Checker never auto-publishes.

## 10. Measurement & Attribution Caveats

1. Errors per 100 published assets by arm; review time.

## 11. Bounded Test

1. Pre-register; 8 weeks.

| Result | Decision |
| :--- | :--- |
| Pass | Make it a pre-flight gate |
| Fail | Keep manual checklist |
| Inconclusive | Extend |

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Regulated | Legal review remains mandatory. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Treating the checker as legal review.

## 14. Next Decision

- Graduate or stop.

## 15. YAML Spec

```yaml
playbook_id: PB-112
name: AI Pre-Publish Claim & Brand Compliance Checker
status: EXPERIMENTAL
version: 1.0.0
category: AI-Native Experiments
entry_level: Advanced
autonomy_tier: L2_DRAFT_ONLY
funnel_stage: Operations (all playbooks)
triggers:
- signal: Uncited numeric claim
  rule: Any
  action: Block until claim_id added
- signal: Missing disclosure
  rule: Sponsored content
  action: Block
levels:
  basic: Not applicable at Basic; use a manual checklist.
  advanced: Randomized comparison on content batches.
  expert: Checker as mandatory pre-flight gate in every playbook.
exclusions:
- Checker never auto-publishes.
measurement:
  primary: Errors per 100 published assets by arm; review time.
budget_pool: SANDBOX_20_PCT
test:
  mde: null
  budget_cap_usd: null
  note: REQUIRED before launch
```

---

## Related Playbooks & Templates

- [PB-109](./109-exp-synthetic-buyer-panel-message-pretest.md) · [PB-07](./07-exp-autonomous-full-stack-lp-and-ad-co-evolution.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
