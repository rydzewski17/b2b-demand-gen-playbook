# `[ESTABLISHED]` PB-87: Demo Request Form + Instant Scheduler

> **Playbook ID:** `PB-87` | **Lifecycle Status:** `ESTABLISHED`: the mechanics are documented by platforms or are standard practice. Every threshold is a planning default until your own data replaces it (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)) | **Category:** Product-Led & Conversion | **Entry Level:** Basic | **Funnel Stage:** Conversion | **Best Fit Motions:** SMB, Mid-Market, Enterprise | **Autonomy Tier:** `L3`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| Shorter forms and instant scheduling are common CRO practices | **Established in practice** | See [Methodology 06](../03-core-methodologies/06-cro-and-conversion-architecture.md). |
| Speed-to-lead affects meeting rates | **Established in practice** | See [SOP 05](../05-sops/05-lead-routing-and-speed-to-lead-sop.md). |
| Lift in your funnel | **Unknown until measured** | A/B test. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Thesis

The demo form is the last step before revenue, and many lose buyers there with long forms and 'someone will be in touch'. PB-87 asks for a work email and maybe one question, enriches the rest, and shows qualified buyers a calendar immediately. Others get a self-serve path.

## 2. When to Choose PB-87

**Choose it when:**
- Demo requests are a main conversion path.

**Do not choose it when:**
- No enrichment or routing exists.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Enrichment tool.
- [ ] Routing rules (SOP 05).
- [ ] Scheduler.
- [ ] Self-serve path for non-qualified.

## 4. Architecture

```mermaid
flowchart LR
    S0["Short form:
work email + 1 question"]
    S1["Enrichment"]
    S2["Qualified: instant calendar"]
    S3["Not qualified:
self-serve path"]
    S4["Track show rate and SQOs"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Qualified submission | Enrichment match | Show calendar |
| Unqualified | No match or non-ICP | Self-serve resources |
| No booking after form | 5 minutes | SDR outreach per SOP 05 |

## 6. Branch Logic

```mermaid
flowchart TD
    F["Form submitted"] --> Q1{"Enriched as ICP?"}
    Q1 -- "Yes" --> C["Instant calendar"]
    Q1 -- "No" --> S["Self-serve path"]
    C --> Q2{"Booked?"}
    Q2 -- "Yes" --> M["Meeting"]
    Q2 -- "No" --> R["SDR follow-up\nwithin SLA"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nShort form + calendar"]
    L2["Level 2: Advanced\nEnriched routing"]
    L3["Level 3: Expert\nPersonalized post-submit"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Shorter form and calendar for all. | Scheduler. | Bookings rise. |
| **2. Advanced** | Enrichment-based routing; self-serve path for non-ICP. | Enrichment; routing. | Show and SQO rates stable. |
| **3. Expert** | Personalized post-submit page by persona; PB-21 assistant for questions. | Personalization. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

Booked meeting.

## 9. Exclusions & Fatigue Controls

- Students, competitors (route to self-serve).

## 10. Measurement & Attribution Caveats

1. Form completion, booking rate, show rate, SQO rate.

## 11. Test Plan

1. A/B old vs new form.

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Enterprise | Route to AE calendar. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Long forms.
2. No path for non-ICP.

## 14. Next Decision

- Keep winning variant.

## 15. YAML Spec

```yaml
playbook_id: PB-87
name: Demo Request Form + Instant Scheduler
status: ESTABLISHED
version: 1.0.0
category: Product-Led & Conversion
entry_level: Basic
autonomy_tier: L3_SUPERVISED_CLOSED_LOOP
funnel_stage: Conversion
triggers:
- signal: Qualified submission
  rule: Enrichment match
  action: Show calendar
- signal: Unqualified
  rule: No match or non-ICP
  action: Self-serve resources
- signal: No booking after form
  rule: 5 minutes
  action: SDR outreach per SOP 05
levels:
  basic: Shorter form and calendar for all.
  advanced: Enrichment-based routing; self-serve path for non-ICP.
  expert: Personalized post-submit page by persona; PB-21 assistant for questions.
exclusions:
- Students, competitors (route to self-serve).
measurement:
  primary: Form completion, booking rate, show rate, SQO rate.
```

---

## Related Playbooks & Templates

- [PB-12](./12-high-intent-page-abandonment-recovery.md) · [PB-21](./21-exp-ai-chat-concierge-inbound-qualification.md) · [PB-86](./86-self-serve-pricing-and-quote-builder.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
