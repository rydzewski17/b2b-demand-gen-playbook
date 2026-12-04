# `[ESTABLISHED]` PB-100: Open-Source or Free-Tool Community-Led Growth

> **Playbook ID:** `PB-100` | **Lifecycle Status:** `ESTABLISHED`: the mechanics are documented by platforms or are standard practice. Every threshold is a planning default until your own data replaces it (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)) | **Category:** Communities & Peer | **Entry Level:** Expert | **Funnel Stage:** Creation → expansion | **Best Fit Motions:** DevTools, Data, Infrastructure | **Autonomy Tier:** `L2`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| Open-source-led companies convert enterprise users who need support, security, or scale | **Established in practice** | Common commercial open-source model. |
| Community trust requires genuine openness | **Known requirement** | License and governance choices matter. |
| Conversion rates | **Unknown until measured** | Track org-level adoption. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Thesis

Developers adopt open tools freely, and organizations later pay for what individuals cannot provide: security, scale, support, governance. PB-100 grows the open community genuinely and identifies organizations whose usage signals enterprise needs.

## 2. When to Choose PB-100

**Choose it when:**
- Product has a credible open or free core.
- Engineering commitment to community.

**Do not choose it when:**
- Open core would be a token gesture.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Community channels.
- [ ] Contribution process.
- [ ] Org-level adoption signals (consented telemetry or signups).
- [ ] Enterprise offering.

## 4. Architecture

```mermaid
flowchart LR
    S0["Open project or free tool"]
    S1["Community growth"]
    S2["Org-level adoption signals"]
    S3["Enterprise needs
(security, scale, support)"]
    S4["Sales-assist to orgs"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Multiple users from one org | Consented signals | PQA path |
| Enterprise feature request | Issue or forum | Sales-assist offer |

## 6. Branch Logic

```mermaid
flowchart TD
    O["Org using open tool"] --> Q1{"Enterprise need?"}
    Q1 -- "No" --> C["Community support"]
    Q1 -- "Yes" --> S["Sales-assist\nwith enterprise offer"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nNot applicable"]
    L2["Level 2: Advanced\nCommunity + org signals"]
    L3["Level 3: Expert\nFull COSS motion"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Not applicable at Basic. | n/a | Open or free core exists. |
| **2. Advanced** | Community programs and org adoption tracking. | Community team. | Org signals convert. |
| **3. Expert** | Full commercial open-source motion with enterprise tier and partner ecosystem. | Company strategy. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

Enterprise inquiry or PQA.

## 9. Exclusions & Fatigue Controls

- No telemetry without consent and disclosure.

## 10. Measurement & Attribution Caveats

1. Active community; orgs with multiple users; enterprise conversion.

## 11. Test Plan

1. Quarterly review.

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Free tool (not OSS) | Same pattern with free-tier telemetry. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Bait-and-switch licensing.
2. Hidden telemetry.

## 14. Next Decision

- Invest where community and conversion both grow.

## 15. YAML Spec

```yaml
playbook_id: PB-100
name: Open-Source or Free-Tool Community-Led Growth
status: ESTABLISHED
version: 1.0.0
category: Communities & Peer
entry_level: Expert
autonomy_tier: L2_DRAFT_ONLY
funnel_stage: Creation → expansion
triggers:
- signal: Multiple users from one org
  rule: Consented signals
  action: PQA path
- signal: Enterprise feature request
  rule: Issue or forum
  action: Sales-assist offer
levels:
  basic: Not applicable at Basic.
  advanced: Community programs and org adoption tracking.
  expert: Full commercial open-source motion with enterprise tier and partner ecosystem.
exclusions:
- No telemetry without consent and disclosure.
measurement:
  primary: Active community; orgs with multiple users; enterprise conversion.
```

---

## Related Playbooks & Templates

- [PB-17](./17-free-trial-activation-to-pql-handraiser.md) · [PB-48](./48-developer-docs-as-acquisition.md) · [PB-26](./26-rented-community-expert-participation.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
