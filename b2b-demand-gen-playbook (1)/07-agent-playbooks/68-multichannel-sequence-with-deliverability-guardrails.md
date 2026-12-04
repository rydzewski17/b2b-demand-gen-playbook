# `[ESTABLISHED]` PB-68: Multichannel Sequence (Email + LinkedIn + Phone) with Deliverability Guardrails

> **Playbook ID:** `PB-68` | **Lifecycle Status:** `ESTABLISHED`: the mechanics are documented by platforms or are standard practice. Every threshold is a planning default until your own data replaces it (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)) | **Category:** Signal-Based Outbound | **Entry Level:** Basic | **Funnel Stage:** Creation → hand-raiser | **Best Fit Motions:** All sales-led | **Autonomy Tier:** `L2`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| Mixing channels in outreach is standard sales practice | **Established in practice** | See [Methodology 05](../03-core-methodologies/05-ai-native-outbound-and-revops.md). |
| Bulk senders must authenticate, offer one-click unsubscribe, and keep spam complaints low | **Established (platform-documented)** | Gmail sender guidelines and bulk sender requirements. |
| Call and text rules depend on jurisdiction and consent | **Legal requirement** | Legal review before calling or texting. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Thesis

Outreach works when it is relevant, short, and comes through more than one channel from a real person. It fails when volume damages deliverability or breaks consent rules. PB-68 runs a short sequence only on accounts with a reason to contact, with email volume and complaint rates inside mailbox-provider limits.

## 2. When to Choose PB-68

**Choose it when:**
- Accounts have a signal (PB-63 to PB-67).
- Sender domains are authenticated.
- Legal guidance on calls and texts exists.

**Do not choose it when:**
- Purchased lists with no signal or basis.
- Sending infrastructure not authenticated.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Signal-qualified account list.
- [ ] Authenticated sending (SPF, DKIM, DMARC).
- [ ] Unsubscribe handling.
- [ ] Sequence: 3–5 touches over 2–3 weeks.
- [ ] Call/text rules from legal.

## 4. Architecture

```mermaid
flowchart LR
    S0["Signal-qualified accounts"]
    S1["Research note per account"]
    S2["Touches: email, LinkedIn,
call (where allowed)"]
    S3["Stop on reply or
unsubscribe"]
    S4["Track meetings and
complaint rate"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Reply | Any | Stop sequence; human response |
| Unsubscribe or complaint | Any | Stop and suppress |
| Complaint rate rising | Approaching provider limits | Pause sending; review lists |

## 6. Branch Logic

```mermaid
flowchart TD
    A["Account in sequence"] --> Q1{"Reply?"}
    Q1 -- "Yes, interested" --> M["Meeting"]
    Q1 -- "Yes, not now" --> W["Note timing; stop"]
    Q1 -- "Unsubscribe" --> S["Suppress"]
    Q1 -- "No reply after last touch" --> E["End. No re-sequence\nwithout new signal"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\n3-touch on signals"]
    L2["Level 2: Advanced\nResearch + phone"]
    L3["Level 3: Expert\nVariants + AI research"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | 3-touch email + LinkedIn sequence on signal accounts; authenticated domain. | Authentication; unsubscribe. | Reply rates measurable and complaints low. |
| **2. Advanced** | Research notes per account; phone where permitted; complaint monitoring. | Postmaster monitoring; legal guidance. | Meetings per account stable. |
| **3. Expert** | Sequence variants by signal and persona; AI-assisted research (PB-70); per-domain volume management. | Tooling. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

Reply or booked meeting.

## 9. Exclusions & Fatigue Controls

- Contacts who unsubscribed or objected.
- Customers.
- Calls/texts without required consent.

## 10. Measurement & Attribution Caveats

1. Meetings per 100 accounts.
2. Complaint and bounce rates within provider limits.

## 11. Test Plan

1. A/B first-touch angle per signal type.

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| EU contacts | Check legal basis for outreach. |
| Enterprise | Fewer, more researched touches. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Volume over relevance.
2. Ignoring complaint rates.
3. Calling without legal review.

## 14. Next Decision

- Keep variants with best meetings per account.

## 15. YAML Spec

```yaml
playbook_id: PB-68
name: Multichannel Sequence (Email + LinkedIn + Phone) with Deliverability Guardrails
status: ESTABLISHED
version: 1.0.0
category: Signal-Based Outbound
entry_level: Basic
autonomy_tier: L2_DRAFT_ONLY
funnel_stage: Creation → hand-raiser
triggers:
- signal: Reply
  rule: Any
  action: Stop sequence; human response
- signal: Unsubscribe or complaint
  rule: Any
  action: Stop and suppress
- signal: Complaint rate rising
  rule: Approaching provider limits
  action: Pause sending; review lists
levels:
  basic: 3-touch email + LinkedIn sequence on signal accounts; authenticated domain.
  advanced: Research notes per account; phone where permitted; complaint monitoring.
  expert: Sequence variants by signal and persona; AI-assisted research (PB-70); per-domain volume management.
exclusions:
- Contacts who unsubscribed or objected.
- Customers.
- Calls/texts without required consent.
measurement:
  primary: Meetings per 100 accounts.
```

---

## Related Playbooks & Templates

- [PB-69](./69-cold-email-infrastructure-and-deliverability.md) · [PB-70](./70-exp-ai-researched-outbound-with-human-review.md) · [PB-64](./64-hiring-signal-outbound.md) · [Cold Outreach Email Strategy](../08-email-and-marketing-automation/03-cold-outreach-email-strategy.md) · [Deliverability & Compliance](../08-email-and-marketing-automation/02-deliverability-authentication-and-compliance.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)

**Sources (platform facts):** Google, [Email sender guidelines](https://support.google.com/a/answer/81126)
