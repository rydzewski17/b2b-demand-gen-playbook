# `[ESTABLISHED]` PB-96: Customer Education Academy & Certification

> **Playbook ID:** `PB-96` | **Lifecycle Status:** `ESTABLISHED`: the mechanics are documented by platforms or are standard practice. Every threshold is a planning default until your own data replaces it (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)) | **Category:** Customer & Expansion | **Entry Level:** Advanced | **Funnel Stage:** Adoption → expansion → creation | **Best Fit Motions:** PLG, Mid-Market, Enterprise | **Autonomy Tier:** `L2`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| Education programs improve product adoption | **Established in practice** | Common in SaaS. |
| Certificates are shared on professional profiles | **Established in practice** | Organic reach. |
| Effect on retention | **Unknown until measured** | Compare certified vs not. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Thesis

Users who are good at the job your product supports use it more and recommend it. An academy teaches the skill with your product as the tool, and certificates give users career value they share publicly.

## 2. When to Choose PB-96

**Choose it when:**
- Product supports a skill users want to grow.
- Content team for courses.

**Do not choose it when:**
- Product is too simple to need education.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Curriculum.
- [ ] Learning platform.
- [ ] Certificates.
- [ ] Adoption tracking.

## 4. Architecture

```mermaid
flowchart LR
    S0["Skill curriculum"]
    S1["Courses + exercises"]
    S2["Certificate"]
    S3["Shared on profiles"]
    S4["Adoption and expansion
tracked"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Course completed | Any | Next course or advanced feature |
| Certified at customer account | Multiple users | PB-14 expansion signal |

## 6. Branch Logic

```mermaid
flowchart TD
    L["Learner"] --> Q1{"Customer?"}
    Q1 -- "Yes" --> A["Adoption + expansion\nsignals"]
    Q1 -- "No" --> P["Prospect: PB-17\nor nurture"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nWorkshops first"]
    L2["Level 2: Advanced\nCourses + certificates"]
    L3["Level 3: Expert\nIndustry certification"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Not recommended at Basic; start with workshops (PB-82). | n/a | Workshops show demand. |
| **2. Advanced** | Course library + certificates. | Platform; content. | Completion and adoption rise. |
| **3. Expert** | Certification tracks used by partners (PB-91) and employers. | Partner program. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

Prospects taking courses enter PB-17 or nurture.

## 9. Exclusions & Fatigue Controls

- No hard selling inside courses.

## 10. Measurement & Attribution Caveats

1. Completion; adoption and retention of certified users' accounts.

## 11. Test Plan

1. Compare cohorts.

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Enterprise | Private academies for large accounts. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Product feature tours labelled as courses.

## 14. Next Decision

- Expand tracks with best adoption impact.

## 15. YAML Spec

```yaml
playbook_id: PB-96
name: Customer Education Academy & Certification
status: ESTABLISHED
version: 1.0.0
category: Customer & Expansion
entry_level: Advanced
autonomy_tier: L2_DRAFT_ONLY
funnel_stage: Adoption → expansion → creation
triggers:
- signal: Course completed
  rule: Any
  action: Next course or advanced feature
- signal: Certified at customer account
  rule: Multiple users
  action: PB-14 expansion signal
levels:
  basic: Not recommended at Basic; start with workshops (PB-82).
  advanced: Course library + certificates.
  expert: Certification tracks used by partners (PB-91) and employers.
exclusions:
- No hard selling inside courses.
measurement:
  primary: Completion; adoption and retention of certified users' accounts.
```

---

## Related Playbooks & Templates

- [PB-82](./82-hands-on-workshop-bootcamp.md) · [PB-14](./14-customer-expansion-and-cross-sell-waterfall.md) · [PB-91](./91-agency-and-consultant-referral-partners.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
