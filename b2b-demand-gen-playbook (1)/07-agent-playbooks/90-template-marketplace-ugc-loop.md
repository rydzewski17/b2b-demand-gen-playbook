# `[ESTABLISHED]` PB-90: Template Marketplace & User-Generated Content Loop

> **Playbook ID:** `PB-90` | **Lifecycle Status:** `ESTABLISHED`: the mechanics are documented by platforms or are standard practice. Every threshold is a planning default until your own data replaces it (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)) | **Category:** Product-Led & Conversion | **Entry Level:** Expert | **Funnel Stage:** Creation → activation | **Best Fit Motions:** PLG | **Autonomy Tier:** `L3`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| User-generated template galleries drive acquisition for some products | **Established in practice** | Common in no-code and productivity tools. |
| Quality control matters for search and brand | **Known requirement** | Moderation. |
| Loop strength | **Unknown until measured** | Template-sourced signups. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Thesis

Your users solve problems you never thought of. A gallery where they publish templates turns that into content that ranks, gets shared, and onboards new users with a working starting point. PB-90 builds the publishing flow, moderation, and attribution.

## 2. When to Choose PB-90

**Choose it when:**
- Users build reusable things in your product.
- Moderation capacity.

**Do not choose it when:**
- Outputs are private by nature.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Publish flow.
- [ ] Moderation rules.
- [ ] Gallery with SEO.
- [ ] Copy-to-account flow.

## 4. Architecture

```mermaid
flowchart LR
    S0["User builds template"]
    S1["Publishes to gallery"]
    S2["Moderation"]
    S3["Gallery page ranks
and gets shared"]
    S4["New user copies
template"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Template published | Any | Moderation queue |
| Template copied by new user | Any | Credit creator; onboarding |

## 6. Branch Logic

```mermaid
flowchart TD
    T["Template submitted"] --> Q1{"Passes moderation?"}
    Q1 -- "No" --> R["Reject with reason"]
    Q1 -- "Yes" --> P["Publish"]
    P --> Q2{"Copied by new users?"}
    Q2 -- "Yes" --> F["Feature creator"]
    Q2 -- "No" --> K["Keep"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nHouse templates"]
    L2["Level 2: Advanced\nBuild publishing"]
    L3["Level 3: Expert\nPublic gallery"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Not applicable at Basic; start with PB-46 house templates. | n/a | House templates show demand. |
| **2. Advanced** | Not applicable without product publishing. | n/a | Publish feature built. |
| **3. Expert** | Public gallery, moderation, creator recognition, SEO. | Product + moderation. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

Signup via copy; PQL path.

## 9. Exclusions & Fatigue Controls

- Templates containing personal or customer data.

## 10. Measurement & Attribution Caveats

1. Templates published, copies, template-sourced signups.

## 11. Test Plan

1. Track loop monthly.

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| B2B enterprise | Private template sharing within orgs. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. No moderation.
2. Thin templates.

## 14. Next Decision

- Promote top creators.

## 15. YAML Spec

```yaml
playbook_id: PB-90
name: Template Marketplace & User-Generated Content Loop
status: ESTABLISHED
version: 1.0.0
category: Product-Led & Conversion
entry_level: Expert
autonomy_tier: L3_SUPERVISED_CLOSED_LOOP
funnel_stage: Creation → activation
triggers:
- signal: Template published
  rule: Any
  action: Moderation queue
- signal: Template copied by new user
  rule: Any
  action: Credit creator; onboarding
levels:
  basic: Not applicable at Basic; start with PB-46 house templates.
  advanced: Not applicable without product publishing.
  expert: Public gallery, moderation, creator recognition, SEO.
exclusions:
- Templates containing personal or customer data.
measurement:
  primary: Templates published, copies, template-sourced signups.
```

---

## Related Playbooks & Templates

- [PB-46](./46-template-and-resource-library-engine.md) · [PB-85](./85-invite-and-collaboration-viral-loop.md) · [PB-43](./43-programmatic-seo-integrations-and-use-cases.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
