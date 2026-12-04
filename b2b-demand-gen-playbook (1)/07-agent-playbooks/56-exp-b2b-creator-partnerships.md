# `[EXPERIMENTAL]` PB-56: B2B Creator Partnerships (LinkedIn, YouTube, Newsletter Creators)

> **Playbook ID:** `PB-56` | **Lifecycle Status:** `EXPERIMENTAL` (Sandbox 20% Pool): a hypothesis with a bounded test and pre-registered pass/fail rules | **Category:** Thought Leadership & Creators | **Entry Level:** Advanced | **Funnel Stage:** Creation | **Best Fit Motions:** SMB, Mid-Market, PLG | **Autonomy Tier:** `L2`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| Independent creators with B2B audiences sell sponsored content | **Established in practice, maturing** | Pricing and quality vary. |
| Sponsored content must be disclosed | **Legal and platform requirement** | Follow advertising disclosure rules in each market and platform. |
| Creator content produces SQOs at a lower cost than paid social | **Hypothesis** | Tested here. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Hypothesis

**H1:** Disclosed sponsored content from 3–5 creators the ICP trusts produces more SQOs per dollar than the same budget in paid social, measured by vanity links, codes, and SRA over 120 days.

**What is uncertain:**
- Creator audience fit (followers are not buyers).
- Measurement through dark social.
- Brand risk from creator opinions.

## 2. When to Choose PB-56

**Choose it when:**
- Creators exist with ICP-relevant audiences.
- SRA field and vanity links in place.
- A useful offer exists.

**Do not choose it when:**
- Creator audiences cannot be verified.
- Disclosure would be skipped.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Creator shortlist with audience evidence (ask for audience breakdown).
- [ ] Brief with approved claims; creative freedom on format.
- [ ] Disclosure requirements.
- [ ] Vanity link and code per creator.
- [ ] Pre-registered test.

## 4. Architecture

```mermaid
flowchart LR
    S0["Creator shortlist with
audience evidence"]
    S1["Brief: claims + freedom
of voice"]
    S2["Disclosed creator posts
or videos"]
    S3["Vanity links, codes, SRA"]
    S4["Compare SQOs per dollar
vs paid social"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Creator post live | Any | Track vanity link and code |
| SRA mentions creator | Any | Credit |
| Negative brand incident | Any | Pause partnership |

## 6. Branch Logic

```mermaid
flowchart TD
    C["Creator partnership"] --> Q1{"Audience evidence\nmatches ICP?"}
    Q1 -- "No" --> X["Do not book"]
    Q1 -- "Yes" --> R["Run disclosed content"]
    R --> Q2{"SRA or code usage\nwithin 120 days?"}
    Q2 -- "Yes" --> K["Renew"]
    Q2 -- "No" --> D["Drop"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nOne creator"]
    L2["Level 2: Advanced\nPortfolio vs paid social"]
    L3["Level 3: Expert\nCreator program"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | One creator, one disclosed post, vanity link. | Disclosure; SRA. | Measurement works. |
| **2. Advanced** | 3–5 creators vs equal paid-social budget, pre-registered. | Budget; tracking. | Readout passes. |
| **3. Expert** | Long-term creator program with co-created series and events. | Graduated test. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

Creator-specific landing page with one offer.

## 9. Exclusions & Fatigue Controls

- Undisclosed sponsorships.
- Creators whose content conflicts with brand values.

## 10. Measurement & Attribution Caveats

1. SQOs per dollar from vanity links, codes, and SRA vs paid social.
2. Audience fit evidence.

## 11. Bounded Test

1. Pre-register MDE, budget cap, 120-day window.
2. Equal budget comparison with paid social.
3. Read SQOs per dollar.

| Result | Decision |
| :--- | :--- |
| Pass | Graduate to ESTABLISHED |
| Fail | Stop paid creators; keep organic relationships |
| Inconclusive | Extend once with new creators |

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Enterprise | Analyst-like creators, newsletters. |
| PLG | Tutorial creators on YouTube. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Booking on follower counts.
2. No disclosure.
3. Scripted ads in creator's voice.

## 14. Next Decision

- Graduate, stop, or extend once.

## 15. YAML Spec

```yaml
playbook_id: PB-56
name: B2B Creator Partnerships (LinkedIn, YouTube, Newsletter Creators)
status: EXPERIMENTAL
version: 1.0.0
category: Thought Leadership & Creators
entry_level: Advanced
autonomy_tier: L2_DRAFT_ONLY
funnel_stage: Creation
triggers:
- signal: Creator post live
  rule: Any
  action: Track vanity link and code
- signal: SRA mentions creator
  rule: Any
  action: Credit
- signal: Negative brand incident
  rule: Any
  action: Pause partnership
levels:
  basic: One creator, one disclosed post, vanity link.
  advanced: 3–5 creators vs equal paid-social budget, pre-registered.
  expert: Long-term creator program with co-created series and events.
exclusions:
- Undisclosed sponsorships.
- Creators whose content conflicts with brand values.
measurement:
  primary: SQOs per dollar from vanity links, codes, and SRA vs paid social.
budget_pool: SANDBOX_20_PCT
test:
  mde: null
  budget_cap_usd: null
  note: REQUIRED before launch
```

---

## Related Playbooks & Templates

- [PB-40](./40-podcast-host-read-ads-with-vanity-url.md) · [PB-41](./41-newsletter-sponsorship-to-owned-list.md) · [PB-57](./57-podcast-guest-tour.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
