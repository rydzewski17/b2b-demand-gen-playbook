# `[ESTABLISHED]` PB-34: LinkedIn Document Ads with Preview-Gated Lead Gen

> **Playbook ID:** `PB-34` | **Lifecycle Status:** `ESTABLISHED`: the mechanics are documented by platforms or are standard practice. Every threshold is a planning default until your own data replaces it (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)) | **Category:** Video & Paid Social | **Entry Level:** Basic | **Funnel Stage:** Creation → consideration | **Best Fit Motions:** Mid-Market, Enterprise, Advisory | **Autonomy Tier:** `L3`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| Document Ads can be shared freely or gated with a Lead Gen Form after a preview | **Established (platform-documented)** | LinkedIn Document Ads getting-started guide. |
| Lead gen document ads require PDFs and at least one preview page | **Reported platform rules** | Practitioner guide; verify in Campaign Manager. |
| Leads that unlock become SQOs at a useful rate | **Unknown until measured** | Measure SQO rate, not form fills. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Thesis

A document ad lets a buyer judge your thinking before giving you anything. The preview does the selling; the gate only appears for people who want more. PB-34 uses that: preview pages must be useful on their own, the gated remainder must be worth a form, and readers who stop at the preview are retargeted with a different proof asset rather than the same form.

## 2. When to Choose PB-34

**Choose it when:**
- You have a strong document (benchmark, framework, checklist) with a meaningful first few pages.
- LinkedIn targeting reaches the ICP.
- Lead Gen Form sync to CRM exists.

**Do not choose it when:**
- The asset is thin or promotional.
- No CRM sync for LinkedIn leads.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] PDF with a strong preview section (first pages stand alone).
- [ ] Lead Gen Form with 2–4 fields and CRM sync.
- [ ] Engagement retargeting audience for document readers (where available).
- [ ] Follow-up nurture (not SDR-first).

## 4. Architecture

```mermaid
flowchart LR
    S0["Document ad:
useful preview pages"]
    S1["Reader unlocks via
Lead Gen Form"]
    S2["Non-unlockers retargeted
with a different proof"]
    S3["Unlockers to nurture,
not straight to SDR"]
    S4["Route on own later intent"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Unlocked document | Lead Gen Form submitted | Nurture lane; SDR only if Tier 1 and senior role |
| Opened form, did not submit | Form-open audience | Retarget with short proof clip |
| Engaged with ad, no form | Engagement audience | Retarget with a second document or case study |

## 6. Branch Logic

```mermaid
flowchart TD
    R["Member sees document ad"] --> Q1{"Read preview?"}
    Q1 -- "No" --> CAP["Cap. Rotate creative"]
    Q1 -- "Yes" --> Q2{"Unlocked?"}
    Q2 -- "Yes" --> Q3{"Tier 1 account and\nsenior role?"}
    Q3 -- "Yes" --> SDR["Nurture + SDR\nresearch task"]
    Q3 -- "No" --> NUR["Nurture only"]
    Q2 -- "Opened form only" --> FA["Form-abandon retarget"]
    Q2 -- "No" --> P2["Second proof asset"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nPreview + form"]
    L2["Level 2: Advanced\nPreview tests + retarget"]
    L3["Level 3: Expert\nSeries in account score"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | One document ad with a preview and Lead Gen Form; leads to nurture. | PDF asset; CRM sync. | Unlock volume and lead quality are measurable. |
| **2. Advanced** | Preview length tested; form-abandon and engagement retargeting; senior Tier 1 leads to SDR research. | Retargeting audiences above 300 members. | Preview tests show which length drives SQOs, not just unlocks. |
| **3. Expert** | Document series by persona feeding PB-23 account scores; dynamic preview selection by audience. | Account scoring; multiple assets. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

The unlock is a content signal, not a hand-raise. The hand-raise comes when the reader takes a later high-intent action or replies to nurture.

## 9. Exclusions & Fatigue Controls

- Customers, open opps, competitors.
- Do not send unlockers straight into cold-call sequences.

## 10. Measurement & Attribution Caveats

1. Judge on SQOs from unlockers within 90 days, not cost per lead.
2. Compare preview lengths on SQO rate.
3. Lead Gen Form leads often qualify at a lower rate than website leads; track separately.

## 11. Test Plan

1. A/B two preview lengths for 6 weeks.
2. Primary: SQOs per 1,000 dollars.

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Enterprise | Run to TAL lists only; Tier 1 unlockers notify AEs. |
| Advisory | Document = framework with worked example. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Preview pages that are just a cover and table of contents.
2. Treating unlocks as MQLs.
3. Same form retargeted repeatedly.

## 14. Next Decision

- Keep, change asset, or move to ungated awareness use.

## 15. YAML Spec

```yaml
playbook_id: PB-34
name: LinkedIn Document Ads with Preview-Gated Lead Gen
status: ESTABLISHED
version: 1.0.0
category: Video & Paid Social
entry_level: Basic
autonomy_tier: L3_SUPERVISED_CLOSED_LOOP
funnel_stage: Creation → consideration
triggers:
- signal: Unlocked document
  rule: Lead Gen Form submitted
  action: Nurture lane; SDR only if Tier 1 and senior role
- signal: Opened form, did not submit
  rule: Form-open audience
  action: Retarget with short proof clip
- signal: Engaged with ad, no form
  rule: Engagement audience
  action: Retarget with a second document or case study
levels:
  basic: One document ad with a preview and Lead Gen Form; leads to nurture.
  advanced: Preview length tested; form-abandon and engagement retargeting; senior Tier 1 leads to SDR research.
  expert: Document series by persona feeding PB-23 account scores; dynamic preview selection by audience.
exclusions:
- Customers, open opps, competitors.
- Do not send unlockers straight into cold-call sequences.
measurement:
  primary: Judge on SQOs from unlockers within 90 days, not cost per lead.
```

---

## Related Playbooks & Templates

- [PB-04](./04-linkedin-thought-leader-to-search-and-abx-harvest.md) · [PB-20](./20-exp-linkedin-video-quartile-waterfall.md) · [PB-25](./25-quality-gated-content-syndication.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)

**Sources (platform facts):** LinkedIn, [Document Ads getting started guide](https://business.linkedin.com/content/dam/me/business/en-us/marketing-solutions/resources/pdfs/linkedin-document-ads-getting-started-guide-v2.pdf)
