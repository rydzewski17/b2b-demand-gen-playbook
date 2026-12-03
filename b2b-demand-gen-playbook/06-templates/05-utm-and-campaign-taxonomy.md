# Template 05: UTM, CRM Campaign & Attribution Taxonomy Specification

| Document Metadata | Fill In |
| :--- | :--- |
| **Document Owner (DRI)** | `[RevOps Lead + Head of Demand Generation]` |
| **Applies To** | `[All Paid Media, Organic Social, Email, Events, Outbound, Partner & PR Links]` |
| **CRM / MAP Stack** | `[e.g., Salesforce + HubSpot / Marketo + GA4 / Warehouse]` |
| **Version / Effective Date** | `[v2.0 — YYYY-MM-DD]` |
| **Enforcement Gate** | `[Enforced via SOP 02: Campaign Launch & QA before any campaign ships]` |

> **How to Use This Template:** Adopt this specification as your organization's single source of truth for tracking hygiene. Clean attribution is impossible if one person writes `LinkedIn`, another writes `linkedin-paid`, and a third writes `li_ads`. Lock down allowed picklist values in your UTM builder sheet and CRM.

---

## 1. Universal UTM Formatting Rules (Non-Negotiable)

1. **Strictly Lowercase:** Always use lowercase (`linkedin`, never `LinkedIn` or `LINKEDIN`). Analytics tools are case-sensitive.
2. **Hyphens Only (`-`), Never Spaces or Plus Signs:** Use hyphens inside values (`paid-social`, `soc2-audit-guide`). Use underscores (`_`) **only** to delimit structured key-value tokens inside `utm_content` if needed.
3. **Zero PII in URLs:** Never pass email addresses, names, or phone numbers in UTM parameters (violates GA4/privacy policies).
4. **Never Use UTMs on Internal Website Links:** Adding UTMs to internal nav/CTA buttons overwrites the visitor's true original session source.
5. **Preserve First-Touch AND Last-Touch:** Store `utm_*_first_touch` (write-once, never overwrite) alongside `utm_*_most_recent` (overwrite on every new conversion) in CRM.

---

## 2. Standardized UTM Parameter Specification

| Parameter | Required? | Governance Rule | Format / Naming Convention | Concrete Examples |
| :--- | :---: | :--- | :--- | :--- |
| **`utm_source`** | **Yes** | Exact platform, publisher, or vendor sending traffic | Single lowercase canonical name from Controlled Picklist (Section 2.1) | `google`, `linkedin`, `meta`, `g2`, `youtube`, `newsletter-tldr`, `podcast-exitfive`, `partner-aws` |
| **`utm_medium`** | **Yes** | High-level channel category (maps directly to Channel Grouping) | Controlled Picklist ONLY (Section 2.1) | `paid-search`, `paid-social`, `organic-social`, `email`, `display`, `review-site`, `partner`, `direct-mail`, `event`, `sponsorship` |
| **`utm_campaign`** | **Yes** | Ties directly to CRM Campaign / Initiative | `[YYYY-Q#]-[motion]-[geo]-[initiative]` | `2026-q3-capture-na-nonbrand-soc2`<br/>`2026-q3-creation-global-exec-tla`<br/>`2026-q3-abx-na-fintech-blitz` |
| **`utm_content`** | **Yes (Paid)** | Identifies exact creative angle, hook, format, and version (powers [SOP 04](../05-sops/04-paid-creative-testing-sop.md)) | `[angle]_[hook]_[format]_[version]` | `audit-speed_62pct-stat_carousel_v2`<br/>`ceo-pov_legacy-pain_tla-video_v1`<br/>`pricing-cta_demo-card_static_v1` |
| **`utm_term`** | **Conditional** | Paid search keyword / match type OR paid social audience segment | Search: `{keyword}` dynamic macro<br/>Social: `[tier]-[persona]-[audience]` | Search: `soc2-automation-software`<br/>Social: `t1-ciso-retargeting-90d` |

### 2.1 Controlled Picklist: Allowed `utm_medium` × `utm_source` Pairs

| Official Channel Grouping | Allowed `utm_medium` | Allowed `utm_source` Values |
| :--- | :--- | :--- |
| **Paid Search** | `paid-search` | `google`, `bing` |
| **Paid Social** | `paid-social` | `linkedin`, `meta`, `reddit`, `x`, `tiktok` |
| **Paid Video / CTV** | `paid-video` | `youtube`, `connected-tv`, `vimeo` |
| **Display / Programmatic / ABX** | `display` | `6sense`, `demandbase`, `rollworks`, `stackadapt`, `gdn` |
| **Review & Intent Sites** | `review-site` | `g2`, `gartner`, `capterra`, `trustradius` |
| **Organic Social (Exec & Brand)** | `organic-social` | `linkedin-brand`, `linkedin-exec-[initials]`, `x-brand`, `youtube-organic` |
| **Owned Email & Lifecycle** | `email` | `hubspot`, `marketo`, `customerio`, `newsletter-owned` |
| **Outbound Sales Sequences** | `outbound` | `outreach`, `salesloft`, `apollo`, `clay-sdr` |
| **Sponsorships / Media** | `sponsorship` | `podcast-[name]`, `newsletter-[name]`, `community-[name]`, `creator-[name]` |
| **Events & Field** | `event` | `webinar`, `conference-[name]`, `exec-dinner`, `workshop` |
| **Direct Mail / Gifting** | `direct-mail` | `sendoso`, `reachdesk`, `postal`, `qr-mailer` |
| **Partners & Affiliates** | `partner` | `partner-[company]`, `affiliate-[name]` |

### 2.2 Canonical URL Examples

- **LinkedIn Thought Leader Ad (Demand Creation):**
  `https://example.com/benchmarks/soc2-2026?utm_source=linkedin&utm_medium=paid-social&utm_campaign=2026-q3-creation-na-exec-tla&utm_content=audit-speed_ceo-pov_tla-video_v1&utm_term=t1-vp-sec-cold`
- **Google Non-Brand Search (Demand Capture):**
  `https://example.com/demo?utm_source=google&utm_medium=paid-search&utm_campaign=2026-q3-capture-na-nonbrand-compliance&utm_content=roi-proof_rsa_v2&utm_term={keyword}`
- **Direct Mail QR Code (Tier-1 ABX):**
  `https://example.com/acme-briefing?utm_source=sendoso&utm_medium=direct-mail&utm_campaign=2026-q3-abx-na-fintech-blitz&utm_content=benchmark-book_qr_v1&utm_term=t1-economic-buyer`

---

## 3. CRM Campaign Hierarchy & Member Status Standards

### Parent -> Child Architecture

```mermaid
flowchart TD
    P["Parent Campaign (Initiative)\n2026-Q3-Global-SOC2-Benchmark"] --> C1["Child: Paid Social\n2026-Q3-SOC2-LinkedIn-Paid"]
    P --> C2["Child: Paid Search\n2026-Q3-SOC2-Google-Search"]
    P --> C3["Child: Live Webinar\n2026-Q3-SOC2-Webinar-Launch"]
    P --> C4["Child: ABX Outbound\n2026-Q3-SOC2-Signal-Outbound"]
```

- **Parent Campaign:** Tracks rolled-up budget, total influenced pipeline, and executive theme performance across channels.
- **Child Campaign:** One per distinct channel/tactic. **All** Leads/Contacts and platform media spend live on Child Campaigns (never attach members directly to a Parent Campaign).

### Standardized CRM Campaign Types & Member Status Progression

*Only statuses marked **`Responded = Yes`** receive Multi-Touch Attribution credit (prevents "Email Sent" or "Invited" from stealing pipeline credit).*

| CRM Campaign Type | Funnel Stage | Member Status Progression (Ordered) | `Responded = Yes` Statuses | Attribution Weighting Tier |
| :--- | :---: | :--- | :--- | :---: |
| **Website — Declared Intent** | Capture | `Submitted` -> `Meeting Booked` -> `Meeting Held` | `Submitted`, `Meeting Booked`, `Meeting Held` | **High (Primary Conversion)** |
| **Paid Search / Review Site** | Capture | `Clicked` -> `Converted (Demo/Trial)` | `Converted (Demo/Trial)` | **High (Primary Conversion)** |
| **Paid Social — Demand Creation** | Creation | `Engaged` -> `Content Viewed` -> `Demo Requested` | `Content Viewed`, `Demo Requested` | **Medium (Influenced / First-Touch)** |
| **Webinar / Virtual Event** | Creation / Mid | `Invited` -> `Registered` -> `Attended` -> `Attended + Demo Req` | `Attended`, `Attended + Demo Req` | **Medium (Must Attend)** |
| **Field Event / Exec Dinner** | ABX / Creation | `Invited` -> `Registered` -> `Attended` -> `Booth Demo / 1:1` | `Attended`, `Booth Demo / 1:1` | **High (Exec Dinner / 1:1)** |
| **Content / Interactive Tool** | Creation / Mid | `Visited` -> `Completed / Downloaded` | `Completed / Downloaded` | **Low–Medium** |
| **Direct Mail / Gifting** | ABX | `Shipped` -> `Delivered` -> `QR Scanned / Replied` | `QR Scanned / Replied` | **Medium–High** |
| **Signal-Based Outbound** | ABX / Outbound | `Enrolled` -> `Replied (Neutral)` -> `Replied (Positive)` -> `Meeting Booked` | `Replied (Positive)`, `Meeting Booked` | **High (Outbound Sourced)** |

---

## 4. Self-Reported Attribution (SRA) Normalization Lookup Table

Capture an **open-text** field (`"How did you hear about us?"`) on every high-intent demo, contact, and signup form. Never replace open-text with a dropdown (buyers blindly click the first option). Normalize raw text weekly via CRM workflow/LLM/regex into canonical **SRA Buckets** for hybrid attribution reporting ([Hybrid Attribution Framework](../04-measurement-and-analytics/01-hybrid-attribution-framework.md)).

| Canonical SRA Bucket | Demand Motion | Example Raw Buyer Verbatims (Triggers / Keywords) | Reporting Roll-Up |
| :--- | :---: | :--- | :--- |
| **`SRA — Organic LinkedIn / Exec Brand`** | Creation (Dark Social) | `"Saw [CEO Name]'s post on LinkedIn"`, `"LinkedIn feed"`, `"Followed your VP of Eng on LI"` | Dark Social / Brand |
| **`SRA — Peer / Word of Mouth / Referral`** | Creation (Dark Social) | `"Colleague recommended"`, `"Used at my previous company"`, `"Friend in RevOps"`, `"Investor / VC intro"` | Word of Mouth / Dark Social |
| **`SRA — Niche Community / Slack`** | Creation (Dark Social) | `"Pavilion Slack"`, `"RevGenius"`, `"Wiz/Security Slack group"`, `"Reddit r/devops"` | Dark Social / Community |
| **`SRA — Podcast / Newsletter / Media`** | Creation | `"Heard you on [Podcast Name]"`, `"TLDR newsletter"`, `"Sponsor read on YouTube"` | Content & Sponsorships |
| **`SRA — Google / Organic Search / AI Search`** | Capture | `"Googled SOC 2 automation"`, `"ChatGPT recommended you"`, `"Perplexity search"`, `"Read your blog"` | Search & AI Discovery |
| **`SRA — Paid Ads (LinkedIn / Meta / YouTube)`** | Creation / Capture | `"Saw your LinkedIn ad"`, `"Comparison ad on Instagram"`, `"YouTube pre-roll"` | Paid Media |
| **`SRA — Review Site / Analyst`** | Capture | `"G2 grid"`, `"Gartner Magic Quadrant"`, `"Comparing alternatives on TrustRadius"` | Review / Analyst |
| **`SRA — Event / Conference / Webinar`** | Creation / ABX | `"Met your team at SaaStr"`, `"Attended your compliance webinar"`, `"CISO dinner"` | Events & Field |
| **`SRA — Outbound / Sales / Direct Mail`** | Outbound / ABX | `"[SDR Name] emailed me"`, `"Got your benchmark book in the mail"`, `"Cold call"` | Outbound / ABX |
| **`SRA — Unusable / Blank`** | N/A | `"N/A"`, `"internet"`, `"asdf"`, blank | Exclude from SRA % denominator |

---

## 5. Taxonomy Governance Checklist

- [ ] Master UTM Builder spreadsheet (with dropdown validation locked to Section 2.1) is bookmarked in `#demand-gen-ops`.
- [ ] CRM Campaign naming convention enforced via validation rule or templated creation flow.
- [ ] Automated weekly SRA normalization job runs every Monday morning prior to Pipeline Council pre-read.
- [ ] Quarterly audit strips deprecated channels, merges rogue UTM typos, and updates controlled picklists.

---

## Related Playbooks

- [Hybrid Attribution Framework](../04-measurement-and-analytics/01-hybrid-attribution-framework.md)
- [Dark Social & Zero-Click Marketing](../03-core-methodologies/01-dark-social-and-zero-click.md)
- [Paid Media Architecture](../03-core-methodologies/04-paid-media-architecture.md)
- [SOP 02: Campaign Launch & QA](../05-sops/02-campaign-launch-and-qa-sop.md)
- [SOP 04: Paid Creative Testing](../05-sops/04-paid-creative-testing-sop.md)
- [Template 04: Experiment Brief & Log](./04-experiment-brief-and-log.md)
