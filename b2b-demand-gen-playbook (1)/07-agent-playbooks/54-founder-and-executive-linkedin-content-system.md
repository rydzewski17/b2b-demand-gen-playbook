# `[ESTABLISHED]` PB-54: Founder & Executive LinkedIn Content System

> **Playbook ID:** `PB-54` | **Lifecycle Status:** `ESTABLISHED`: the mechanics are documented by platforms or are standard practice. Every threshold is a planning default until your own data replaces it (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)) | **Category:** Thought Leadership & Creators | **Entry Level:** Basic | **Funnel Stage:** Creation | **Best Fit Motions:** All | **Autonomy Tier:** `L2` (drafts only; the executive approves and posts)

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| Personal profiles often reach more people organically than company pages on LinkedIn | **Established in practice** | See [Methodology 03](../03-core-methodologies/03-content-engines-and-exec-brand.md). |
| Thought Leader Ads let companies promote employee posts | **Established (platform-documented)** | LinkedIn ads documentation. |
| Pipeline effect | **Unknown until measured** | SRA, profile-to-site visits, account engagement. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Thesis

Buyers follow people more than logos. An executive who shares specific lessons, numbers, and opinions from real work builds trust with the ICP over months. PB-54 makes that sustainable: a weekly interview with the executive, posts drafted from their own words, the executive's final edit, and the best posts amplified to target accounts with Thought Leader Ads (feeding PB-04).

## 2. When to Choose PB-54

**Choose it when:**
- An executive has real expertise and 30–60 minutes a week.
- The ICP is active on LinkedIn.
- Someone can draft and manage the calendar.

**Do not choose it when:**
- The executive will not review posts (do not post as them without approval).
- Content would be generic motivational posts.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Weekly 30-minute interview slot.
- [ ] Topic list tied to the POV (PB-53).
- [ ] Drafting support and approval workflow.
- [ ] SRA field mentioning the executive.

## 4. Architecture

```mermaid
flowchart LR
    S0["Weekly interview:
stories, numbers, opinions"]
    S1["Drafts in the
executive's voice"]
    S2["Executive edits
and posts"]
    S3["Top posts amplified
as Thought Leader Ads"]
    S4["SRA and account
engagement tracked"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Post outperforms executive's median | Engagement | Amplify to TAL via Thought Leader Ads |
| Recurring comment question | Any | Next week's topic |
| Target-account commenter | Matched account | Inform AE; no cold DM citing the comment |

## 6. Branch Logic

```mermaid
flowchart TD
    P["Published post"] --> Q1{"Above median\nengagement?"}
    Q1 -- "No" --> L["Learn: topic or hook"]
    Q1 -- "Yes" --> Q2{"Relevant to ICP\nbuying problem?"}
    Q2 -- "Yes" --> A["Amplify to TAL\nwith Thought Leader Ad"]
    Q2 -- "No" --> O["Keep organic only"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nWeekly posts"]
    L2["Level 2: Advanced\nPillars + amplification"]
    L3["Level 3: Expert\nMulti-voice system"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Weekly posts drafted from interviews; executive posts personally. | Executive time; drafter. | Consistent cadence for 8+ weeks. |
| **2. Advanced** | Topic pillars tied to POV; Thought Leader Ads on top posts to TAL; SRA tracking. | Ads budget; TAL. | Posts drive measurable account engagement. |
| **3. Expert** | Several executives and experts on coordinated pillars; posts repurposed to video (PB-59) and newsletter (PB-60); engagement feeds PB-23 scores. | Content team. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

Profile features a single offer (newsletter, tool, or session). Comments are conversations, not lead capture.

## 9. Exclusions & Fatigue Controls

- Never post as the executive without approval.
- No engagement pods or bought engagement.

## 10. Measurement & Attribution Caveats

1. SRA mentions of the executive.
2. Account engagement from TAL on posts.
3. Profile-to-site visits.

## 11. Test Plan

1. Quarterly review: topics that drove TAL engagement and SRA.

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Technical founder | Build-in-public style posts (PB-113). |
| Enterprise | Fewer, deeper posts; amplify to Tier 1. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Ghostwritten posts the executive never read.
2. Generic inspiration content.
3. Judging on likes.

## 14. Next Decision

- Keep pillars that drive TAL engagement.

## 15. YAML Spec

```yaml
playbook_id: PB-54
name: Founder & Executive LinkedIn Content System
status: ESTABLISHED
version: 1.0.0
category: Thought Leadership & Creators
entry_level: Basic
autonomy_tier: L2_DRAFT_ONLY
funnel_stage: Creation
triggers:
- signal: Post outperforms executive's median
  rule: Engagement
  action: Amplify to TAL via Thought Leader Ads
- signal: Recurring comment question
  rule: Any
  action: Next week's topic
- signal: Target-account commenter
  rule: Matched account
  action: Inform AE; no cold DM citing the comment
levels:
  basic: Weekly posts drafted from interviews; executive posts personally.
  advanced: Topic pillars tied to POV; Thought Leader Ads on top posts to TAL; SRA tracking.
  expert: Several executives and experts on coordinated pillars; posts repurposed to video (PB-59) and newsletter (PB-60);
    engagement feeds PB-23 scores.
exclusions:
- Never post as the executive without approval.
- No engagement pods or bought engagement.
measurement:
  primary: SRA mentions of the executive.
```

---

## Related Playbooks & Templates

- [PB-04](./04-linkedin-thought-leader-to-search-and-abx-harvest.md) · [PB-55](./55-employee-advocacy-program.md) · [PB-59](./59-short-form-clip-engine.md) · [PB-53](./53-category-point-of-view-launch.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
