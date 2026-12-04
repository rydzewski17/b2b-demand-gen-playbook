# `[EXPERIMENTAL]` PB-51: AI Answer Share-of-Voice Monitoring & Content Gap Closing

> **Playbook ID:** `PB-51` | **Lifecycle Status:** `EXPERIMENTAL` (Sandbox 20% Pool): a hypothesis with a bounded test and pre-registered pass/fail rules | **Category:** Content, SEO & AI Search | **Entry Level:** Advanced | **Funnel Stage:** Creation → consideration | **Best Fit Motions:** All | **Autonomy Tier:** `L2`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| Buyers use AI assistants for vendor research | **Established in practice, share unknown** | Ask in SRA: 'Did an AI assistant recommend us?'. |
| AI answers vary by prompt, model, and time | **Known limitation** | Use a fixed prompt set and repeated sampling. |
| Content changes improve AI answer presence | **Hypothesis** | Tested here; mechanisms are not fully documented by AI vendors. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Hypothesis

**H1:** Systematically publishing citable, specific content (comparisons, data, clear product facts) and earning third-party mentions increases the share of AI-assistant answers that mention and accurately describe your product for a fixed set of buyer prompts, and that increase shows up in SRA.

**What is uncertain:**
- How AI systems choose sources.
- Measurement noise across runs.
- Whether AI mentions lead to pipeline.

## 2. When to Choose PB-51

**Choose it when:**
- Your category gets AI-assisted research.
- You can run a fixed prompt panel monthly.
- PB-08 (AI referral capture) is running or planned.

**Do not choose it when:**
- You plan to manipulate AI outputs with spam (counterproductive and risky).

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Fixed prompt panel (50–100 buyer questions).
- [ ] Sampling method: multiple runs per prompt per assistant.
- [ ] Scoring rubric: mentioned, accurate, recommended, cited source.
- [ ] Content backlog for gaps.
- [ ] SRA option for AI assistants.

## 4. Architecture

```mermaid
flowchart LR
    S0["Fixed buyer prompt panel"]
    S1["Monthly sampled runs
across assistants"]
    S2["Score mention, accuracy,
citation"]
    S3["Close gaps: citable pages,
third-party mentions"]
    S4["Track share and SRA"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Inaccurate description | Any | Publish clear fact page; correct third-party sources |
| Not mentioned for core prompt | Repeated across runs | Add to content backlog |
| Competitor cited from a source | Any | Evaluate earning presence on that source |

## 6. Branch Logic

```mermaid
flowchart TD
    P["Prompt result"] --> Q1{"Mentioned?"}
    Q1 -- "No" --> G["Gap: citable content\nor third-party presence"]
    Q1 -- "Yes" --> Q2{"Accurate?"}
    Q2 -- "No" --> F["Fix: fact page\n+ source corrections"]
    Q2 -- "Yes" --> Q3{"Recommended for\nright use case?"}
    Q3 -- "No" --> U["Use-case content\nand proof"]
    Q3 -- "Yes" --> K["Monitor"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\n20-prompt check"]
    L2["Level 2: Advanced\nSampled panel + backlog"]
    L3["Level 3: Expert\nIntegrated with capture"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Monthly manual check of 20 prompts; fix factual errors. | Analyst time. | Baseline recorded. |
| **2. Advanced** | Sampled panel of 50–100 prompts; scoring rubric; content backlog; SRA option. | Tooling or scripts; content team. | Readout passes. |
| **3. Expert** | Share-of-voice integrated with PB-08 capture and PB-52 agent-ready site; quarterly correlation with SRA and branded search. | Graduated test. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

Indirect. AI-referred visitors are captured by PB-08.

## 9. Exclusions & Fatigue Controls

- No spam tactics (fake reviews, keyword stuffing, hidden text).

## 10. Measurement & Attribution Caveats

1. Share of prompts with accurate mention, with sampling error reported.
2. SRA mentions of AI assistants.
3. AI referral traffic (PB-08).

## 11. Bounded Test

1. Baseline 2 months; content program 4 months; compare share and SRA.
2. Pre-register prompts and rubric.

| Result | Decision |
| :--- | :--- |
| Pass: share and SRA rise beyond sampling noise | Graduate |
| Share rises, no SRA change | Keep monitoring only |
| No change | Stop content push; keep error fixing |

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Niche category | Smaller prompt set. |
| Regulated | Fact pages reviewed by legal. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Single-run measurement.
2. Spam tactics.
3. Changing the prompt set mid-test.

## 14. Next Decision

- Graduate, monitor only, or stop.

## 15. YAML Spec

```yaml
playbook_id: PB-51
name: AI Answer Share-of-Voice Monitoring & Content Gap Closing
status: EXPERIMENTAL
version: 1.0.0
category: Content, SEO & AI Search
entry_level: Advanced
autonomy_tier: L2_DRAFT_ONLY
funnel_stage: Creation → consideration
triggers:
- signal: Inaccurate description
  rule: Any
  action: Publish clear fact page; correct third-party sources
- signal: Not mentioned for core prompt
  rule: Repeated across runs
  action: Add to content backlog
- signal: Competitor cited from a source
  rule: Any
  action: Evaluate earning presence on that source
levels:
  basic: Monthly manual check of 20 prompts; fix factual errors.
  advanced: Sampled panel of 50–100 prompts; scoring rubric; content backlog; SRA option.
  expert: Share-of-voice integrated with PB-08 capture and PB-52 agent-ready site; quarterly correlation with SRA and branded
    search.
exclusions:
- No spam tactics (fake reviews, keyword stuffing, hidden text).
measurement:
  primary: Share of prompts with accurate mention, with sampling error reported.
budget_pool: SANDBOX_20_PCT
test:
  mde: null
  budget_cap_usd: null
  note: REQUIRED before launch
```

---

## Related Playbooks & Templates

- [PB-08](./08-exp-ai-search-geo-to-paid-capture-flywheel.md) · [PB-52](./52-exp-agent-ready-website.md) · [PB-42](./42-bofu-pain-point-seo-pages.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
