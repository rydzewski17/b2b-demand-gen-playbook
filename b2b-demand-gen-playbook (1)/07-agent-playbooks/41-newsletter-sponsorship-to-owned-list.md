# `[ESTABLISHED]` PB-41: Niche Newsletter Sponsorship → Owned-List Capture

> **Playbook ID:** `PB-41` | **Lifecycle Status:** `ESTABLISHED`: the mechanics are documented by platforms or are standard practice. Every threshold is a planning default until your own data replaces it (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)) | **Category:** Video & Paid Social | **Entry Level:** Basic | **Funnel Stage:** Creation | **Best Fit Motions:** All | **Autonomy Tier:** `L2`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| Newsletter sponsorships are a standard media buy | **Established in practice** | See [Methodology 09](../03-core-methodologies/09-high-traffic-b2b-acquisition-engines.md). |
| Subscriber conversion from sponsorship | **Varies by newsletter** | Test per placement. |
| Pipeline effect | **Unknown until measured** | SRA and list-to-SQO tracking. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Thesis

Niche newsletters rent you the trust their editor built. The best use of that trust is not a demo request but a **subscription to your own useful asset**, so the relationship continues after the placement. PB-41 sponsors placements with a subscribe-worthy offer and tracks those subscribers through to pipeline.

## 2. When to Choose PB-41

**Choose it when:**
- Niche newsletters exist for your ICP.
- You have an owned newsletter or resource worth subscribing to (PB-60).
- Email nurture is in place.

**Do not choose it when:**
- No owned list or nurture.
- Only broad newsletters available.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Placement shortlist with audience evidence.
- [ ] Subscribe-worthy offer.
- [ ] UTM and landing page per placement.
- [ ] Subscriber-to-SQO tracking.

## 4. Architecture

```mermaid
flowchart LR
    S0["Niche newsletter
placement"]
    S1["Offer: subscribe to
your useful asset"]
    S2["Placement-specific
landing page"]
    S3["Owned nurture"]
    S4["Track subscribers
to SQOs"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Placement click | Any | Placement-specific page |
| New subscriber | Any | Welcome sequence |
| Subscriber high-intent action | Pricing/demo | Route per SOP 05 |

## 6. Branch Logic

```mermaid
flowchart TD
    P["Placement runs"] --> Q1{"Subscribers gained?"}
    Q1 -- "Few" --> X["Change offer once,\nthen drop"]
    Q1 -- "Many" --> Q2{"Subscribers reach\nSQO within 120 days?"}
    Q2 -- "Yes" --> R["Renew and scale"]
    Q2 -- "No" --> K["Keep as list-building\nat lower price"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nOne placement"]
    L2["Level 2: Advanced\nPortfolio + cohorts"]
    L3["Level 3: Expert\nStanding portfolio"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | One placement with a subscribe offer and UTM. | Owned newsletter or resource. | Subscriber cost is measurable. |
| **2. Advanced** | 3–5 placements; subscriber cohorts tracked to SQO; offer variants tested. | Cohort tracking. | Winners identified by SQO per dollar. |
| **3. Expert** | Standing sponsorship portfolio; cross-promotion swaps with editors; newsletter audience data informs content. | Partnerships. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

Subscribers are not hand-raisers. They become hand-raisers through later high-intent actions.

## 9. Exclusions & Fatigue Controls

- Newsletters with unverifiable audience data.

## 10. Measurement & Attribution Caveats

1. Cost per subscriber and SQOs per subscriber cohort at 120 days.
2. SRA mentions.

## 11. Test Plan

1. Per-placement cohort tracking; renew winners.

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| No owned newsletter | Offer a useful tool or template instead. |
| Enterprise | Executive briefings as the offer. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Asking for a demo in a newsletter placement.
2. No cohort tracking.

## 14. Next Decision

- Renew, change offer, or drop.

## 15. YAML Spec

```yaml
playbook_id: PB-41
name: Niche Newsletter Sponsorship → Owned-List Capture
status: ESTABLISHED
version: 1.0.0
category: Video & Paid Social
entry_level: Basic
autonomy_tier: L2_DRAFT_ONLY
funnel_stage: Creation
triggers:
- signal: Placement click
  rule: Any
  action: Placement-specific page
- signal: New subscriber
  rule: Any
  action: Welcome sequence
- signal: Subscriber high-intent action
  rule: Pricing/demo
  action: Route per SOP 05
levels:
  basic: One placement with a subscribe offer and UTM.
  advanced: 3–5 placements; subscriber cohorts tracked to SQO; offer variants tested.
  expert: Standing sponsorship portfolio; cross-promotion swaps with editors; newsletter audience data informs content.
exclusions:
- Newsletters with unverifiable audience data.
measurement:
  primary: Cost per subscriber and SQOs per subscriber cohort at 120 days.
```

---

## Related Playbooks & Templates

- [PB-60](./60-owned-newsletter-as-media-asset.md) · [PB-40](./40-podcast-host-read-ads-with-vanity-url.md) · [PB-101](./101-self-reported-attribution-rollout.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
