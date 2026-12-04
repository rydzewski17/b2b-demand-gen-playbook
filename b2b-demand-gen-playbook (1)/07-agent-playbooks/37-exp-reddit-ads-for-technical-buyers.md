# `[EXPERIMENTAL]` PB-37: Reddit Ads + Community Listening for Technical Buyers

> **Playbook ID:** `PB-37` | **Lifecycle Status:** `EXPERIMENTAL` (Sandbox 20% Pool): a hypothesis with a bounded test and pre-registered pass/fail rules | **Category:** Video & Paid Social | **Entry Level:** Advanced | **Funnel Stage:** Creation | **Best Fit Motions:** DevTools, IT, Security, Data | **Autonomy Tier:** `L2`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| Reddit offers community, interest, and keyword targeting for ads | **Established (platform-documented)** | Reddit Ads documentation. |
| Technical practitioners discuss tools on Reddit | **Established in practice** | Check your category's subreddits. |
| Reddit ads produce SQOs at an acceptable cost for B2B | **Hypothesis** | Tested here. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Hypothesis

**H1:** For technical ICPs, Reddit ads targeted to relevant communities and keywords, using community-native creative (plain, specific, no hype), produce Stage 2 SQOs at a lower cost than equivalent LinkedIn spend.

**What is uncertain:**
- Whether Redditors tolerate vendor ads in your category.
- Comment-section sentiment risk on ads.
- Attribution: Reddit users often research and buy later through other channels.

## 2. When to Choose PB-37

**Choose it when:**
- Your buyers are engineers, IT, or data practitioners.
- Active subreddits exist for your category.
- You can moderate ad comments.

**Do not choose it when:**
- Non-technical buyers.
- No one to watch and reply to ad comments.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Community list and keyword list.
- [ ] Plain, specific creative with a useful offer (tool, guide, free tier).
- [ ] Comment monitoring owner.
- [ ] SRA field including 'Reddit'.
- [ ] Pre-registered test.

## 4. Architecture

```mermaid
flowchart LR
    S0["Community + keyword
targeting"]
    S1["Community-native creative:
specific, no hype"]
    S2["Useful offer:
tool, guide, free tier"]
    S3["Monitor and answer
ad comments"]
    S4["Judge on SQOs and SRA"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Ad click | Any | Land on offer page with no gate on first value |
| Negative comment thread | Any | Human reply within one business day; pause if escalating |
| SRA mentions Reddit | Any | Credit to test |

## 6. Branch Logic

```mermaid
flowchart TD
    A["Reddit ad impression"] --> Q1{"Clicked?"}
    Q1 -- "No" --> CAP["Cap"]
    Q1 -- "Yes" --> Q2{"Used the offer?"}
    Q2 -- "Yes" --> N["Nurture or trial\nonboarding"]
    Q2 -- "No" --> RT["Retarget elsewhere\nvia site visit"]
    N --> Q3{"Hand-raise later?"}
    Q3 -- "Yes" --> HR["Route per SOP 05"]
    Q3 -- "No" --> KEEP["Keep in nurture"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nSmall community test"]
    L2["Level 2: Advanced\nBudget-matched vs LinkedIn"]
    L3["Level 3: Expert\nStanding channel"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Promoted posts to 2–3 communities with a free resource; comments monitored. | Comment owner; SRA field. | Click and comment patterns are acceptable. |
| **2. Advanced** | Community + keyword targeting; conversion tracking; equal-budget comparison with LinkedIn on the same offer. | Pixel and conversion API where available. | Readout passes. |
| **3. Expert** | Reddit as standing creation channel with community listening feeding content (PB-26). | Graduated test. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

Same as the offer's normal path; Reddit users rarely book directly, so expect hand-raises later through search or direct visits.

## 9. Exclusions & Fatigue Controls

- Communities whose rules or culture reject vendors.
- Customers (if matchable).

## 10. Measurement & Attribution Caveats

1. SQOs per 1,000 dollars versus LinkedIn on the same offer.
2. SRA mentions of Reddit.
3. Comment sentiment as a guardrail.

## 11. Bounded Test

1. Pre-register budget cap, MDE, and 90-day window.
2. Run equal budgets on Reddit and LinkedIn with the same offer.
3. Compare SQOs per dollar plus SRA.

| Result | Decision |
| :--- | :--- |
| Pass: Reddit SQO cost lower by at least MDE, sentiment acceptable | Graduate to ESTABLISHED |
| Fail | Stop paid; keep listening for content ideas |
| Inconclusive | Extend once |

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| DevTools | Offer = free tier or open-source tool. |
| Security | Offer = practical checklist; avoid fear-based copy. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Polished corporate creative.
2. Ignoring comment threads.
3. Judging on clicks.

## 14. Next Decision

- Graduate, stop, or extend once.

## 15. YAML Spec

```yaml
playbook_id: PB-37
name: Reddit Ads + Community Listening for Technical Buyers
status: EXPERIMENTAL
version: 1.0.0
category: Video & Paid Social
entry_level: Advanced
autonomy_tier: L2_DRAFT_ONLY
funnel_stage: Creation
triggers:
- signal: Ad click
  rule: Any
  action: Land on offer page with no gate on first value
- signal: Negative comment thread
  rule: Any
  action: Human reply within one business day; pause if escalating
- signal: SRA mentions Reddit
  rule: Any
  action: Credit to test
levels:
  basic: Promoted posts to 2–3 communities with a free resource; comments monitored.
  advanced: Community + keyword targeting; conversion tracking; equal-budget comparison with LinkedIn on the same offer.
  expert: Reddit as standing creation channel with community listening feeding content (PB-26).
exclusions:
- Communities whose rules or culture reject vendors.
- Customers (if matchable).
measurement:
  primary: SQOs per 1,000 dollars versus LinkedIn on the same offer.
budget_pool: SANDBOX_20_PCT
test:
  mde: null
  budget_cap_usd: null
  note: REQUIRED before launch
```

---

## Related Playbooks & Templates

- [PB-26](./26-rented-community-expert-participation.md) · [PB-20](./20-exp-linkedin-video-quartile-waterfall.md) · [PB-48](./48-developer-docs-as-acquisition.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
