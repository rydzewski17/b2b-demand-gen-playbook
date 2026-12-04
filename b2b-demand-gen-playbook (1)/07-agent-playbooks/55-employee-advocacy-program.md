# `[ESTABLISHED]` PB-55: Employee Advocacy Program (Experts, Not Megaphones)

> **Playbook ID:** `PB-55` | **Lifecycle Status:** `ESTABLISHED`: the mechanics are documented by platforms or are standard practice. Every threshold is a planning default until your own data replaces it (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)) | **Category:** Thought Leadership & Creators | **Entry Level:** Basic | **Funnel Stage:** Creation | **Best Fit Motions:** All | **Autonomy Tier:** `L2`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| Employees' networks extend reach beyond company pages | **Established in practice** | Common B2B practice. |
| Forced reposting reduces authenticity | **Known risk** | Voluntary participation works better. |
| Pipeline effect | **Unknown until measured** | Track via SRA and referral traffic. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Thesis

Your engineers, consultants, and CSMs know things buyers want to hear. Advocacy programs fail when they ask everyone to reshare the same corporate post. PB-55 focuses on a few willing experts posting their own insights, with light support and optional shareable content.

## 2. When to Choose PB-55

**Choose it when:**
- Several employees are willing and knowledgeable.
- Policy allows employee posting about work.

**Do not choose it when:**
- Participation would be mandatory.
- No social media policy.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Volunteer list.
- [ ] Social media policy and disclosure guidance.
- [ ] Monthly idea prompts and optional drafts.
- [ ] Tracking links per participant.

## 4. Architecture

```mermaid
flowchart LR
    S0["Volunteer experts"]
    S1["Monthly prompts and
optional drafts"]
    S2["Employees post in
their own words"]
    S3["Best posts amplified
(Thought Leader Ads)"]
    S4["Track referrals and SRA"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Employee post performs well | Above their median | Offer amplification with consent |
| Participant inactive 2 months | Any | Check in, no pressure |

## 6. Branch Logic

```mermaid
flowchart TD
    E["Employee"] --> Q1{"Volunteered?"}
    Q1 -- "No" --> X["No pressure"]
    Q1 -- "Yes" --> Q2{"Has expertise\ntopic?"}
    Q2 -- "Yes" --> P["Own-voice posts\nwith prompts"]
    Q2 -- "No" --> S["Optional shares\nof team content"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nVolunteers + prompts"]
    L2["Level 2: Advanced\nTraining + amplification"]
    L3["Level 3: Expert\nExpert network for ABM"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | 5–10 volunteers, monthly prompts, own-voice posts. | Policy; coordinator. | Volunteers post consistently. |
| **2. Advanced** | Training, amplification of top posts, per-person tracking links. | Ads budget. | Referral traffic measurable. |
| **3. Expert** | Expert network by topic aligned to account plans; posts targeted to Tier 1 accounts' buying committees. | PB-23 integration. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

Employees share offers only when relevant; conversations that start in comments move to the right owner.

## 9. Exclusions & Fatigue Controls

- No mandatory reposting.
- No undisclosed promotional posts.

## 10. Measurement & Attribution Caveats

1. Referral traffic and SRA mentions by participant.
2. Participation retention.

## 11. Test Plan

1. Quarterly review of participation and referrals.

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Regulated | Pre-approval for some topics. |
| Small team | Founders + 2–3 experts. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Forced reposting.
2. Identical posts from many employees.

## 14. Next Decision

- Grow the volunteer group if referrals rise.

## 15. YAML Spec

```yaml
playbook_id: PB-55
name: Employee Advocacy Program (Experts, Not Megaphones)
status: ESTABLISHED
version: 1.0.0
category: Thought Leadership & Creators
entry_level: Basic
autonomy_tier: L2_DRAFT_ONLY
funnel_stage: Creation
triggers:
- signal: Employee post performs well
  rule: Above their median
  action: Offer amplification with consent
- signal: Participant inactive 2 months
  rule: Any
  action: Check in, no pressure
levels:
  basic: 5–10 volunteers, monthly prompts, own-voice posts.
  advanced: Training, amplification of top posts, per-person tracking links.
  expert: Expert network by topic aligned to account plans; posts targeted to Tier 1 accounts' buying committees.
exclusions:
- No mandatory reposting.
- No undisclosed promotional posts.
measurement:
  primary: Referral traffic and SRA mentions by participant.
```

---

## Related Playbooks & Templates

- [PB-54](./54-founder-and-executive-linkedin-content-system.md) · [PB-04](./04-linkedin-thought-leader-to-search-and-abx-harvest.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
