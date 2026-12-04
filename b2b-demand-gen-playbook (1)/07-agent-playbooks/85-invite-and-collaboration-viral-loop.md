# `[ESTABLISHED]` PB-85: Invite & Collaboration Viral Loop

> **Playbook ID:** `PB-85` | **Lifecycle Status:** `ESTABLISHED`: the mechanics are documented by platforms or are standard practice. Every threshold is a planning default until your own data replaces it (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)) | **Category:** Product-Led & Conversion | **Entry Level:** Advanced | **Funnel Stage:** Activation → expansion | **Best Fit Motions:** PLG | **Autonomy Tier:** `L3`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| Collaborative products grow through invites | **Established in practice** | See [Analytics 04](../04-measurement-and-analytics/04-experimentation-and-growth-loops.md). |
| Forced invites damage trust | **Known risk** | Make invites useful. |
| Loop strength | **Unknown until measured** | Measure invite rate and acceptance. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Thesis

When sharing a document, dashboard, or project is the natural way to get value, every active user recruits others. PB-85 identifies the moments where sharing helps the user, makes inviting easy at those moments, and gives invitees a great first experience.

## 2. When to Choose PB-85

**Choose it when:**
- Collaborative product.
- Analytics on invites.

**Do not choose it when:**
- Single-player product.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Share moments.
- [ ] Invite flow.
- [ ] Invitee onboarding.
- [ ] Loop metrics.

## 4. Architecture

```mermaid
flowchart LR
    S0["Value moment where
sharing helps"]
    S1["Easy invite"]
    S2["Invitee first experience"]
    S3["Invitee becomes active"]
    S4["Loop metrics"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Share moment reached | Any | Show invite option |
| Invite accepted | Any | Invitee onboarding |
| Workspace grows past threshold | PQA | PB-17 PQA path |

## 6. Branch Logic

```mermaid
flowchart TD
    U["Active user"] --> Q1{"At share moment?"}
    Q1 -- "No" --> X["No prompt"]
    Q1 -- "Yes" --> I["Invite option"]
    I --> Q2{"Accepted?"}
    Q2 -- "Yes" --> O["Invitee onboarding"]
    Q2 -- "No" --> R["Reminder once"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nNot applicable"]
    L2["Level 2: Advanced\nShare-moment invites"]
    L3["Level 3: Expert\nLoop experiments"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Not applicable at Basic. | n/a | Collaborative features exist. |
| **2. Advanced** | Invite prompts at share moments; invitee onboarding; loop metrics. | Product changes. | Invite rate and acceptance improve. |
| **3. Expert** | Loop experiments (incentives, templates shared publicly), PQA routing. | Experimentation. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

Workspace growth triggers PQA path.

## 9. Exclusions & Fatigue Controls

- No invites without user action.

## 10. Measurement & Attribution Caveats

1. Invites per active user, acceptance rate, invitee activation.

## 11. Test Plan

1. A/B invite moments.

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Enterprise | Respect admin controls. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Spammy invite prompts.
2. Poor invitee experience.

## 14. Next Decision

- Iterate on moments with best acceptance.

## 15. YAML Spec

```yaml
playbook_id: PB-85
name: Invite & Collaboration Viral Loop
status: ESTABLISHED
version: 1.0.0
category: Product-Led & Conversion
entry_level: Advanced
autonomy_tier: L3_SUPERVISED_CLOSED_LOOP
funnel_stage: Activation → expansion
triggers:
- signal: Share moment reached
  rule: Any
  action: Show invite option
- signal: Invite accepted
  rule: Any
  action: Invitee onboarding
- signal: Workspace grows past threshold
  rule: PQA
  action: PB-17 PQA path
levels:
  basic: Not applicable at Basic.
  advanced: Invite prompts at share moments; invitee onboarding; loop metrics.
  expert: Loop experiments (incentives, templates shared publicly), PQA routing.
exclusions:
- No invites without user action.
measurement:
  primary: Invites per active user, acceptance rate, invitee activation.
```

---

## Related Playbooks & Templates

- [PB-17](./17-free-trial-activation-to-pql-handraiser.md) · [PB-84](./84-reverse-trial.md) · [PB-90](./90-template-marketplace-ugc-loop.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
