# `[ESTABLISHED]` PB-48: Developer Documentation as an Acquisition Channel

> **Playbook ID:** `PB-48` | **Lifecycle Status:** `ESTABLISHED`: the mechanics are documented by platforms or are standard practice. Every threshold is a planning default until your own data replaces it (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)) | **Category:** Content, SEO & AI Search | **Entry Level:** Advanced | **Funnel Stage:** Capture → activation | **Best Fit Motions:** DevTools, APIs, Data/IT products | **Autonomy Tier:** `L2`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| Developers evaluate tools through documentation | **Established in practice** | Common in developer-led buying. |
| Public docs rank for technical queries | **Established in practice** | Docs often outrank marketing pages for specific questions. |
| Docs-to-signup conversion | **Unknown until measured** | Instrument docs. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Thesis

For technical buyers, documentation is the product's real marketing. A developer deciding between tools reads the quickstart, checks the API reference, and tries an example. PB-48 makes docs findable, fast to the first success, and connected to a free tier or sandbox, while keeping them free of marketing interruptions.

## 2. When to Choose PB-48

**Choose it when:**
- Buyers or influencers are developers.
- Public docs exist or can be made public.
- There is a free tier, sandbox, or trial.

**Do not choose it when:**
- Docs require login and cannot be opened.
- Product cannot be tried without sales.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Docs analytics.
- [ ] Quickstart that reaches a first success fast.
- [ ] Signup or sandbox link from quickstart.
- [ ] Search console for docs pages.

## 4. Architecture

```mermaid
flowchart LR
    S0["Public, searchable docs"]
    S1["Quickstart to first
success"]
    S2["Sandbox or free tier
from the docs"]
    S3["Activation tracking
(PB-17)"]
    S4["Team expansion to PQL"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Quickstart started | Any | Offer sandbox key |
| Error page or search with no result | Docs search analytics | Write missing doc |
| Team of developers from one company | Multiple signups | PQA path (PB-17) |

## 6. Branch Logic

```mermaid
flowchart TD
    D["Docs visitor"] --> Q1{"Started quickstart?"}
    Q1 -- "No" --> R["Reference reader:\nno interruption"]
    Q1 -- "Yes" --> Q2{"Reached first success?"}
    Q2 -- "No" --> FIX["Improve step\nwhere they stopped"]
    Q2 -- "Yes" --> Q3{"Signed up?"}
    Q3 -- "Yes" --> PLG["PB-17 activation track"]
    Q3 -- "No" --> RT["Retarget with\nexample project"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nPublic docs + signup"]
    L2["Level 2: Advanced\nDocs SEO + funnels"]
    L3["Level 3: Expert\nAI-readable + interactive"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Public docs, quickstart, signup link, docs analytics. | Docs platform. | Docs drive measurable signups. |
| **2. Advanced** | Docs SEO, search-gap filling, sandbox keys inline, quickstart funnel analytics. | Docs team; product support. | Quickstart completion rises and drives activation. |
| **3. Expert** | Docs machine-readable for AI coding assistants (PB-52), interactive examples, docs-sourced PQAs. | Engineering investment. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

Developers rarely request demos; the hand-raise is a team signup or a request for higher limits, routed via PB-17.

## 9. Exclusions & Fatigue Controls

- No pop-ups or gated content inside docs.

## 10. Measurement & Attribution Caveats

1. Quickstart completion and signup from docs.
2. Docs search failures.
3. PQAs originating from docs.

## 11. Test Plan

1. Funnel analysis; fix the largest drop step; re-measure monthly.

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| API-only product | Interactive API explorer. |
| IT tools | Admin guides and integration docs. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Marketing interruptions inside docs.
2. Docs behind login.
3. Quickstart that takes hours.

## 14. Next Decision

- Fix drop-off steps; expand to AI-readable docs.

## 15. YAML Spec

```yaml
playbook_id: PB-48
name: Developer Documentation as an Acquisition Channel
status: ESTABLISHED
version: 1.0.0
category: Content, SEO & AI Search
entry_level: Advanced
autonomy_tier: L2_DRAFT_ONLY
funnel_stage: Capture → activation
triggers:
- signal: Quickstart started
  rule: Any
  action: Offer sandbox key
- signal: Error page or search with no result
  rule: Docs search analytics
  action: Write missing doc
- signal: Team of developers from one company
  rule: Multiple signups
  action: PQA path (PB-17)
levels:
  basic: Public docs, quickstart, signup link, docs analytics.
  advanced: Docs SEO, search-gap filling, sandbox keys inline, quickstart funnel analytics.
  expert: Docs machine-readable for AI coding assistants (PB-52), interactive examples, docs-sourced PQAs.
exclusions:
- No pop-ups or gated content inside docs.
measurement:
  primary: Quickstart completion and signup from docs.
```

---

## Related Playbooks & Templates

- [PB-17](./17-free-trial-activation-to-pql-handraiser.md) · [PB-52](./52-exp-agent-ready-website.md) · [PB-43](./43-programmatic-seo-integrations-and-use-cases.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
