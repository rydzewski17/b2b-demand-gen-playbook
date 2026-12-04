# `[EXPERIMENTAL]` PB-45: Live Benchmark Data Product from Anonymized Customer Data

> **Playbook ID:** `PB-45` | **Lifecycle Status:** `EXPERIMENTAL` (Sandbox 20% Pool): a hypothesis with a bounded test and pre-registered pass/fail rules | **Category:** Content, SEO & AI Search | **Entry Level:** Expert | **Funnel Stage:** Creation → consideration | **Best Fit Motions:** PLG, SaaS with usage data | **Autonomy Tier:** `L2`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| Aggregated benchmarks from product data attract repeat visits and citations | **Established in practice for some categories** | Varies by data uniqueness. |
| Using customer data requires contractual permission and privacy safeguards | **Legal requirement** | Check terms of service, DPAs, and minimum aggregation thresholds. |
| A live benchmark produces more SQOs per dollar than an annual report | **Hypothesis** | Tested here. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Hypothesis

**H1:** A live, regularly updated benchmark built from anonymized, aggregated product data generates more SQOs per dollar than an annual survey report, because buyers return to it and request personal readouts.

**What is uncertain:**
- Whether customer contracts permit aggregated use.
- Re-identification risk in small segments.
- Whether buyers trust vendor-sourced benchmarks.

## 2. When to Choose PB-45

**Choose it when:**
- Contracts allow aggregated, anonymized use of usage data.
- Data covers enough customers per segment.
- Data team can maintain the pipeline.

**Do not choose it when:**
- No contractual permission.
- Too few customers per segment to anonymize safely.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Legal sign-off on data use.
- [ ] Minimum aggregation threshold per segment.
- [ ] Benchmark page and comparison tool.
- [ ] Personal readout offer.
- [ ] Pre-registered test.

## 4. Architecture

```mermaid
flowchart LR
    S0["Legal sign-off and
aggregation thresholds"]
    S1["Aggregated metrics
by segment"]
    S2["Public benchmark page
+ compare tool"]
    S3["Personal readout offer"]
    S4["Compare SQOs per dollar
with annual report"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Segment below aggregation threshold | Any | Hide segment |
| Visitor compares own numbers | Tool use | Offer personal readout |
| Monthly refresh | Data pipeline | Update page and notify subscribers |

## 6. Branch Logic

```mermaid
flowchart TD
    V["Benchmark visitor"] --> Q1{"Used compare tool?"}
    Q1 -- "No" --> R["Retarget with\nsegment highlights"]
    Q1 -- "Yes" --> Q2{"Requested readout?"}
    Q2 -- "Yes" --> HR["Hand-raiser:\nreadout session"]
    Q2 -- "No" --> N["Monthly update emails\nif subscribed"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nNot applicable"]
    L2["Level 2: Advanced\nQuarterly pilot"]
    L3["Level 3: Expert\nLive benchmark"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Not applicable at Basic. | n/a | Annual report (PB-44) exists. |
| **2. Advanced** | Quarterly-updated benchmark for 1–2 metrics with legal sign-off. | Data pipeline; legal. | Test readout passes. |
| **3. Expert** | Monthly live benchmark with compare tool, readouts, and AI-answer citation tracking. | Graduated test. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

The personal readout request: 'compare my numbers to my segment with an expert'.

## 9. Exclusions & Fatigue Controls

- Segments below aggregation threshold.
- Any data not covered by permission.

## 10. Measurement & Attribution Caveats

1. SQOs per dollar versus the annual report program.
2. Return visits and citations.
3. Privacy incidents (must be zero).

## 11. Bounded Test

1. Pre-register MDE, budget cap, 6-month window.
2. Run benchmark alongside annual report; compare SQOs per dollar.
3. Privacy review each refresh.

| Result | Decision |
| :--- | :--- |
| Pass: higher SQOs per dollar, zero privacy issues | Graduate |
| Fail | Return to annual report only |
| Any privacy issue | Stop immediately |

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Small customer base | Combine with survey data. |
| Regulated data | Do not run. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Publishing segments small enough to identify a customer.
2. Using data without contractual permission.

## 14. Next Decision

- Graduate, revert, or stop.

## 15. YAML Spec

```yaml
playbook_id: PB-45
name: Live Benchmark Data Product from Anonymized Customer Data
status: EXPERIMENTAL
version: 1.0.0
category: Content, SEO & AI Search
entry_level: Expert
autonomy_tier: L2_DRAFT_ONLY
funnel_stage: Creation → consideration
triggers:
- signal: Segment below aggregation threshold
  rule: Any
  action: Hide segment
- signal: Visitor compares own numbers
  rule: Tool use
  action: Offer personal readout
- signal: Monthly refresh
  rule: Data pipeline
  action: Update page and notify subscribers
levels:
  basic: Not applicable at Basic.
  advanced: Quarterly-updated benchmark for 1–2 metrics with legal sign-off.
  expert: Monthly live benchmark with compare tool, readouts, and AI-answer citation tracking.
exclusions:
- Segments below aggregation threshold.
- Any data not covered by permission.
measurement:
  primary: SQOs per dollar versus the annual report program.
budget_pool: SANDBOX_20_PCT
test:
  mde: null
  budget_cap_usd: null
  note: REQUIRED before launch
```

---

## Related Playbooks & Templates

- [PB-44](./44-original-research-report-tentpole.md) · [PB-02](./02-interactive-tool-magnet-to-retargeting-blitz.md) · [PB-51](./51-exp-ai-answer-share-of-voice-and-gap-closing.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
