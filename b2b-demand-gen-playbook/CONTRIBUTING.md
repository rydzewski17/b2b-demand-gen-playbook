# Contributing & Governance Guide

This repository is engineered to work both as a **living internal GTM operating playbook** and as an **open-source reference for B2B demand generation practitioners**. Maintaining high signal-to-noise ratio requires strict editorial and operational discipline.

---

## 1. Editorial Standards

Every contribution—whether adding a new playbook, updating a benchmark, or refining an SOP—must meet five standards:

1. **Practitioner-Grade Specificity:** No high-level platitudes ("create great content," "align sales and marketing"). Explain *exact mechanics*, decision thresholds, tradeoffs, and edge cases.
2. **Explicit Motion & ACV Context:** B2B tactics rarely generalize universally. State which GTM motion(s) and ACV range a tactic applies to, and call out where it breaks.
3. **Include Failure Modes:** Every strategic playbook must include a **Common Failure Modes / Anti-Patterns** section describing how teams typically misapply the methodology at scale.
4. **Directional Benchmarks Only:** Label quantitative benchmarks as directional ranges (e.g., `35–60%`) and note dependencies (segment, ACV, geography) rather than claiming universal constants.
5. **Pure Markdown & Portable Diagrams:** Keep all documentation in standard GitHub Flavored Markdown (`.md`) with Mermaid diagrams (`flowchart`, `sequenceDiagram`, `stateDiagram-v2`, `erDiagram`, `xychart-beta`). Quote Mermaid labels containing parentheses, brackets, or special characters.

---

## 2. Document Structure Conventions

### Playbooks (`01-foundations/`, `02-gtm-motions/`, `03-core-methodologies/`, `04-measurement-and-analytics/`)
- Top metadata header:
  ```markdown
  > **Applies to:** [Motions] | **Primary Owner:** [Role] | **Review Cadence:** [Quarterly / Bi-Annually]
  ```
- Clear numbered sections progressing from **Strategic Premise -> Architecture/Framework -> Execution Mechanics -> Benchmarks/Math -> Failure Modes**.
- Closing `## Related Playbooks & Templates` section using verified relative paths.

### Standard Operating Procedures (`05-sops/`)
- Top metadata header including **Owner**, **SLA / Cadence**, and **Prerequisites**.
- Actionable step-by-step checklists (`- [ ]`), explicit inputs/outputs, tool-agnostic workflow logic, and clear **Escalation / Exception Handling** rules.

### Templates (`06-templates/`)
- Immediately copy-pasteable into Markdown, Notion, Confluence, or Google Docs.
- Use inline bracketed placeholders (`[Insert Target ARR]`) and brief italicized guidance comments so new team members can fill them out without guessing.

---

## 3. File Naming & Taxonomy

- Use lowercase kebab-case with two-digit numeric prefixes inside numbered directories: `01-topic-name.md`.
- Keep top-level directories strictly aligned to the 6 core layers (`01-foundations` through `06-templates`).
- When adding a new document:
  1. Add it to the master index in [README.md](README.md).
  2. Cross-link it from at least 2 related playbooks.
  3. Add any newly introduced acronyms or specialized terms to [GLOSSARY.md](GLOSSARY.md).

---

## 4. Governance & Review Cadence

### For Internal Teams (Forked Playbook)
| Asset Layer | Review Owner | Cadence | Trigger for Off-Cycle Update |
| :--- | :--- | :--- | :--- |
| `01-foundations/` | VP Marketing + VP Sales | Bi-Annually | ICP shift, pricing/packaging overhaul, new product line |
| `02-gtm-motions/` | GTM Leadership | Bi-Annually | Entering new segment (e.g., Enterprise expansion or PLG launch) |
| `03-core-methodologies/` | Channel & Growth Leads | Quarterly | Major platform/algorithm shifts, deliverability/privacy changes |
| `04-measurement-and-analytics/` | Head of RevOps + Demand Gen | Quarterly | CRM schema changes, attribution recalibration, new MMM readout |
| `05-sops/` & `06-templates/` | Ops & Functional Owners | Monthly / Continuous | Every post-mortem or SLA breach updates the relevant SOP |

### Pull Request / Change Workflow
1. **Small Fixes (typos, broken links, clarified benchmarks):** Submit directly with a clear summary of why the change improves accuracy.
2. **New Playbooks or Structural Refactors:** Open a short RFC describing:
   - What GTM problem or gap this addresses
   - Which GTM motions and personas it targets
   - Evidence / real-world operating experience backing the methodology
3. **Link & Diagram Verification:** Before merging, verify all relative links resolve and all Mermaid blocks render cleanly without syntax errors.
