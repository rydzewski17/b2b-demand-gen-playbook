# `[ESTABLISHED]` PB-50: Content Upgrade: Ungated Article, Optional Gated Add-On

> **Playbook ID:** `PB-50` | **Lifecycle Status:** `ESTABLISHED`: the mechanics are documented by platforms or are standard practice. Every threshold is a planning default until your own data replaces it (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)) | **Category:** Content, SEO & AI Search | **Entry Level:** Basic | **Funnel Stage:** Creation → consideration | **Best Fit Motions:** All | **Autonomy Tier:** `L3`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| Gating main content reduces reach and sharing | **Established in practice** | See gated vs ungated decision tree in [Methodology 01](../03-core-methodologies/01-dark-social-and-zero-click.md). |
| Content upgrades convert readers who want to act | **Established in practice** | Common content marketing pattern. |
| Add-on downloaders' SQO rate | **Unknown until measured** | Track separately. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Thesis

Gating an article blocks most readers to capture a few. A content upgrade flips it: everyone reads the article; readers who want to **use** it can get a matching template for their email. The add-on choice also tells you the reader's job.

## 2. When to Choose PB-50

**Choose it when:**
- You publish useful articles.
- Each article has a natural add-on (template, checklist).

**Do not choose it when:**
- The add-on is just the same article as a PDF.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Article-to-add-on mapping.
- [ ] Light form (email only).
- [ ] Nurture per add-on.

## 4. Architecture

```mermaid
flowchart LR
    S0["Ungated article"]
    S1["Specific add-on offer
inside the article"]
    S2["Email-only form"]
    S3["Add-on nurture by job"]
    S4["Route on later intent"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Add-on download | Any | Job-specific nurture |
| Repeat add-on downloads | 3+ from same person | Higher score, not sales task |

## 6. Branch Logic

```mermaid
flowchart TD
    R["Reader"] --> Q1{"Took add-on?"}
    Q1 -- "No" --> RT["Retargeting window\nPB-33"]
    Q1 -- "Yes" --> N["Nurture for that job"]
    N --> Q2{"High-intent action later?"}
    Q2 -- "Yes" --> HR["Route per SOP 05"]
    Q2 -- "No" --> K["Keep nurturing"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nTop 10 articles"]
    L2["Level 2: Advanced\nLibrary-wide + nurture"]
    L3["Level 3: Expert\nInteractive add-ons"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Add-ons on top 10 articles. | Template production. | Add-on rate measurable. |
| **2. Advanced** | Add-ons across the library; job-specific nurture; A/B add-on placement. | MAP segmentation. | Add-on downloaders convert later. |
| **3. Expert** | Interactive add-ons (calculators) feeding scores; add-on choice used for persona inference. | Tooling. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

Add-on downloaders reach sales only after later high-intent actions.

## 9. Exclusions & Fatigue Controls

- No gating of the main article.

## 10. Measurement & Attribution Caveats

1. Add-on rate per article.
2. SQOs per 100 add-on downloaders at 120 days.

## 11. Test Plan

1. Placement A/B on top articles.

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Enterprise | Add-on = planning framework. |
| PLG | Add-on = importable template. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. PDF of the same article as the 'upgrade'.
2. Sending downloads straight to SDRs.

## 14. Next Decision

- Extend add-ons that convert.

## 15. YAML Spec

```yaml
playbook_id: PB-50
name: 'Content Upgrade: Ungated Article, Optional Gated Add-On'
status: ESTABLISHED
version: 1.0.0
category: Content, SEO & AI Search
entry_level: Basic
autonomy_tier: L3_SUPERVISED_CLOSED_LOOP
funnel_stage: Creation → consideration
triggers:
- signal: Add-on download
  rule: Any
  action: Job-specific nurture
- signal: Repeat add-on downloads
  rule: 3+ from same person
  action: Higher score, not sales task
levels:
  basic: Add-ons on top 10 articles.
  advanced: Add-ons across the library; job-specific nurture; A/B add-on placement.
  expert: Interactive add-ons (calculators) feeding scores; add-on choice used for persona inference.
exclusions:
- No gating of the main article.
measurement:
  primary: Add-on rate per article.
```

---

## Related Playbooks & Templates

- [PB-46](./46-template-and-resource-library-engine.md) · [PB-42](./42-bofu-pain-point-seo-pages.md) · [PB-25](./25-quality-gated-content-syndication.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
