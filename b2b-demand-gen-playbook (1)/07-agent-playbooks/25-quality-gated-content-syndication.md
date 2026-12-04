# `[ESTABLISHED]` PB-25: Quality-Gated Content Syndication → Separate Nurture Lane → Hand-Raiser

> **Playbook ID:** `PB-25` | **Lifecycle Status:** `ESTABLISHED` for the mechanics (paying a publisher or network to distribute an asset to a filtered audience and deliver opted-in contacts is a long-standing B2B practice). Its **pipeline value is not established** and varies widely by vendor, so every vendor starts with a bounded trial (§11). Thresholds are planning defaults (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)). | **Funnel Stage:** Creation / early consideration (contacts are aware of an asset, not in-market) | **Best Fit Motions:** Mid-Market and Enterprise with a defined TAL; categories with low organic reach | **Autonomy Tier:** `L3` for lead validation and routing; `L2` for vendor selection, filters, and budget | **Category:** Content, SEO & AI Search | **Entry Level:** Advanced

---

## 0. Evidence Basis

| Layer | Status | Basis |
| :--- | :--- | :--- |
| Cost-per-lead syndication with audience filters (title, company size, industry, account list) | **Established in practice** | Standard vendor offering. |
| Lead quality problems: low recall of the download, recycled or fabricated contacts, filter mismatches | **Known risk, widely reported by practitioners** | The repo's own analytics files warn against syndication used for MQL volume ([Analytics 03](../04-measurement-and-analytics/03-pipeline-analytics-and-slas.md)). |
| Consent and privacy obligations for purchased contacts | **Legal requirement, varies by region** | Confirm with whoever owns privacy for each market. |
| Pipeline per dollar from syndication versus other sources | **Unknown until measured** | Per vendor, per asset. |
| Validation thresholds, rejection rates, nurture lengths | **Unvalidated assumptions** | Planning defaults. |

---

## 1. Thesis

Content syndication goes wrong when its contacts are treated as hand-raisers. Someone who downloaded a report through a third-party site is, at most, **aware of one asset**; many do not remember doing it. Routing them to sales as MQLs wastes sales time and teaches sales to ignore marketing.

PB-25 uses syndication for what it can do: **put a strong asset in front of named accounts and roles you cannot reach organically**, then validate every contact, keep them in a **separate nurture lane**, and let them earn their way to sales through their own later behavior.

---

## 2. When to Choose PB-25

**Choose it when:**
- There is a genuinely useful asset (research, benchmark, guide) worth reading without a sales follow-up.
- The vendor can filter to your TAL or a tight ICP and will contractually commit to filters, consent capture, and replacement of invalid leads.
- Your MAP can run a separate nurture lane and the CRM can tag lead source precisely.

**Do not choose it when:**
- The goal is to hit an MQL number. That is the anti-pattern this playbook prevents.
- There is no TAL or ICP filter (you are buying general reach).
- You cannot validate leads before they enter the CRM.
- The vendor cannot show how consent was captured for each contact.

---

## 3. Required Inputs

- [ ] Asset with a clear point of view; ungated version available on your own site.
- [ ] Vendor contract: filters (TAL, titles, geos), consent capture method and record, lead delivery format, replacement policy for invalid leads, price per accepted lead, volume cap.
- [ ] Validation rules (§5) agreed with the vendor **before** launch.
- [ ] Separate lead source and lifecycle status for syndicated contacts (never auto-MQL).
- [ ] Nurture lane content (§7).
- [ ] Budget cap per vendor for the trial.

---

## 4. Architecture

```mermaid
flowchart LR
    subgraph VEND["Vendor Distribution"]
        V1["Asset promoted to\nfiltered audience"]
        V2["Contact downloads\nwith recorded consent"]
    end

    subgraph VAL["Validation Gate (before CRM)"]
        C1["Filter match:\nTAL, title, geo"]
        C2["Email and company\nverified, not freemail"]
        C3["Not duplicate,\nnot customer, not competitor"]
        C4["Consent record\npresent"]
    end

    REJ["Reject and request\nreplacement per contract"]

    subgraph LANE["Separate Syndication Lane"]
        N1["Day 0: asset + one finding\nfrom your own site"]
        N2["Days 7-45: value nurture\nno sales ask"]
        N3["Account-level ads if\naccount is on TAL"]
    end

    SIG{"Own behavior later?\nsite visit, reply,\nevent, pricing"}
    HR["Hand-raiser or MQA:\nroute per SOP 05 or PB-23"]
    STAY["Remain in nurture.\nNever routed on download alone"]

    V1 --> V2
    V2 --> C1
    C1 --> C2
    C2 --> C3
    C3 --> C4
    C4 -- "Pass" --> N1
    C4 -- "Fail" --> REJ
    N1 --> N2
    N1 --> N3
    N2 --> SIG
    N3 --> SIG
    SIG -- "Yes" --> HR
    SIG -- "No" --> STAY
```

---

## 5. Validation Rules (Planning Defaults)

| Check | Rule | Action on fail |
| :--- | :--- | :--- |
| Filter match | Company on TAL (or matches ICP filter); title in agreed list; geo in agreed list | Reject, request replacement |
| Identity | Business email that verifies; company domain matches company name | Reject |
| Duplicates | Not delivered by this or another vendor in the last 12 months | Reject (do not pay twice) |
| Exclusions | Not a customer, open opportunity, competitor, or employee | Reject |
| Consent | Consent record present and matches the market's rules | Reject; escalate if systemic |
| Recall spot check | Sample a small share by a short survey or call: "did you request this report?" | If recall is low, pause the vendor |

**Track rejection rate per vendor.** A high rejection rate or low recall is a reason to stop the vendor, not to loosen the rules.

---

## 6. Branch Logic

```mermaid
flowchart TD
    L["Delivered contact"] --> Q1{"Passes validation?"}
    Q1 -- "No" --> R["Reject, request replacement,\nlog reason by vendor"]
    Q1 -- "Yes" --> Q2{"Account on TAL?"}
    Q2 -- "Yes" --> T["TAL lane: nurture +\naccount ads + PB-23 score input"]
    Q2 -- "No, ICP fit" --> I["ICP lane: nurture only"]
    T --> Q3{"Own high-intent action\nwithin 45 days?"}
    I --> Q3
    Q3 -- "Yes" --> HR["Route as hand-raiser\nwith syndication context"]
    Q3 -- "Engaged, not high intent" --> KEEP["Continue nurture,\nadd to retargeting"]
    Q3 -- "No engagement" --> ARCH["Low-frequency list.\nNot reported as pipeline source"]
```

---

## 7. Nurture Lane Sequence

```mermaid
sequenceDiagram
    participant VND as Vendor
    participant VAL as Validation Service
    participant MAP as Email (MAP)
    participant ADS as Ads
    participant SDR as SDR
    VND->>VAL: Lead file daily
    VAL->>VAL: Apply validation rules
    VAL->>VND: Rejections with reasons
    VAL->>MAP: Accepted contacts, source = syndication
    MAP->>MAP: Day 0 email: asset + one finding, from a named person
    VAL->>ADS: TAL accounts to account-level ads
    MAP->>MAP: Days 7, 21, 35: value content, no ask
    MAP->>SDR: Only if own high-intent action occurs
    Note over MAP,SDR: Download alone never creates an SDR task
```

**Day 0 email:** from a named person, about one specific finding in the asset, with a link to the full version on your own site. Most recipients will not remember the vendor's form; the first job is recognition.

---

## 8. Hand-Raiser Path

- Syndicated contacts reach sales **only** after their own later high-intent action (pricing visit, demo request, event attendance, reply).
- TAL contacts also feed the account engagement score in [PB-23](./23-tiered-abm-orchestration-1to1-1tofew-1tomany.md); a syndicated download alone does not make an MQA.

---

## 9. Exclusions & Fatigue Controls

- Exclude customers, open opportunities, competitors, employees.
- One syndication asset per contact per quarter across vendors.
- Unsubscribes honored immediately and passed back to the vendor where the contract requires.

---

## 10. Measurement & Attribution Caveats

1. **Report syndication separately** from inbound leads in every dashboard.
2. **Primary metric per vendor:** SQOs and pipeline per 1,000 dollars spent within 120 days, from accepted contacts and their accounts.
3. **Account overlap:** a TAL account that later opens an opportunity may have been engaging elsewhere. Compare TAL accounts that received syndicated contacts with TAL accounts that did not (matched), before crediting syndication.
4. **Recall rate** and **rejection rate** are quality metrics; report them alongside pipeline.

---

## 11. Test Plan (Per Vendor)

1. **Trial:** one asset, one vendor, a capped number of accepted leads, TAL filter required.
2. **Weeks 1–4:** Track rejection rate, recall spot check, nurture engagement.
3. **Day 120 readout:** SQOs and pipeline per dollar versus your other creation channels.
4. **Decision:** keep (with the same rules), renegotiate filters, or stop the vendor.

---

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Enterprise TAL | TAL-only filter, small volumes, account-level ads; feed PB-23 scoring. |
| Mid-market | ICP filter plus strict validation; focus on nurture lane quality. |
| Regulated markets | Consent verification before acceptance; legal review of vendor process. |

---

## 13. Failure Modes

1. **Auto-routing downloads to sales as MQLs.**
2. **Paying for leads that fail filters** because rejection rules were not agreed up front.
3. **No consent records.** A legal risk, not just a quality issue.
4. **Duplicate payments** across vendors for the same contacts.
5. **Crediting syndication** with pipeline from accounts already engaged elsewhere.

---

## 14. Next Decision

Per vendor, after the trial: keep, renegotiate, or stop. Escalate to legal if consent records are missing or inconsistent.

---

## 15. YAML Spec

```yaml
playbook_id: "PB-25"
name: "Quality-Gated Content Syndication"
status: "ESTABLISHED"
version: "1.0.0"
autonomy_tier: { validation_routing: "L3_SUPERVISED_CLOSED_LOOP", vendor_budget: "L2_DRAFT_ONLY" }
validation:
  filter_match: ["tal_or_icp", "title_list", "geo_list"]
  identity: ["business_email_verified", "domain_matches_company"]
  duplicates_lookback_months: 12
  exclusions: ["customers", "open_opps", "competitors", "employees"]
  consent_record_required: true
  recall_spot_check: true
lifecycle:
  source: "content_syndication"
  auto_mql: false
  route_to_sales_only_on: ["pricing_visit", "demo_request", "event_attendance", "reply"]
nurture:
  days: [0, 7, 21, 35]
  day_0_from_named_person: true
measurement:
  primary: "sqo_and_pipeline_per_1000_usd_120d_by_vendor"
  quality: ["rejection_rate", "recall_rate"]
trial:
  accepted_lead_cap: null                  # REQUIRED before launch
```

---

## Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nNot applicable"]
    L2["Level 2: Advanced\nVendor trial + validation"]
    L3["Level 3: Expert\nVendor portfolio in PB-23"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Not recommended at Basic; build owned content first. | n/a | TAL and validation rules exist. |
| **2. Advanced** | Capped vendor trial with validation gate and separate nurture lane. | Vendor contract with replacement terms. | Vendor produces SQOs at acceptable cost. |
| **3. Expert** | Vendor portfolio feeding PB-23 scores with matched-account comparison. | ABM measurement. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

---

## Related Playbooks & Templates

- [PB-23: Tiered ABM Orchestration](./23-tiered-abm-orchestration-1to1-1tofew-1tomany.md) · [PB-02: Interactive Tool Magnet](./02-interactive-tool-magnet-to-retargeting-blitz.md) · [PB-12: High-Intent Page Recovery](./12-high-intent-page-abandonment-recovery.md)
- [Methodology 01: Dark Social & Zero-Click](../03-core-methodologies/01-dark-social-and-zero-click.md) (gated vs. ungated decision tree) · [Analytics 03: Pipeline Analytics & SLAs](../04-measurement-and-analytics/03-pipeline-analytics-and-slas.md) · [SOP 05: Lead Routing](../05-sops/05-lead-routing-and-speed-to-lead-sop.md)
- [Playbook Map](../PLAYBOOK-MAP.md)
