# `[EXPERIMENTAL]` PB-111: Consented Voice-AI Callback for Inbound Requests

> **Playbook ID:** `PB-111` | **Lifecycle Status:** `EXPERIMENTAL` (Sandbox 20% Pool): a hypothesis with a bounded test and pre-registered pass/fail rules | **Category:** AI-Native Experiments | **Entry Level:** Expert | **Funnel Stage:** Conversion | **Best Fit Motions:** SMB, Mid-Market (high inbound volume) | **Autonomy Tier:** `L2`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| Fast response to inbound requests improves meeting rates | **Established in practice** | See [SOP 05](../05-sops/05-lead-routing-and-speed-to-lead-sop.md). |
| AI-generated voice calls are regulated as artificial-voice calls in some jurisdictions and need prior consent | **Legal requirement** | Counsel must approve consent language and call rules before any test. |
| AI callbacks improve booked, qualified meetings | **Hypothesis** | Tested here. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Hypothesis

**H1:** For inbound requesters who explicitly consent to an automated call, an AI voice callback within minutes increases qualified meetings compared with human callback within the standard SLA, without raising complaints.

**What is uncertain:**
- Legal requirements by jurisdiction.
- Buyer acceptance of AI voice.
- Qualification accuracy.

## 2. When to Choose PB-111

**Choose it when:**
- High inbound volume and SLA misses.
- Legal approval obtained.

**Do not choose it when:**
- No explicit consent capture.
- Legal review not done.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Consent language approved by counsel.
- [ ] Disclosure script (states it is an AI).
- [ ] Human handoff option.
- [ ] Randomized design.

## 4. Architecture

```mermaid
flowchart LR
    S0["Inbound request with
explicit consent"]
    S1["AI callback with
disclosure"]
    S2["Qualify + book or
hand to human"]
    S3["Compare with human
callback arm"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Consent given | Form checkbox (not pre-ticked) | Eligible for AI arm |
| Caller asks for human | Any | Immediate handoff |
| Complaint | Any | Review; stop if pattern |

## 6. Branch Logic

```mermaid
flowchart TD
    R["Inbound request"] --> Q1{"Explicit consent\nto automated call?"}
    Q1 -- "No" --> H["Human callback only"]
    Q1 -- "Yes" --> Q2{"Arm"}
    Q2 -- "Control" --> H2["Human callback"]
    Q2 -- "Treatment" --> AI["AI callback with disclosure"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nNot applicable"]
    L2["Level 2: Advanced\nNot applicable"]
    L3["Level 3: Expert\nConsented randomized test"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Not applicable at Basic. | n/a | Legal review complete. |
| **2. Advanced** | Not applicable without legal approval. | n/a | Approval obtained. |
| **3. Expert** | Randomized test among consenting requesters only. | Counsel; vendor. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

Booked meeting.

## 9. Exclusions & Fatigue Controls

- Anyone without explicit consent.
- Regions where counsel does not approve.

## 10. Measurement & Attribution Caveats

1. Qualified meetings per 100 requests; complaints; handoff rate.

## 11. Bounded Test

1. Pre-register; counsel sign-off; small sample first.

| Result | Decision |
| :--- | :--- |
| Pass with zero compliance issues | Graduate in approved regions |
| Any compliance issue | Stop |
| Fail | Stop |

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Enterprise | Not recommended. |

**Escalate to a human** before any change to consent language, call rules, regions, or scripts. This playbook must not run without counsel approval.

## 13. Failure Modes

1. Calling without consent.
2. Hiding that it is AI.

## 14. Next Decision

- Graduate in approved regions or stop.

## 15. YAML Spec

```yaml
playbook_id: PB-111
name: Consented Voice-AI Callback for Inbound Requests
status: EXPERIMENTAL
version: 1.0.0
category: AI-Native Experiments
entry_level: Expert
autonomy_tier: L2_DRAFT_ONLY
funnel_stage: Conversion
triggers:
- signal: Consent given
  rule: Form checkbox (not pre-ticked)
  action: Eligible for AI arm
- signal: Caller asks for human
  rule: Any
  action: Immediate handoff
- signal: Complaint
  rule: Any
  action: Review; stop if pattern
levels:
  basic: Not applicable at Basic.
  advanced: Not applicable without legal approval.
  expert: Randomized test among consenting requesters only.
exclusions:
- Anyone without explicit consent.
- Regions where counsel does not approve.
measurement:
  primary: Qualified meetings per 100 requests; complaints; handoff rate.
budget_pool: SANDBOX_20_PCT
test:
  mde: null
  budget_cap_usd: null
  note: REQUIRED before launch
```

---

## Related Playbooks & Templates

- [PB-87](./87-demo-request-form-and-instant-scheduler.md) · [PB-21](./21-exp-ai-chat-concierge-inbound-qualification.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
