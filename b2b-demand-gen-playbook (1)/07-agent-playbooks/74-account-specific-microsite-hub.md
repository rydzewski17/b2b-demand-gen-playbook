# `[ESTABLISHED]` PB-74: Account-Specific Microsite / Personalized Content Hub

> **Playbook ID:** `PB-74` | **Lifecycle Status:** `ESTABLISHED`: the mechanics are documented by platforms or are standard practice. Every threshold is a planning default until your own data replaces it (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)) | **Category:** ABM & Enterprise | **Entry Level:** Advanced | **Funnel Stage:** Consideration → opportunity | **Best Fit Motions:** Enterprise, Mid-Market Tier 1 | **Autonomy Tier:** `L2`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| Personalized hubs are a common ABM tactic | **Established in practice** | Several platforms support them. |
| Effort per account limits scale | **Known constraint** | Use for Tier 1 or templated for Tier 2. |
| Effect on progression | **Unknown until measured** | Matched accounts. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Thesis

A champion who has to forward ten links loses half the committee on the way. A single page for their account (industry proof, role one-pagers, a relevant tour, a clear next step) gives them one thing to share. PB-74 builds it for Tier 1 accounts and tracks which roles visit.

## 2. When to Choose PB-74

**Choose it when:**
- Tier 1 accounts with active champions.
- Content kit exists (PB-73).

**Do not choose it when:**
- No champion to share it.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Hub template.
- [ ] Account-specific content selection.
- [ ] Access approach (unlisted link or personalized page).
- [ ] Analytics by visitor role where consented.

## 4. Architecture

```mermaid
flowchart LR
    S0["Tier 1 account with
champion"]
    S1["Hub: industry proof, role
assets, tour, next step"]
    S2["Champion shares
internally"]
    S3["Track visits by role
where consented"]
    S4["AE uses engagement
in PB-24"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| New visitor role | Hub analytics | Inform AE; consider role asset |
| No visits 14 days | Any | AE checks with champion |

## 6. Branch Logic

```mermaid
flowchart TD
    H["Account hub live"] --> Q1{"Champion shared?"}
    Q1 -- "No" --> A["AE asks champion\nwhat's missing"]
    Q1 -- "Yes" --> Q2{"Multiple roles visiting?"}
    Q2 -- "Yes" --> P["Proceed with PB-24"]
    Q2 -- "No" --> R["Add role assets"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nUnlisted page"]
    L2["Level 2: Advanced\nTemplated hubs"]
    L3["Level 3: Expert\nDynamic hubs + MAP"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Unlisted page per Tier 1 open deal with curated links. | CMS. | Champions use it. |
| **2. Advanced** | Templated hubs for Tier 1–2 with role assets and analytics. | Hub platform. | Hub use correlates with progression. |
| **3. Expert** | Dynamic hubs assembled from account data and stage; mutual action plan embedded (PB-76). | Personalization; MAP. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

Next-step CTA on the hub: working session or mutual plan review.

## 9. Exclusions & Fatigue Controls

- No confidential customer data on hubs.
- Do not track individuals without notice.

## 10. Measurement & Attribution Caveats

1. Roles visiting per hub; progression vs matched accounts.

## 11. Test Plan

1. Compare hub accounts vs matched non-hub accounts.

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Mid-market | Templated industry hubs instead of per-account. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Hubs nobody shares.
2. Overly personalized pages that feel creepy.

## 14. Next Decision

- Scale templates if progression improves.

## 15. YAML Spec

```yaml
playbook_id: PB-74
name: Account-Specific Microsite / Personalized Content Hub
status: ESTABLISHED
version: 1.0.0
category: ABM & Enterprise
entry_level: Advanced
autonomy_tier: L2_DRAFT_ONLY
funnel_stage: Consideration → opportunity
triggers:
- signal: New visitor role
  rule: Hub analytics
  action: Inform AE; consider role asset
- signal: No visits 14 days
  rule: Any
  action: AE checks with champion
levels:
  basic: Unlisted page per Tier 1 open deal with curated links.
  advanced: Templated hubs for Tier 1–2 with role assets and analytics.
  expert: Dynamic hubs assembled from account data and stage; mutual action plan embedded (PB-76).
exclusions:
- No confidential customer data on hubs.
- Do not track individuals without notice.
measurement:
  primary: Roles visiting per hub; progression vs matched accounts.
```

---

## Related Playbooks & Templates

- [PB-73](./73-buying-committee-mapping-and-role-content-kit.md) · [PB-24](./24-in-pipeline-deal-acceleration-and-multithreading.md) · [PB-76](./76-mutual-action-plan-and-digital-sales-room.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
