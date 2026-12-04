# `[ESTABLISHED]` PB-71: Personalized Video Prospecting (Recorded by a Real Person)

> **Playbook ID:** `PB-71` | **Lifecycle Status:** `ESTABLISHED`: the mechanics are documented by platforms or are standard practice. Every threshold is a planning default until your own data replaces it (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)) | **Category:** Signal-Based Outbound | **Entry Level:** Advanced | **Funnel Stage:** Creation → hand-raiser | **Best Fit Motions:** Mid-Market, Enterprise, Advisory | **Autonomy Tier:** `L2`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| Short personal videos are a common outreach format | **Established in practice** | Several tools support it. |
| AI-generated avatars or voice clones in outreach raise disclosure and trust issues | **Known risk** | If tested, disclose clearly; treat as experimental. |
| Meeting lift over text outreach | **Unknown until measured** | Test per segment. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Thesis

A 60–90 second video that shows you looked at the buyer's actual situation (their pricing page, their public process, a benchmark) proves effort no template can fake. PB-71 reserves it for accounts where that effort is worth it, recorded by a real person.

## 2. When to Choose PB-71

**Choose it when:**
- Tier 1–2 accounts with a clear observation to share.
- Sellers comfortable on camera.

**Do not choose it when:**
- High-volume lists.
- Plan to use undisclosed AI avatars.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Account research note.
- [ ] Recording tool with view tracking.
- [ ] Script outline: observation, idea, offer.

## 4. Architecture

```mermaid
flowchart LR
    S0["Tier 1-2 account"]
    S1["One specific observation"]
    S2["60-90s recorded video"]
    S3["Send with plain text
summary"]
    S4["Follow up once"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Video viewed | Any | Follow up in 2 days with a question, not 'saw you watched' |
| No view | 5 days | One text follow-up, then stop |

## 6. Branch Logic

```mermaid
flowchart TD
    V["Video sent"] --> Q1{"Reply?"}
    Q1 -- "Yes" --> M["Meeting"]
    Q1 -- "No" --> Q2{"Viewed?"}
    Q2 -- "Yes" --> F["Follow-up question"]
    Q2 -- "No" --> T["One text follow-up, stop"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nTop 10 accounts"]
    L2["Level 2: Advanced\nIn Tier 1-2 sequences"]
    L3["Level 3: Expert\nDeal acceleration use"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Videos for top 10 accounts per month. | Recording tool. | Reply rate measurable. |
| **2. Advanced** | Videos inside PB-68 sequences for Tier 1–2; templates for observation types. | Process. | Lift vs text-only measured. |
| **3. Expert** | Video used in PB-24 deal acceleration; AI-avatar variant tested separately with disclosure (experimental). | Disclosure policy. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

Reply or booked meeting from the video page.

## 9. Exclusions & Fatigue Controls

- Undisclosed synthetic video.
- Mass sends.

## 10. Measurement & Attribution Caveats

1. Reply and meeting rate vs text-only for matched accounts.

## 11. Test Plan

1. Split Tier 2 accounts: video vs text first touch.

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Advisory | Short teardown of their public process. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Generic videos.
2. Mentioning view tracking.

## 14. Next Decision

- Keep for segments with lift.

## 15. YAML Spec

```yaml
playbook_id: PB-71
name: Personalized Video Prospecting (Recorded by a Real Person)
status: ESTABLISHED
version: 1.0.0
category: Signal-Based Outbound
entry_level: Advanced
autonomy_tier: L2_DRAFT_ONLY
funnel_stage: Creation → hand-raiser
triggers:
- signal: Video viewed
  rule: Any
  action: Follow up in 2 days with a question, not 'saw you watched'
- signal: No view
  rule: 5 days
  action: One text follow-up, then stop
levels:
  basic: Videos for top 10 accounts per month.
  advanced: Videos inside PB-68 sequences for Tier 1–2; templates for observation types.
  expert: Video used in PB-24 deal acceleration; AI-avatar variant tested separately with disclosure (experimental).
exclusions:
- Undisclosed synthetic video.
- Mass sends.
measurement:
  primary: Reply and meeting rate vs text-only for matched accounts.
```

---

## Related Playbooks & Templates

- [PB-68](./68-multichannel-sequence-with-deliverability-guardrails.md) · [PB-24](./24-in-pipeline-deal-acceleration-and-multithreading.md) · [PB-23](./23-tiered-abm-orchestration-1to1-1tofew-1tomany.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
