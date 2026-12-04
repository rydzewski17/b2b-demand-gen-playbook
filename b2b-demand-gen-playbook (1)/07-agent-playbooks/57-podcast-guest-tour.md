# `[ESTABLISHED]` PB-57: Podcast Guest Tour

> **Playbook ID:** `PB-57` | **Lifecycle Status:** `ESTABLISHED`: the mechanics are documented by platforms or are standard practice. Every threshold is a planning default until your own data replaces it (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)) | **Category:** Thought Leadership & Creators | **Entry Level:** Basic | **Funnel Stage:** Creation | **Best Fit Motions:** All | **Autonomy Tier:** `L2`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| Guest appearances reach trusted niche audiences at low cost | **Established in practice** | See [Methodology 01](../03-core-methodologies/01-dark-social-and-zero-click.md). |
| Attribution is mostly SRA-based | **Known limitation** | Use show-specific resources. |
| Pipeline effect | **Unknown until measured** | SRA. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Thesis

Being a guest borrows the host's trust for free. A guest tour of 10–20 niche shows over a quarter, each with the same core story told through different questions, builds recognition with the ICP. Each appearance gets a show-specific resource link to capture intent.

## 2. When to Choose PB-57

**Choose it when:**
- Executive or expert with a clear story.
- Niche shows exist.
- SRA live.

**Do not choose it when:**
- Speaker cannot tell specific, useful stories.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Show list with audience fit.
- [ ] Pitch template and one-sheet.
- [ ] Core story and 3 talk tracks.
- [ ] Show-specific resource page.

## 4. Architecture

```mermaid
flowchart LR
    S0["Show list by
audience fit"]
    S1["Pitch with 3
talk tracks"]
    S2["Record: specific stories,
no pitch"]
    S3["Show-specific resource link"]
    S4["Clip for social (PB-59)
and track SRA"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Episode released | Any | Clip and share; resource page live |
| SRA mentions show | Any | Prioritize similar shows |

## 6. Branch Logic

```mermaid
flowchart TD
    S["Candidate show"] --> Q1{"Audience matches ICP?"}
    Q1 -- "No" --> X["Skip"]
    Q1 -- "Yes" --> P["Pitch"]
    P --> Q2{"Booked?"}
    Q2 -- "Yes" --> R["Record + resource link"]
    Q2 -- "No" --> F["One follow-up, then move on"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\n5 shows"]
    L2["Level 2: Advanced\nFull tour + clips"]
    L3["Level 3: Expert\nRecurring slots"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | 5 shows per quarter with one resource page. | Speaker; pitch list. | SRA mentions appear. |
| **2. Advanced** | 15–20 shows; clips repurposed; show-specific pages. | Booking support. | Winners identified by SRA. |
| **3. Expert** | Recurring guest slots, co-hosted series, and host relationships for sponsorship (PB-40). | Relationships. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

Show-specific resource with an optional session offer.

## 9. Exclusions & Fatigue Controls

- Shows without real audiences.

## 10. Measurement & Attribution Caveats

1. SRA mentions per show.
2. Resource page visits.

## 11. Test Plan

1. Quarterly review by SRA.

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Enterprise | Executive shows only. |
| DevTools | Technical podcasts and live streams. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Pitching the product on air.
2. No resource link.

## 14. Next Decision

- Repeat shows with SRA mentions.

## 15. YAML Spec

```yaml
playbook_id: PB-57
name: Podcast Guest Tour
status: ESTABLISHED
version: 1.0.0
category: Thought Leadership & Creators
entry_level: Basic
autonomy_tier: L2_DRAFT_ONLY
funnel_stage: Creation
triggers:
- signal: Episode released
  rule: Any
  action: Clip and share; resource page live
- signal: SRA mentions show
  rule: Any
  action: Prioritize similar shows
levels:
  basic: 5 shows per quarter with one resource page.
  advanced: 15–20 shows; clips repurposed; show-specific pages.
  expert: Recurring guest slots, co-hosted series, and host relationships for sponsorship (PB-40).
exclusions:
- Shows without real audiences.
measurement:
  primary: SRA mentions per show.
```

---

## Related Playbooks & Templates

- [PB-40](./40-podcast-host-read-ads-with-vanity-url.md) · [PB-58](./58-prospect-as-guest-abm-podcast.md) · [PB-59](./59-short-form-clip-engine.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
