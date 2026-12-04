# `[ESTABLISHED]` PB-60: Owned Newsletter as a Media Asset

> **Playbook ID:** `PB-60` | **Lifecycle Status:** `ESTABLISHED`: the mechanics are documented by platforms or are standard practice. Every threshold is a planning default until your own data replaces it (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)) | **Category:** Thought Leadership & Creators | **Entry Level:** Advanced | **Funnel Stage:** Creation → nurture | **Best Fit Motions:** All | **Autonomy Tier:** `L2`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| Owned audiences reduce dependence on paid reach | **Established in practice** | See [Methodology 01](../03-core-methodologies/01-dark-social-and-zero-click.md). |
| Deliverability rules for bulk senders (authentication, one-click unsubscribe, low complaint rates) | **Established (platform-documented)** | Gmail sender guidelines. |
| Pipeline from subscribers | **Unknown until measured** | Cohort tracking. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Thesis

A newsletter with a clear editorial promise ('the 5 things a RevOps lead should know this week') becomes an asset you own. It also becomes the best nurture channel because people opted in to read it. PB-60 runs it like media: an editor, a consistent format, honest promotion limits, and growth through PB-41 sponsorships and referrals.

## 2. When to Choose PB-60

**Choose it when:**
- Someone can own it editorially.
- Enough to say weekly or biweekly.

**Do not choose it when:**
- It would be a product-update email in disguise.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Editorial promise and format.
- [ ] Editor.
- [ ] Deliverability setup (SPF, DKIM, DMARC, one-click unsubscribe).
- [ ] Growth plan: site, sponsorships, referrals.

## 4. Architecture

```mermaid
flowchart LR
    S0["Editorial promise"]
    S1["Consistent format
and cadence"]
    S2["Growth: site, PB-41,
referrals"]
    S3["Light product mentions
(e.g., 1 in 5 issues)"]
    S4["Subscriber cohorts to SQO"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Reader clicks product link | Any | Retargeting window |
| Reader replies | Any | Human answers |
| Open rates fall | Trend | Review content and list hygiene |

## 6. Branch Logic

```mermaid
flowchart TD
    S["Subscriber"] --> Q1{"Engaged in last 90 days?"}
    Q1 -- "No" --> RE["Re-engagement, then remove"]
    Q1 -- "Yes" --> Q2{"High-intent action?"}
    Q2 -- "Yes" --> HR["Route per SOP 05"]
    Q2 -- "No" --> K["Keep reading"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nFind the promise"]
    L2["Level 2: Advanced\nRegular issues + growth"]
    L3["Level 3: Expert\nMedia brand"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Not recommended until a clear editorial promise exists; start with PB-54 posts. | n/a | Editorial owner found. |
| **2. Advanced** | Weekly or biweekly issue, growth via site and sponsorships, list hygiene. | Editor; deliverability. | Subscribers grow and engage. |
| **3. Expert** | Newsletter as media brand with sponsors, events, and a referral program. | Media operations. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

Readers reach sales through later high-intent actions or replies.

## 9. Exclusions & Fatigue Controls

- Never add contacts without opt-in.
- Remove unengaged subscribers on schedule.

## 10. Measurement & Attribution Caveats

1. Engaged subscribers.
2. SQOs per subscriber cohort.
3. Complaint rate within sender guidelines.

## 11. Test Plan

1. Quarterly cohort review.

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Enterprise | Monthly executive brief. |
| PLG | Product tips + industry news. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Sales pitch in every issue.
2. Buying lists.
3. Ignoring deliverability rules.

## 14. Next Decision

- Grow or reformat by engagement.

## 15. YAML Spec

```yaml
playbook_id: PB-60
name: Owned Newsletter as a Media Asset
status: ESTABLISHED
version: 1.0.0
category: Thought Leadership & Creators
entry_level: Advanced
autonomy_tier: L2_DRAFT_ONLY
funnel_stage: Creation → nurture
triggers:
- signal: Reader clicks product link
  rule: Any
  action: Retargeting window
- signal: Reader replies
  rule: Any
  action: Human answers
- signal: Open rates fall
  rule: Trend
  action: Review content and list hygiene
levels:
  basic: Not recommended until a clear editorial promise exists; start with PB-54 posts.
  advanced: Weekly or biweekly issue, growth via site and sponsorships, list hygiene.
  expert: Newsletter as media brand with sponsors, events, and a referral program.
exclusions:
- Never add contacts without opt-in.
- Remove unengaged subscribers on schedule.
measurement:
  primary: Engaged subscribers.
```

---

## Related Playbooks & Templates

- [PB-41](./41-newsletter-sponsorship-to-owned-list.md) · [PB-54](./54-founder-and-executive-linkedin-content-system.md) · [PB-69](./69-cold-email-infrastructure-and-deliverability.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)

**Sources (platform facts):** Google, [Email sender guidelines](https://support.google.com/a/answer/81126)
