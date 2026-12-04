# `[ESTABLISHED]` PB-49: Interactive Demo Gallery (Self-Serve Product Tours)

> **Playbook ID:** `PB-49` | **Lifecycle Status:** `ESTABLISHED`: the mechanics are documented by platforms or are standard practice. Every threshold is a planning default until your own data replaces it (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)) | **Category:** Content, SEO & AI Search | **Entry Level:** Basic | **Funnel Stage:** Consideration | **Best Fit Motions:** SMB, Mid-Market, PLG | **Autonomy Tier:** `L3`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| Interactive product tour tools let buyers click through a product without login | **Established in practice** | Several vendors offer this; see [Methodology 06](../03-core-methodologies/06-cro-and-conversion-architecture.md). |
| Buyers prefer to self-educate before sales contact | **Established in practice** | Broad B2B buying behavior. |
| Tour engagement predicts SQOs | **Unknown until measured** | Track tour completion to SQO. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Thesis

Many buyers want to see the product before giving their details to sales. A gallery of short tours, one per use case or role, lets them. Tour completion is also a useful signal: someone who completes the 'finance approval workflow' tour has told you their use case. PB-49 builds the gallery and routes tour engagement into retargeting and sales context.

## 2. When to Choose PB-49

**Choose it when:**
- Product can be shown in a 2–5 minute click-through.
- Multiple use cases or roles.
- Tour analytics available.

**Do not choose it when:**
- Product value is invisible in screens (e.g., infrastructure without UI).
- Tours would show unreleased features.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Tour tool.
- [ ] Use cases and roles list.
- [ ] Tour per use case with approved data (no real customer data).
- [ ] Tour events to CRM/MAP.

## 4. Architecture

```mermaid
flowchart LR
    S0["Use case and role list"]
    S1["One short tour each"]
    S2["Ungated gallery page"]
    S3["Completion signals
to CRM and ads"]
    S4["Use-case-matched
follow-up"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Tour completed | Any | Retarget with matching case study; show booking option |
| Tour abandoned at a step | Analytics | Improve that step |
| Known contact completes 2+ tours | Tier 1–2 | SDR context, not 'you watched our tour' |

## 6. Branch Logic

```mermaid
flowchart TD
    T["Tour viewer"] --> Q1{"Completed tour?"}
    Q1 -- "No" --> I["Improve drop-off step"]
    Q1 -- "Yes" --> Q2{"Known contact?"}
    Q2 -- "No" --> R["Retarget with\nuse-case proof"]
    Q2 -- "Yes" --> Q3{"Tier 1 or 2?"}
    Q3 -- "Yes" --> S["SDR follow-up on\nuse case, not tour"]
    Q3 -- "No" --> N["Use-case nurture"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\n3-5 tours"]
    L2["Level 2: Advanced\nRole tours + CRM events"]
    L3["Level 3: Expert\nPersonalized tours"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | 3–5 tours for top use cases on one gallery page. | Tour tool. | Tours get completions. |
| **2. Advanced** | Tour per role and use case; completion events to CRM; retargeting by use case. | Integrations. | Completion predicts SQOs. |
| **3. Expert** | Personalized tours by industry and account (PB-74); tour data in account scores. | Personalization; account scoring. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

The end of each tour offers a live walkthrough of that use case with the buyer's own data.

## 9. Exclusions & Fatigue Controls

- No real customer data in tours.
- Never mention tour behavior in outreach.

## 10. Measurement & Attribution Caveats

1. Completion rate per tour.
2. SQOs among completers vs non-completers (selection bias: completers are self-selected).
3. Use-case mix of completions.

## 11. Test Plan

1. Track 90-day SQO rate by tour; refresh weak tours.

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Enterprise | Tours shared by AEs inside deals (PB-24). |
| PLG | Tours as alternative to signup for evaluators. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Gating tours.
2. Tours that are just feature lists.
3. Creepy outreach.

## 14. Next Decision

- Refresh or retire tours by completion and SQO.

## 15. YAML Spec

```yaml
playbook_id: PB-49
name: Interactive Demo Gallery (Self-Serve Product Tours)
status: ESTABLISHED
version: 1.0.0
category: Content, SEO & AI Search
entry_level: Basic
autonomy_tier: L3_SUPERVISED_CLOSED_LOOP
funnel_stage: Consideration
triggers:
- signal: Tour completed
  rule: Any
  action: Retarget with matching case study; show booking option
- signal: Tour abandoned at a step
  rule: Analytics
  action: Improve that step
- signal: Known contact completes 2+ tours
  rule: Tier 1–2
  action: SDR context, not 'you watched our tour'
levels:
  basic: 3–5 tours for top use cases on one gallery page.
  advanced: Tour per role and use case; completion events to CRM; retargeting by use case.
  expert: Personalized tours by industry and account (PB-74); tour data in account scores.
exclusions:
- No real customer data in tours.
- Never mention tour behavior in outreach.
measurement:
  primary: Completion rate per tour.
```

---

## Related Playbooks & Templates

- [PB-12](./12-high-intent-page-abandonment-recovery.md) · [PB-01](./01-youtube-video-waterfall-to-handraiser.md) · [PB-74](./74-account-specific-microsite-hub.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
