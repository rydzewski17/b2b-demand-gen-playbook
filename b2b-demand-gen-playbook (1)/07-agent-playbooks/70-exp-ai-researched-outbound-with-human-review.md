# `[EXPERIMENTAL]` PB-70: AI-Researched 1:1 Outbound with Human Review (AI SDR, Supervised)

> **Playbook ID:** `PB-70` | **Lifecycle Status:** `EXPERIMENTAL` (Sandbox 20% Pool): a hypothesis with a bounded test and pre-registered pass/fail rules | **Category:** AI-Native Experiments | **Entry Level:** Advanced | **Funnel Stage:** Creation | **Best Fit Motions:** Mid-Market, Enterprise | **Autonomy Tier:** `L2` (AI drafts; humans approve and send)

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| AI tools can summarize public account information and draft messages | **Established capability** | Quality varies; errors occur. |
| Fully autonomous AI outreach risks errors, spam complaints, and brand damage | **Known risk** | Human review required. |
| AI-assisted outreach yields more meetings per SDR hour without lower quality | **Hypothesis** | Tested here. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Hypothesis

**H1:** AI-researched, human-approved outreach produces more meetings per SDR hour than human-only research, with meeting quality (SQO rate) and complaint rates no worse.

**What is uncertain:**
- Research accuracy (hallucinated facts).
- Whether personalization feels genuine.
- SDR time actually saved after review.

## 2. When to Choose PB-70

**Choose it when:**
- Signal-qualified accounts (PB-63 to PB-67).
- SDRs willing to review drafts.
- Healthy email infrastructure (PB-69).

**Do not choose it when:**
- Plan is to send without human review.
- Deliverability is unhealthy.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Approved sources the agent may use (company site, news, filings, job posts).
- [ ] Fact-check rule: every claim must cite a source the reviewer can open.
- [ ] Draft templates and banned phrases.
- [ ] Randomized test design.

## 4. Architecture

```mermaid
flowchart LR
    S0["Signal-qualified account"]
    S1["Agent research with
cited sources"]
    S2["Draft message"]
    S3["Human review:
facts, tone, relevance"]
    S4["Send from human,
compare with control"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Draft contains uncited claim | Any | Reject draft |
| Reviewer edits heavily | Track edit rate | Improve prompts |
| Complaint rate rises | Any | Pause test |

## 6. Branch Logic

```mermaid
flowchart TD
    A["Account"] --> Q1{"Randomized arm"}
    Q1 -- "Control" --> H["Human research + draft"]
    Q1 -- "Treatment" --> AI["AI research + draft"]
    AI --> Q2{"Passes fact check?"}
    Q2 -- "No" --> RJ["Reject; human writes"]
    Q2 -- "Yes" --> R["Human approves + sends"]
    H --> M["Measure meetings,\nSQOs, complaints"]
    R --> M
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nResearch summaries"]
    L2["Level 2: Advanced\nDrafts + review test"]
    L3["Level 3: Expert\nSampled review at scale"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | AI research summaries only; humans write. | Approved sources. | Summaries accurate in spot checks. |
| **2. Advanced** | AI drafts with mandatory human review; randomized comparison. | Review workflow; test design. | Readout passes. |
| **3. Expert** | AI drafts for high-confidence signals with sampled review; humans for Tier 1. | Graduated test; monitoring. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

Reply or meeting, as in PB-68.

## 9. Exclusions & Fatigue Controls

- Never send unreviewed AI drafts in the test.
- Do not use personal social content beyond professional context.

## 10. Measurement & Attribution Caveats

1. Meetings per SDR hour by arm.
2. SQO rate of meetings.
3. Complaint rate.
4. Factual error rate found in review.

## 11. Bounded Test

1. Randomize accounts 50/50 for 8–12 weeks.
2. Pre-register MDE and guardrails.

| Result | Decision |
| :--- | :--- |
| Pass: more meetings per hour, equal quality and complaints | Graduate |
| Fail | Use AI for research summaries only |
| Guardrail breach | Stop |

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Enterprise | AI research only; humans write. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Hallucinated personalization.
2. Skipping review.
3. Volume increase that harms deliverability.

## 14. Next Decision

- Graduate, limit to research, or stop.

## 15. YAML Spec

```yaml
playbook_id: PB-70
name: AI-Researched 1:1 Outbound with Human Review (AI SDR, Supervised)
status: EXPERIMENTAL
version: 1.0.0
category: AI-Native Experiments
entry_level: Advanced
autonomy_tier: L2_DRAFT_ONLY
funnel_stage: Creation
triggers:
- signal: Draft contains uncited claim
  rule: Any
  action: Reject draft
- signal: Reviewer edits heavily
  rule: Track edit rate
  action: Improve prompts
- signal: Complaint rate rises
  rule: Any
  action: Pause test
levels:
  basic: AI research summaries only; humans write.
  advanced: AI drafts with mandatory human review; randomized comparison.
  expert: AI drafts for high-confidence signals with sampled review; humans for Tier 1.
exclusions:
- Never send unreviewed AI drafts in the test.
- Do not use personal social content beyond professional context.
measurement:
  primary: Meetings per SDR hour by arm.
budget_pool: SANDBOX_20_PCT
test:
  mde: null
  budget_cap_usd: null
  note: REQUIRED before launch
```

---

## Related Playbooks & Templates

- [PB-68](./68-multichannel-sequence-with-deliverability-guardrails.md) · [PB-69](./69-cold-email-infrastructure-and-deliverability.md) · [PB-110](./110-exp-ai-generated-account-research-brief-offer.md) · [Cold Outreach Email Strategy](../08-email-and-marketing-automation/03-cold-outreach-email-strategy.md) · [Deliverability & Compliance](../08-email-and-marketing-automation/02-deliverability-authentication-and-compliance.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
