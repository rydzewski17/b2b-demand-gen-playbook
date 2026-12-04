# `[ESTABLISHED]` PB-107: Waterfall Enrichment & CRM Data Hygiene

> **Playbook ID:** `PB-107` | **Lifecycle Status:** `ESTABLISHED`: the mechanics are documented by platforms or are standard practice. Every threshold is a planning default until your own data replaces it (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)) | **Category:** Measurement & RevOps | **Entry Level:** Basic | **Funnel Stage:** RevOps | **Best Fit Motions:** All | **Autonomy Tier:** `L3`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| B2B contact data decays as people change jobs | **Established in practice** | See [Methodology 05](../03-core-methodologies/05-ai-native-outbound-and-revops.md). |
| Multi-source (waterfall) enrichment improves coverage | **Established in practice** | Vendor coverage varies. |
| Effect on routing and targeting | **Measurable** | Match rates and bounce rates. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Thesis

Targeting, routing, suppression, and scoring all fail with bad data. PB-107 runs enrichment through several sources in order, deduplicates, matches leads to accounts, and refreshes stale records on a schedule.

## 2. When to Choose PB-107

**Choose it when:**
- Always for any CRM-driven playbook.

**Do not choose it when:**
- Never skip.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Enrichment sources in priority order.
- [ ] Dedup rules.
- [ ] Lead-to-account matching.
- [ ] Refresh schedule.

## 4. Architecture

```mermaid
flowchart LR
    S0["New or stale record"]
    S1["Enrichment waterfall"]
    S2["Dedup and account match"]
    S3["Validation"]
    S4["Refresh on schedule"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| New record | Any | Enrich |
| Bounce | Any | Mark and re-verify |
| Record older than refresh window | Planning default 6 months | Re-enrich |

## 6. Branch Logic

```mermaid
flowchart TD
    R["Record"] --> Q1{"Source 1 match?"}
    Q1 -- "Yes" --> V["Validate"]
    Q1 -- "No" --> Q2{"Source 2 match?"}
    Q2 -- "Yes" --> V
    Q2 -- "No" --> M["Manual or unknown"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nEnrich + dedup"]
    L2["Level 2: Advanced\nWaterfall + matching"]
    L3["Level 3: Expert\nData contracts + alerts"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | One enrichment source, dedup rules, bounce handling. | CRM admin. | Match and bounce rates measured. |
| **2. Advanced** | Waterfall enrichment, lead-to-account matching, refresh schedule. | Tools. | Coverage and accuracy high. |
| **3. Expert** | Automated data contracts with alerts when quality drops; feeds every agent playbook's pre-flight gate. | RevOps engineering. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

Not applicable; supports routing for all.

## 9. Exclusions & Fatigue Controls

- Do not store data beyond lawful basis.

## 10. Measurement & Attribution Caveats

1. Match rate, bounce rate, duplicate rate.

## 11. Test Plan

1. Monthly data quality report.

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| EU data | Lawful basis per source. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Single-source enrichment with low coverage.
2. No dedup.

## 14. Next Decision

- Keep quality metrics in pre-flight gates.

## 15. YAML Spec

```yaml
playbook_id: PB-107
name: Waterfall Enrichment & CRM Data Hygiene
status: ESTABLISHED
version: 1.0.0
category: Measurement & RevOps
entry_level: Basic
autonomy_tier: L3_SUPERVISED_CLOSED_LOOP
funnel_stage: RevOps
triggers:
- signal: New record
  rule: Any
  action: Enrich
- signal: Bounce
  rule: Any
  action: Mark and re-verify
- signal: Record older than refresh window
  rule: Planning default 6 months
  action: Re-enrich
levels:
  basic: One enrichment source, dedup rules, bounce handling.
  advanced: Waterfall enrichment, lead-to-account matching, refresh schedule.
  expert: Automated data contracts with alerts when quality drops; feeds every agent playbook's pre-flight gate.
exclusions:
- Do not store data beyond lawful basis.
measurement:
  primary: Match rate, bounce rate, duplicate rate.
```

---

## Related Playbooks & Templates

- [PB-104](./104-lead-to-account-scoring-migration.md) · [PB-69](./69-cold-email-infrastructure-and-deliverability.md) · [PB-23](./23-tiered-abm-orchestration-1to1-1tofew-1tomany.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
