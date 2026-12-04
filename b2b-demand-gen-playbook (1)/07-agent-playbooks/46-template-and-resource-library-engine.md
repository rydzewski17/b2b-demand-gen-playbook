# `[ESTABLISHED]` PB-46: Template & Resource Library Engine

> **Playbook ID:** `PB-46` | **Lifecycle Status:** `ESTABLISHED`: the mechanics are documented by platforms or are standard practice. Every threshold is a planning default until your own data replaces it (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)) | **Category:** Content, SEO & AI Search | **Entry Level:** Basic | **Funnel Stage:** Creation → capture | **Best Fit Motions:** PLG, SMB, Mid-Market | **Autonomy Tier:** `L2`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| Template libraries attract search and social traffic in many categories | **Established in practice** | See [Methodology 09](../03-core-methodologies/09-high-traffic-b2b-acquisition-engines.md). |
| Gating every template reduces use and sharing | **Established in practice** | Gate only add-ons (PB-50). |
| Pipeline per template | **Unknown until measured** | Track by template. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Thesis

A template that saves a buyer an hour today builds more trust than an ebook. When the template is the manual version of what your product automates, it also shows the upgrade path. PB-46 builds a library of templates mapped to product jobs and measures which templates lead to trials or demos.

## 2. When to Choose PB-46

**Choose it when:**
- Your product automates a job people currently do in spreadsheets or docs.
- You can produce quality templates.
- Search demand exists for '[job] template'.

**Do not choose it when:**
- Templates would be unrelated to what you sell.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Job list mapped to product features.
- [ ] Template production and QA.
- [ ] Library page with search and categories.
- [ ] Product upgrade path per template.

## 4. Architecture

```mermaid
flowchart LR
    S0["Jobs your product
automates"]
    S1["Free template for the
manual version"]
    S2["Library with search
and categories"]
    S3["Upgrade path:
'automate this in product'"]
    S4["Track template to trial
or demo"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Template download or copy | Any | Show 'automate this' path; optional email for updates |
| Template popular, low upgrade | After 60 days | Improve the bridge to product |
| New feature ships | Any | Add matching template |

## 6. Branch Logic

```mermaid
flowchart TD
    U["Template user"] --> Q1{"Gave email for\nupdates?"}
    Q1 -- "No" --> RT["Retarget with\n'automate this' demo"]
    Q1 -- "Yes" --> N["Nurture tied\nto template job"]
    N --> Q2{"Started trial or\nrequested demo?"}
    RT --> Q2
    Q2 -- "Yes" --> HR["Hand-raiser"]
    Q2 -- "No" --> K["Keep nurturing"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\n10 templates"]
    L2["Level 2: Advanced\nSearchable library"]
    L3["Level 3: Expert\nImport into product"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | 10 templates for top jobs, ungated, with an upgrade path. | Template author; landing pages. | Templates get used and some users start trials. |
| **2. Advanced** | Library with categories, SEO, optional email for updates, and per-template conversion tracking. | CMS; analytics. | Clear template-to-trial winners. |
| **3. Expert** | Templates that import directly into the product; community-contributed templates (PB-90). | Product import feature. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

'Automate this template' trial or short demo; for PLG, a one-click import into the product.

## 9. Exclusions & Fatigue Controls

- No gate on the core template.

## 10. Measurement & Attribution Caveats

1. Trials and SQOs per template.
2. Template use (copies/downloads) as input.
3. SRA mentions.

## 11. Test Plan

1. Launch 10; after 60 days, double down on top 3 categories.

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Enterprise | Templates as planning frameworks or RFP templates. |
| Services | Templates show your method. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Gating every template.
2. Templates unrelated to the product job.

## 14. Next Decision

- Expand winning categories.

## 15. YAML Spec

```yaml
playbook_id: PB-46
name: Template & Resource Library Engine
status: ESTABLISHED
version: 1.0.0
category: Content, SEO & AI Search
entry_level: Basic
autonomy_tier: L2_DRAFT_ONLY
funnel_stage: Creation → capture
triggers:
- signal: Template download or copy
  rule: Any
  action: Show 'automate this' path; optional email for updates
- signal: Template popular, low upgrade
  rule: After 60 days
  action: Improve the bridge to product
- signal: New feature ships
  rule: Any
  action: Add matching template
levels:
  basic: 10 templates for top jobs, ungated, with an upgrade path.
  advanced: Library with categories, SEO, optional email for updates, and per-template conversion tracking.
  expert: Templates that import directly into the product; community-contributed templates (PB-90).
exclusions:
- No gate on the core template.
measurement:
  primary: Trials and SQOs per template.
```

---

## Related Playbooks & Templates

- [PB-50](./50-content-upgrade-ungated-article-gated-template.md) · [PB-90](./90-template-marketplace-ugc-loop.md) · [PB-17](./17-free-trial-activation-to-pql-handraiser.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
