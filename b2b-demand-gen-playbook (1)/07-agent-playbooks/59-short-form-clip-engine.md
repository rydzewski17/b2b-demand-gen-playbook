# `[ESTABLISHED]` PB-59: Short-Form Clip Engine: Repurpose Long-Form Into Shorts

> **Playbook ID:** `PB-59` | **Lifecycle Status:** `ESTABLISHED`: the mechanics are documented by platforms or are standard practice. Every threshold is a planning default until your own data replaces it (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)) | **Category:** Thought Leadership & Creators | **Entry Level:** Basic | **Funnel Stage:** Creation | **Best Fit Motions:** All | **Autonomy Tier:** `L3`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| Short vertical video is distributed widely on LinkedIn and YouTube | **Established in practice** | Platform formats. |
| Repurposing lowers content cost | **Established in practice** | Common practice. |
| Clip performance predicts paid creative winners | **Plausible** | Use organic as a cheap pre-test. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Thesis

Long-form recordings contain many strong 30–60 second moments. A clip engine pulls them out on a schedule, publishes them organically, and promotes the winners as paid creative. It also gives PB-01 and PB-04 a steady supply of tested hooks.

## 2. When to Choose PB-59

**Choose it when:**
- You record long-form content regularly.
- Editing capacity (human or tool-assisted).

**Do not choose it when:**
- No long-form content exists.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Recording library.
- [ ] Clip selection criteria: one idea, strong first 3 seconds, captions.
- [ ] Publishing calendar.
- [ ] Paid test budget.

## 4. Architecture

```mermaid
flowchart LR
    S0["Long-form recordings"]
    S1["Select one-idea moments
with strong openings"]
    S2["Captioned vertical clips"]
    S3["Organic publishing"]
    S4["Winners promoted
as paid creative"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Clip above median engagement | Organic | Promote to paid test |
| Paid clip wins | SOP 04 criteria | Use as PB-01 or PB-04 creative |

## 6. Branch Logic

```mermaid
flowchart TD
    C["Clip"] --> Q1{"Organic above median?"}
    Q1 -- "No" --> A["Archive, learn"]
    Q1 -- "Yes" --> P["Paid test"]
    P --> Q2{"Paid winner?"}
    Q2 -- "Yes" --> U["Use in PB-01 or PB-04"]
    Q2 -- "No" --> A2["Archive"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nClips weekly"]
    L2["Level 2: Advanced\nOrganic-to-paid tests"]
    L3["Level 3: Expert\nTagged clip library"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | 3–5 clips per long-form piece, captioned, posted organically. | Editor or tool. | Steady weekly output. |
| **2. Advanced** | Organic-to-paid testing pipeline per SOP 04. | Paid budget. | Clips become paid winners. |
| **3. Expert** | AI-assisted moment detection, multi-language captions, clip library tagged by hook and persona. | Tooling; library. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

Clips point to the full recording or a mid-step asset.

## 9. Exclusions & Fatigue Controls

- Do not clip customer statements without permission.

## 10. Measurement & Attribution Caveats

1. Organic engagement as pre-test; paid performance per SOP 04.

## 11. Test Plan

1. Monthly review of clip-to-paid winners.

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Technical | Screen-recorded tips. |
| Executive | Opinion moments. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Clips without captions.
2. Clips that need context to make sense.

## 14. Next Decision

- Keep pipeline; feed winners to paid.

## 15. YAML Spec

```yaml
playbook_id: PB-59
name: 'Short-Form Clip Engine: Repurpose Long-Form Into Shorts'
status: ESTABLISHED
version: 1.0.0
category: Thought Leadership & Creators
entry_level: Basic
autonomy_tier: L3_SUPERVISED_CLOSED_LOOP
funnel_stage: Creation
triggers:
- signal: Clip above median engagement
  rule: Organic
  action: Promote to paid test
- signal: Paid clip wins
  rule: SOP 04 criteria
  action: Use as PB-01 or PB-04 creative
levels:
  basic: 3–5 clips per long-form piece, captioned, posted organically.
  advanced: Organic-to-paid testing pipeline per SOP 04.
  expert: AI-assisted moment detection, multi-language captions, clip library tagged by hook and persona.
exclusions:
- Do not clip customer statements without permission.
measurement:
  primary: Organic engagement as pre-test; paid performance per SOP 04.
```

---

## Related Playbooks & Templates

- [PB-01](./01-youtube-video-waterfall-to-handraiser.md) · [PB-04](./04-linkedin-thought-leader-to-search-and-abx-harvest.md) · [PB-47](./47-youtube-search-channel-how-to-videos.md) · [PB-57](./57-podcast-guest-tour.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
