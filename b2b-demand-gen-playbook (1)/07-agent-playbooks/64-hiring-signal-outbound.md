# `[ESTABLISHED]` PB-64: Hiring-Signal Outbound

> **Playbook ID:** `PB-64` | **Lifecycle Status:** `ESTABLISHED`: the mechanics are documented by platforms or are standard practice. Every threshold is a planning default until your own data replaces it (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)) | **Category:** Signal-Based Outbound | **Entry Level:** Basic | **Funnel Stage:** Creation | **Best Fit Motions:** Mid-Market, Enterprise, SMB | **Autonomy Tier:** `L2`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| Job postings reveal priorities and tools | **Established in practice** | See [Methodology 02](../03-core-methodologies/02-signal-based-gtm-and-abx.md). |
| Signal-based outreach outperforms static lists | **Established in practice, varies** | Measure per signal type. |
| Conversion | **Unknown until measured** | Track per signal. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Thesis

A company hiring three roles you serve, or posting a job that names your category or a competitor, has told the market what it is working on. PB-64 turns those postings into specific outreach that references the initiative (not the job post itself) within days.

## 2. When to Choose PB-64

**Choose it when:**
- Your buyers' initiatives show up in hiring.
- Job data source available.

**Do not choose it when:**
- Hiring signals are unrelated to your problem.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Signal definitions: roles, keywords, tools in postings.
- [ ] Job data source.
- [ ] ICP filter.
- [ ] Outreach drafts by signal type.

## 4. Architecture

```mermaid
flowchart LR
    S0["Job posting signals"]
    S1["ICP filter and
account match"]
    S2["Signal interpretation:
what initiative?"]
    S3["Specific outreach about
the initiative"]
    S4["Track by signal type"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| New team being built | 3+ related roles | Outreach on scaling that function |
| Posting names your category or competitor | Any | Outreach on evaluation criteria |
| Leadership hire in your buyer role | Any | Wait 30 days; then outreach (PB-65) |

## 6. Branch Logic

```mermaid
flowchart TD
    S["Hiring signal"] --> Q1{"ICP account?"}
    Q1 -- "No" --> X["Ignore"]
    Q1 -- "Yes" --> Q2{"Signal type"}
    Q2 -- "Team build-out" --> T["Scaling outreach"]
    Q2 -- "Tool or category named" --> E["Evaluation outreach"]
    Q2 -- "New leader" --> W["Wait 30 days\nthen PB-65"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nManual weekly review"]
    L2["Level 2: Advanced\nAutomated + drafts"]
    L3["Level 3: Expert\nSignals in account score"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Weekly manual review of postings at TAL accounts. | TAL; SDR time. | Signals produce meetings. |
| **2. Advanced** | Automated signal capture, classification, and drafted outreach for SDR review. | Data source; tooling. | Signal types ranked by meeting rate. |
| **3. Expert** | Hiring signals combined with other signals into PB-23 scores and PB-10 blitzes. | Scoring. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

A meeting about the initiative.

## 9. Exclusions & Fatigue Controls

- Do not say 'I saw your job post' as the main hook.
- Customers route to account owner.

## 10. Measurement & Attribution Caveats

1. Meeting rate per signal type.
2. Compare with non-signal outreach.

## 11. Test Plan

1. Split SDR time: signal vs non-signal for one quarter.

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| SMB | Use owner/founder hiring signals sparingly. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Generic outreach with the signal pasted in.
2. Acting on stale postings.

## 14. Next Decision

- Keep signal types with best meeting rates.

## 15. YAML Spec

```yaml
playbook_id: PB-64
name: Hiring-Signal Outbound
status: ESTABLISHED
version: 1.0.0
category: Signal-Based Outbound
entry_level: Basic
autonomy_tier: L2_DRAFT_ONLY
funnel_stage: Creation
triggers:
- signal: New team being built
  rule: 3+ related roles
  action: Outreach on scaling that function
- signal: Posting names your category or competitor
  rule: Any
  action: Outreach on evaluation criteria
- signal: Leadership hire in your buyer role
  rule: Any
  action: Wait 30 days; then outreach (PB-65)
levels:
  basic: Weekly manual review of postings at TAL accounts.
  advanced: Automated signal capture, classification, and drafted outreach for SDR review.
  expert: Hiring signals combined with other signals into PB-23 scores and PB-10 blitzes.
exclusions:
- Do not say 'I saw your job post' as the main hook.
- Customers route to account owner.
measurement:
  primary: Meeting rate per signal type.
```

---

## Related Playbooks & Templates

- [PB-65](./65-funding-leadership-and-mna-triggers.md) · [PB-10](./10-exp-dark-funnel-trigger-to-instant-surround-sound.md) · [PB-23](./23-tiered-abm-orchestration-1to1-1tofew-1tomany.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
