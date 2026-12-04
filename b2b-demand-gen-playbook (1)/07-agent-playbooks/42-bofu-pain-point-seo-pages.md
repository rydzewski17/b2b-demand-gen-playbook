# `[ESTABLISHED]` PB-42: Bottom-of-Funnel Pain-Point SEO (Jobs-to-Be-Done Pages)

> **Playbook ID:** `PB-42` | **Lifecycle Status:** `ESTABLISHED`: the mechanics are documented by platforms or are standard practice. Every threshold is a planning default until your own data replaces it (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)) | **Category:** Content, SEO & AI Search | **Entry Level:** Basic | **Funnel Stage:** Capture | **Best Fit Motions:** All | **Autonomy Tier:** `L2`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| Search queries with problem + solution intent convert better than broad educational queries | **Established in practice** | Standard SEO practice; see [Methodology 03](../03-core-methodologies/03-content-engines-and-exec-brand.md). |
| Helpful, people-first content is what search engines say they reward | **Platform guidance** | Google Search Central guidance on helpful content. |
| Pipeline per page | **Unknown until measured** | Track SQOs by landing page. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Thesis

Most B2B content targets top-of-funnel topics that buyers read but never act on. Pain-point pages target the moment just before a decision: 'how to [solve specific problem] with [constraint]', 'X for [specific team]', '[tool] alternative for [use case]'. Each page solves the problem honestly, shows where your product fits (and where it does not), and offers one next step.

## 2. When to Choose PB-42

**Choose it when:**
- Buyers search for specific problems your product solves.
- Sales and support can supply the real questions buyers ask.
- Someone with subject expertise can write or review.

**Do not choose it when:**
- The category has no search demand (use creation plays).
- Pages would be thin rewrites of competitors' content.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Question bank from sales calls, support tickets, win-loss interviews (PB-98).
- [ ] Keyword data for each question.
- [ ] Subject-matter reviewer.
- [ ] Page template: problem, steps, honest fit, proof, next step.
- [ ] Conversion tracking by landing page.

## 4. Architecture

```mermaid
flowchart LR
    S0["Question bank from
sales, support, win-loss"]
    S1["Prioritize by intent
and fit"]
    S2["Expert-written page:
problem, steps, honest fit"]
    S3["One next step:
tool, tour, or demo"]
    S4["Track SQOs by page"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| New recurring sales question | Asked 3+ times in a month | Add to backlog |
| Page ranks but does not convert | Traffic with low next-step rate | Rewrite fit section and next step |
| Page converts but traffic falls | Rank drop | Refresh with new examples |

## 6. Branch Logic

```mermaid
flowchart TD
    Q["Candidate question"] --> Q1{"Buyer intent\nnear a decision?"}
    Q1 -- "No" --> TOFU["Leave for thought\nleadership content"]
    Q1 -- "Yes" --> Q2{"Can we answer it\nbetter than results today?"}
    Q2 -- "No" --> SKIP["Skip or find\nunique data first"]
    Q2 -- "Yes" --> W["Write page with expert"]
    W --> M["Measure next-step\nrate and SQOs"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nPages from sales questions"]
    L2["Level 2: Advanced\nClusters + CRO"]
    L3["Level 3: Expert\nData-backed + AI-ready"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | 10–20 pages from the sales question bank, each with one next step. | Writer + expert reviewer; analytics. | Pages rank and produce measurable next steps. |
| **2. Advanced** | Page clusters per use case and team; internal linking; conversion tests on the next-step block; refresh schedule. | SEO tooling; CRO capacity. | Clusters show SQO contribution by landing page. |
| **3. Expert** | Pages fed by product data or customer benchmarks (PB-45); structured for AI answers (PB-51); continuous question mining from call transcripts. | Data access; transcript mining. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

Each page offers one next step suited to the question: a tool, a tour, or a demo. No pop-up stacks.

## 9. Exclusions & Fatigue Controls

- Do not publish pages that misstate competitor capabilities.
- No gated content on these pages.

## 10. Measurement & Attribution Caveats

1. SQOs by first and last landing page (and SRA).
2. Next-step click rate per page.
3. Organic traffic is an input, not an outcome.

## 11. Test Plan

1. Pilot 10 pages; review after 90 days on next-step rate and SQOs; expand clusters that work.

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Technical product | Include code or configuration examples. |
| Services | Show worked example with a real (approved) case. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Writing for keywords without real questions.
2. Hiding the honest 'not a fit' section.
3. Five CTAs per page.

## 14. Next Decision

- Expand winning clusters; rewrite or retire pages without next steps.

## 15. YAML Spec

```yaml
playbook_id: PB-42
name: Bottom-of-Funnel Pain-Point SEO (Jobs-to-Be-Done Pages)
status: ESTABLISHED
version: 1.0.0
category: Content, SEO & AI Search
entry_level: Basic
autonomy_tier: L2_DRAFT_ONLY
funnel_stage: Capture
triggers:
- signal: New recurring sales question
  rule: Asked 3+ times in a month
  action: Add to backlog
- signal: Page ranks but does not convert
  rule: Traffic with low next-step rate
  action: Rewrite fit section and next step
- signal: Page converts but traffic falls
  rule: Rank drop
  action: Refresh with new examples
levels:
  basic: 10–20 pages from the sales question bank, each with one next step.
  advanced: Page clusters per use case and team; internal linking; conversion tests on the next-step block; refresh schedule.
  expert: Pages fed by product data or customer benchmarks (PB-45); structured for AI answers (PB-51); continuous question
    mining from call transcripts.
exclusions:
- Do not publish pages that misstate competitor capabilities.
- No gated content on these pages.
measurement:
  primary: SQOs by first and last landing page (and SRA).
```

---

## Related Playbooks & Templates

- [PB-05](./05-google-search-intent-ladder-and-rlsa-loop.md) · [PB-43](./43-programmatic-seo-integrations-and-use-cases.md) · [PB-51](./51-exp-ai-answer-share-of-voice-and-gap-closing.md) · [PB-98](./98-win-loss-interview-program.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
