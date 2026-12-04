# `[EXPERIMENTAL]` PB-109: Synthetic Buyer Panel for Message Pre-Testing

> **Playbook ID:** `PB-109` | **Lifecycle Status:** `EXPERIMENTAL` (Sandbox 20% Pool): a hypothesis with a bounded test and pre-registered pass/fail rules | **Category:** AI-Native Experiments | **Entry Level:** Advanced | **Funnel Stage:** Messaging (pre-launch) | **Best Fit Motions:** All | **Autonomy Tier:** `L2`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| AI models can role-play personas | **Established capability** | Outputs reflect training data and prompts. |
| Simulated responses may not match real buyers | **Known limitation** | Never replace real testing. |
| Pre-screening improves real-test hit rate | **Hypothesis** | Tested here. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Hypothesis

**H1:** Screening message variants with a synthetic buyer panel grounded in your own interview transcripts increases the share of variants that win in real buyer tests, saving real test budget.

**What is uncertain:**
- Correlation between synthetic and real preferences.
- Bias in personas.
- Overconfidence in AI feedback.

## 2. When to Choose PB-109

**Choose it when:**
- You have real buyer interview data (PB-98).
- You run real message tests anyway.

**Do not choose it when:**
- Plan to replace real buyer testing.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Persona prompts grounded in transcripts.
- [ ] Variant set.
- [ ] Real test plan for survivors.
- [ ] Comparison method.

## 4. Architecture

```mermaid
flowchart LR
    S0["Personas from real
interview data"]
    S1["Screen variants
synthetically"]
    S2["Top variants to
real buyer tests"]
    S3["Compare hit rate with
unscreened tests"]
    S4["Decide"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Synthetic ranking | Per variant | Top half to real test |
| Real test result | Any | Record agreement with synthetic rank |

## 6. Branch Logic

```mermaid
flowchart TD
    V["Variant set"] --> Q1{"Arm"}
    Q1 -- "Screened" --> S["Synthetic panel\npicks top half"]
    Q1 -- "Unscreened" --> R["Random half"]
    S --> T["Real buyer test"]
    R --> T
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nNot applicable"]
    L2["Level 2: Advanced\nScreened vs random"]
    L3["Level 3: Expert\nStandard pre-screen"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Not applicable at Basic. | n/a | Interview data exists. |
| **2. Advanced** | Screened vs unscreened comparison over several message tests. | Test design. | Readout passes. |
| **3. Expert** | Synthetic screening standard before real tests, recalibrated with each real result. | Graduated test. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

Not applicable.

## 9. Exclusions & Fatigue Controls

- Never present synthetic results as customer research.

## 10. Measurement & Attribution Caveats

1. Real-test win rate of screened vs unscreened variants.

## 11. Bounded Test

1. Pre-register; run across 5+ message tests.

| Result | Decision |
| :--- | :--- |
| Pass: screened variants win more often | Graduate as pre-screen |
| Fail | Stop |
| Inconclusive | Extend |

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Low data | Do not run. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Replacing real research.
2. Ungrounded personas.

## 14. Next Decision

- Graduate or stop.

## 15. YAML Spec

```yaml
playbook_id: PB-109
name: Synthetic Buyer Panel for Message Pre-Testing
status: EXPERIMENTAL
version: 1.0.0
category: AI-Native Experiments
entry_level: Advanced
autonomy_tier: L2_DRAFT_ONLY
funnel_stage: Messaging (pre-launch)
triggers:
- signal: Synthetic ranking
  rule: Per variant
  action: Top half to real test
- signal: Real test result
  rule: Any
  action: Record agreement with synthetic rank
levels:
  basic: Not applicable at Basic.
  advanced: Screened vs unscreened comparison over several message tests.
  expert: Synthetic screening standard before real tests, recalibrated with each real result.
exclusions:
- Never present synthetic results as customer research.
measurement:
  primary: Real-test win rate of screened vs unscreened variants.
budget_pool: SANDBOX_20_PCT
test:
  mde: null
  budget_cap_usd: null
  note: REQUIRED before launch
```

---

## Related Playbooks & Templates

- [PB-53](./53-category-point-of-view-launch.md) · [PB-98](./98-win-loss-interview-program.md) · [PB-112](./112-exp-ai-claim-compliance-checker.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
