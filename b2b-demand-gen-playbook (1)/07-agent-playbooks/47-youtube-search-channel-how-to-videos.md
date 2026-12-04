# `[ESTABLISHED]` PB-47: YouTube Search Channel: How-To Videos That Rank

> **Playbook ID:** `PB-47` | **Lifecycle Status:** `ESTABLISHED`: the mechanics are documented by platforms or are standard practice. Every threshold is a planning default until your own data replaces it (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)) | **Category:** Content, SEO & AI Search | **Entry Level:** Basic | **Funnel Stage:** Creation → capture | **Best Fit Motions:** All, especially technical and PLG | **Autonomy Tier:** `L2`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| YouTube is a search engine for how-to queries | **Established in practice** | See [Methodology 09](../03-core-methodologies/09-high-traffic-b2b-acquisition-engines.md). |
| Organic video viewers can be used for remarketing lists (subject to platform rules) | **Platform-documented** | Google Ads YouTube user lists. |
| Pipeline effect | **Unknown until measured** | SRA and viewer-to-site tracking. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Thesis

Buyers search YouTube for 'how to do X' long before they search for vendors. A channel that answers those questions well builds a compounding asset: views keep accruing, viewers become remarketing audiences, and the channel feeds paid plays like PB-01. PB-47 runs a steady publishing cadence driven by search demand, not by product announcements.

## 2. When to Choose PB-47

**Choose it when:**
- Your category has how-to search demand.
- You have people who can explain on camera or screen-record clearly.
- Patience for a slow-compounding channel.

**Do not choose it when:**
- You need results within a quarter.
- No one can produce consistently.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Keyword and question list for YouTube.
- [ ] Production cadence (e.g., weekly).
- [ ] Channel linked to Google Ads for remarketing.
- [ ] SRA field.

## 4. Architecture

```mermaid
flowchart LR
    S0["How-to questions
with search demand"]
    S1["Clear screen-recorded
answers"]
    S2["Chapters, titles,
thumbnails for search"]
    S3["Viewers into remarketing
lists"]
    S4["PB-01 and PB-33
use those lists"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Video gains views | Any | Viewers added to remarketing list |
| Video ranks, low retention | Retention curve drop | Re-edit opening |
| Recurring comment question | 3+ times | New video |

## 6. Branch Logic

```mermaid
flowchart TD
    V["Organic viewer"] --> Q1{"Watched most\nof video?"}
    Q1 -- "No" --> X["No action"]
    Q1 -- "Yes" --> Q2{"Clicked to site?"}
    Q2 -- "Yes" --> S["Site retargeting PB-33"]
    Q2 -- "No" --> P["Paid video sequence\nPB-01 Stage 2"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nWeekly how-to"]
    L2["Level 2: Advanced\nPlaylists + remarketing"]
    L3["Level 3: Expert\nMedia property"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Weekly how-to video answering search questions; channel linked to Google Ads. | Presenter; editing. | Videos rank and accrue views. |
| **2. Advanced** | Playlists by job; remarketing lists feeding PB-01/PB-33; retention-driven editing. | Analytics review; paid integration. | Organic viewers convert in remarketing. |
| **3. Expert** | Channel as a media property: series, guests, Shorts clips (PB-59), and AI-answer visibility for video results. | Dedicated producer. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

Video descriptions and end screens point to a mid-step asset; paid remarketing does the rest.

## 9. Exclusions & Fatigue Controls

- Avoid product-only videos as the core of the channel.

## 10. Measurement & Attribution Caveats

1. Views, watch time, and subscribers as inputs.
2. Remarketing conversions from organic viewers.
3. SRA mentions of YouTube.

## 11. Test Plan

1. After 20 videos, compare which topics drive remarketing conversions and SRA.

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Technical | Screen recordings and code. |
| Executive | Short explainers and interviews. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Publishing product announcements only.
2. Inconsistent cadence.
3. No link to remarketing.

## 14. Next Decision

- Double down on topics with remarketing conversions.

## 15. YAML Spec

```yaml
playbook_id: PB-47
name: 'YouTube Search Channel: How-To Videos That Rank'
status: ESTABLISHED
version: 1.0.0
category: Content, SEO & AI Search
entry_level: Basic
autonomy_tier: L2_DRAFT_ONLY
funnel_stage: Creation → capture
triggers:
- signal: Video gains views
  rule: Any
  action: Viewers added to remarketing list
- signal: Video ranks, low retention
  rule: Retention curve drop
  action: Re-edit opening
- signal: Recurring comment question
  rule: 3+ times
  action: New video
levels:
  basic: Weekly how-to video answering search questions; channel linked to Google Ads.
  advanced: Playlists by job; remarketing lists feeding PB-01/PB-33; retention-driven editing.
  expert: 'Channel as a media property: series, guests, Shorts clips (PB-59), and AI-answer visibility for video results.'
exclusions:
- Avoid product-only videos as the core of the channel.
measurement:
  primary: Views, watch time, and subscribers as inputs.
```

---

## Related Playbooks & Templates

- [PB-01](./01-youtube-video-waterfall-to-handraiser.md) · [PB-59](./59-short-form-clip-engine.md) · [PB-33](./33-cross-channel-retargeting-recency-ladder.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
