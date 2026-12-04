# `[ESTABLISHED]` PB-43: Programmatic SEO for Integrations & Use Cases (With a Quality Gate)

> **Playbook ID:** `PB-43` | **Lifecycle Status:** `ESTABLISHED`: the mechanics are documented by platforms or are standard practice. Every threshold is a planning default until your own data replaces it (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)) | **Category:** Content, SEO & AI Search | **Entry Level:** Advanced | **Funnel Stage:** Capture | **Best Fit Motions:** PLG, SMB, Mid-Market | **Autonomy Tier:** `L2`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| Template-based pages for integrations and use cases are a common acquisition engine | **Established in practice** | See [Methodology 09](../03-core-methodologies/09-high-traffic-b2b-acquisition-engines.md). |
| Google's spam policies prohibit generating many pages primarily to manipulate rankings, whether by automation, humans, or both | **Established (platform policy)** | Google Search spam policies: scaled content abuse. |
| Which page sets earn traffic and pipeline | **Unknown until measured** | Launch in small batches. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Thesis

Programmatic SEO works when each page answers a real query with information unique to that combination: what the integration actually does, setup steps, data fields, limits, and a real example. It fails, and can trigger spam actions, when pages are near-duplicates with a swapped noun. PB-43 adds a **quality gate**: no page ships unless it has unique substance, and pages launch in batches so the effect can be read.

## 2. When to Choose PB-43

**Choose it when:**
- You have many real integrations or use-case combinations with distinct details.
- Structured data exists per combination (docs, fields, screenshots).
- Search demand exists for combination queries.

**Do not choose it when:**
- Combinations are hypothetical or the product does not support them.
- Pages would differ only by a swapped name.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Data source per page: integration docs, field mappings, setup steps, limits, example.
- [ ] Template with required unique blocks.
- [ ] Quality gate checklist.
- [ ] Batch launch plan and index monitoring.

## 4. Architecture

```mermaid
flowchart LR
    S0["Real combinations only"]
    S1["Structured data per page:
steps, fields, limits, example"]
    S2["Quality gate:
unique substance check"]
    S3["Launch in small batches"]
    S4["Keep batches that earn
traffic and SQOs"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Page lacks required unique blocks | Any missing | Do not publish |
| Batch indexed poorly or traffic flat | After 60–90 days | Improve or remove batch |
| Integration deprecated | Any | Update or redirect page |

## 6. Branch Logic

```mermaid
flowchart TD
    C["Candidate page"] --> Q1{"Real, supported\ncombination?"}
    Q1 -- "No" --> X["Do not create"]
    Q1 -- "Yes" --> Q2{"Has unique steps, fields,\nlimits, and example?"}
    Q2 -- "No" --> H["Hold until data exists"]
    Q2 -- "Yes" --> B["Add to next batch"]
    B --> Q3{"Batch earns traffic\nand next steps?"}
    Q3 -- "Yes" --> E["Expand pattern"]
    Q3 -- "No" --> R["Improve or remove"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nTop 20 by hand"]
    L2["Level 2: Advanced\nTemplated batches + gate"]
    L3["Level 3: Expert\nLive product data"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Hand-built pages for the top 10–20 integrations with full detail. | Integration docs; writer. | Pages rank and convert. |
| **2. Advanced** | Template + data pipeline for the next tiers; quality gate enforced; batch launches with monitoring. | Structured data; CMS templates; reviewer. | Batches pass the gate and earn traffic. |
| **3. Expert** | Pages generated from live product metadata with human review; usage examples from anonymized customer configurations (with permission); automatic updates when integrations change. | Product data pipeline; legal review of example use. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

Each page offers the integration walkthrough or a trial with that integration preconfigured.

## 9. Exclusions & Fatigue Controls

- No pages for unsupported or unreleased integrations.
- No doorway pages that only funnel visitors elsewhere.

## 10. Measurement & Attribution Caveats

1. Traffic, next-step rate, and SQOs per batch.
2. Index coverage per batch.
3. Watch for quality signals: thin-content warnings, sudden traffic loss.

## 11. Test Plan

1. Launch batch of 20–50 pages; read at 60–90 days; expand or prune.

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| PLG | Offer trial with integration preconnected. |
| Enterprise | Use-case pages per industry with compliance details. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Mass-producing near-duplicates.
2. Pages for integrations you do not support.
3. Launching thousands at once.

## 14. Next Decision

- Expand patterns that earn traffic and SQOs; prune the rest.

## 15. YAML Spec

```yaml
playbook_id: PB-43
name: Programmatic SEO for Integrations & Use Cases (With a Quality Gate)
status: ESTABLISHED
version: 1.0.0
category: Content, SEO & AI Search
entry_level: Advanced
autonomy_tier: L2_DRAFT_ONLY
funnel_stage: Capture
triggers:
- signal: Page lacks required unique blocks
  rule: Any missing
  action: Do not publish
- signal: Batch indexed poorly or traffic flat
  rule: After 60–90 days
  action: Improve or remove batch
- signal: Integration deprecated
  rule: Any
  action: Update or redirect page
levels:
  basic: Hand-built pages for the top 10–20 integrations with full detail.
  advanced: Template + data pipeline for the next tiers; quality gate enforced; batch launches with monitoring.
  expert: Pages generated from live product metadata with human review; usage examples from anonymized customer configurations
    (with permission); automatic updates when integrations change.
exclusions:
- No pages for unsupported or unreleased integrations.
- No doorway pages that only funnel visitors elsewhere.
measurement:
  primary: Traffic, next-step rate, and SQOs per batch.
```

---

## Related Playbooks & Templates

- [PB-42](./42-bofu-pain-point-seo-pages.md) · [PB-18](./18-integration-partner-and-marketplace-co-marketing.md) · [PB-48](./48-developer-docs-as-acquisition.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)

**Sources (platform facts):** Google Search Central, [Spam policies: scaled content abuse](https://developers.google.com/search/docs/essentials/spam-policies)
