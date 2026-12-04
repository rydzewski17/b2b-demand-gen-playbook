# `[ESTABLISHED]` PB-69: Email Infrastructure & Deliverability Hygiene

> **Playbook ID:** `PB-69` | **Lifecycle Status:** `ESTABLISHED`: the mechanics are documented by platforms or are standard practice. Every threshold is a planning default until your own data replaces it (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)) | **Category:** Signal-Based Outbound | **Entry Level:** Basic | **Funnel Stage:** Operations (supports all email plays) | **Best Fit Motions:** All | **Autonomy Tier:** `L3`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| Gmail requires bulk senders to authenticate (SPF, DKIM, DMARC), support one-click unsubscribe, and keep user-reported spam rates below 0.3% | **Established (platform-documented)** | Google email sender guidelines and Postmaster documentation. |
| Senders above about 5,000 messages a day to Gmail are classified as bulk senders | **Established (platform-documented)** | Google sender guidelines. |
| Effect of hygiene on reply and conversion rates | **Established in practice** | Measure inbox placement. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Thesis

Every email playbook fails if messages land in spam. PB-69 is the foundation: authenticated domains, one-click unsubscribe on marketing mail, complaint-rate monitoring, and list hygiene. It is an operations play, but agents must check it before running any email-based playbook.

## 2. When to Choose PB-69

**Choose it when:**
- You send any marketing or outreach email.

**Do not choose it when:**
- Never skip.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] DNS access for SPF, DKIM, DMARC.
- [ ] Unsubscribe handling with fast processing.
- [ ] Postmaster or equivalent monitoring.
- [ ] List hygiene rules.

## 4. Architecture

```mermaid
flowchart LR
    S0["Authenticate domains:
SPF, DKIM, DMARC"]
    S1["One-click unsubscribe
on marketing mail"]
    S2["Monitor complaint rate
and reputation"]
    S3["Clean lists: bounces,
unengaged"]
    S4["Gate email plays on
healthy status"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Complaint rate trending up | Well below 0.3% warning line | Pause campaign; review list and content |
| Hard bounce | Any | Remove address |
| Unengaged 6+ months | Planning default | Re-engagement then removal |

## 6. Branch Logic

```mermaid
flowchart TD
    C["Campaign ready"] --> Q1{"Domain authenticated?"}
    Q1 -- "No" --> F["Fix before sending"]
    Q1 -- "Yes" --> Q2{"Complaint rate healthy?"}
    Q2 -- "No" --> P["Pause and diagnose"]
    Q2 -- "Yes" --> Q3{"List cleaned?"}
    Q3 -- "No" --> CL["Clean list"]
    Q3 -- "Yes" --> S["Send"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nAuthenticate + unsubscribe"]
    L2["Level 2: Advanced\nMonitor + prune"]
    L3["Level 3: Expert\nAutomated send gate"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | SPF, DKIM, DMARC set; unsubscribe in marketing mail; bounce removal. | DNS access. | Monitoring shows healthy status. |
| **2. Advanced** | Postmaster monitoring, complaint alerts, unengaged pruning, separate domains or subdomains for outreach and marketing. | Monitoring tools. | Stable inbox placement. |
| **3. Expert** | Automated pre-send gate blocking any campaign when health metrics breach thresholds; per-domain volume management. | Integration with MAP and sequencer. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

Not applicable; this play protects every other email play's hand-raiser path.

## 9. Exclusions & Fatigue Controls

- Purchased lists without lawful basis.
- Unsubscribed contacts.

## 10. Measurement & Attribution Caveats

1. User-reported spam rate (stay well below provider limits).
2. Bounce rate.
3. Inbox placement tests.

## 11. Test Plan

1. Monthly health review.

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| High volume | Dedicated sending infrastructure. |
| Low volume | Still authenticate. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Sending from unauthenticated domains.
2. Ignoring complaint rates.
3. Mixing outreach and newsletter on the same domain at volume.

## 14. Next Decision

- Keep gate in place; investigate any breach.

## 15. YAML Spec

```yaml
playbook_id: PB-69
name: Email Infrastructure & Deliverability Hygiene
status: ESTABLISHED
version: 1.0.0
category: Signal-Based Outbound
entry_level: Basic
autonomy_tier: L3_SUPERVISED_CLOSED_LOOP
funnel_stage: Operations (supports all email plays)
triggers:
- signal: Complaint rate trending up
  rule: Well below 0.3% warning line
  action: Pause campaign; review list and content
- signal: Hard bounce
  rule: Any
  action: Remove address
- signal: Unengaged 6+ months
  rule: Planning default
  action: Re-engagement then removal
levels:
  basic: SPF, DKIM, DMARC set; unsubscribe in marketing mail; bounce removal.
  advanced: Postmaster monitoring, complaint alerts, unengaged pruning, separate domains or subdomains for outreach and marketing.
  expert: Automated pre-send gate blocking any campaign when health metrics breach thresholds; per-domain volume management.
exclusions:
- Purchased lists without lawful basis.
- Unsubscribed contacts.
measurement:
  primary: User-reported spam rate (stay well below provider limits).
```

---

## Related Playbooks & Templates

- [PB-68](./68-multichannel-sequence-with-deliverability-guardrails.md) · [PB-60](./60-owned-newsletter-as-media-asset.md) · [PB-25](./25-quality-gated-content-syndication.md) · [Cold Outreach Email Strategy](../08-email-and-marketing-automation/03-cold-outreach-email-strategy.md) · [Deliverability & Compliance](../08-email-and-marketing-automation/02-deliverability-authentication-and-compliance.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)

**Sources (platform facts):** Google, [Email sender guidelines](https://support.google.com/a/answer/81126) · Google, [Postmaster Tools dashboards](https://support.google.com/mail/answer/14668346)
