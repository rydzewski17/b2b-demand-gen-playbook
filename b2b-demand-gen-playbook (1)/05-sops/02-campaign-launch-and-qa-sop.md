# SOP 02: Campaign Launch & QA

| Metadata | Details |
| :--- | :--- |
| **Document ID** | `SOP-02` |
| **Primary Owner** | Campaign Manager / Growth Marketing Lead |
| **Co-Owners** | RevOps Lead (Tracking & CRM), Paid Media Lead, SDR Manager (Sales Enablement) |
| **SLA Lead Time** | Minimum **5 business days** (Standard) / **10 business days** (Tier-1 Integrated Campaign) |
| **Last Reviewed** | `YYYY-MM-DD` (Update Quarterly) |
| **Core Objective** | Eliminate tracking leaks, broken routing, unaligned sales follow-up, and wasted ad spend by enforcing a zero-defect pre-launch QA gate and structured 30-day post-mortem. |

---

## 1. Purpose & Non-Negotiable Launch Rule

A campaign with broken UTM persistence, firing-disabled conversion APIs, or unbriefed SDRs destroys both paid media algorithms and buyer trust.

> **Hard Gate Rule:** **No campaign may go live without a signed-off End-to-End QA Test Record** proving that a real test submission flowed cleanly from Ad/URL -> Landing Page -> Form -> CRM Campaign Member -> Routing Queue -> Slack Alert -> Ad Platform Conversion Event.

---

## 2. End-to-End Launch Workflow

```mermaid
flowchart TD
    S1["1. Campaign Brief & Approval\n(T-10 to T-5 Days)"] --> S2["2. Asset Build & UTM/CRM Setup\n(T-5 to T-3 Days)"]
    S2 --> S3["3. Pixel/CAPI & Conversion QA\n(T-2 Days)"]
    S3 --> G1{"All QA Gates\nPassed?"}
    G1 -- "No (Fail)" --> FIX["Fix Defects & Re-Test\n(Log in QA Ticket)"]
    FIX --> S3
    G1 -- "Yes (Pass)" --> S4["4. Sales Enablement & Slack Alerts\n(T-1 Day)"]
    S4 --> S5["5. Launch & T+48h Verification\n(T-0 to T+2 Days)"]
    S5 --> S6["6. 30-Day Post-Mortem\n(T+30 Days)"]
```

---

## 3. Step-by-Step Operating Procedure

### Phase 1: Campaign Brief & Approval (`T-10` to `T-5` Business Days)
**Owner:** Campaign Manager | **Approver:** Head of Demand Gen

1. Complete the Campaign Brief containing:
   - **Objective & Motion:** Demand Creation (reach/engagement/content) vs. Demand Capture (demo/trial/consultation) vs. ABX Acceleration.
   - **Target Audience:** Exact ICP tier, job titles, firmographics, and suppression lists (existing customers, open opps, competitors).
   - **Offer & Messaging Angle:** Core pain point, value proposition, CTA, and proof points aligned to [Messaging & Category Design](../01-foundations/03-messaging-category-design.md).
   - **Budget, Forecast & Kill Criteria:** Total spend, expected leading indicators (CTR, LP CVR), target pipeline/SQO goal, and stop-loss condition.
2. Submit brief for Head of Demand Gen sign-off at least 5 business days before launch.
3. Open a RevOps Launch Ticket (`CAMPAIGN-QA`) linking the approved brief and target launch date.

---

### Phase 2: UTM & CRM Campaign Hierarchy Setup (`T-5` to `T-3` Business Days)
**Owner:** RevOps Lead + Campaign Manager

1. **Generate Standardized UTMs:** Build all destination URLs using [Template 05: UTM & Campaign Taxonomy](../06-templates/05-utm-and-campaign-taxonomy.md).
   - Strictly lowercase, hyphens (`-`) only, zero spaces or special characters.
   - Verify `utm_source`, `utm_medium`, `utm_campaign`, `utm_content`, and `utm_term` match the master lookup sheet.
2. **Create CRM Campaign Hierarchy:**
   - **Parent Campaign:** Integrated initiative (e.g., `2026-Q2-SOC2-Automation-Launch`).
   - **Child Campaigns:** One per channel/motion (e.g., `2026-Q2-SOC2-LinkedIn-Paid`, `2026-Q2-SOC2-Google-Search`, `2026-Q2-SOC2-Webinar`).
   - Populate `Campaign Type`, `Start Date`, `End Date`, `Budgeted Cost`, and `Funnel Stage (Creation vs. Capture)`.
3. **Configure Member Statuses:** Standardize statuses (`Sent`, `Clicked`, `Registered`, `Attended`, `Engaged`, `Demo Requested`) and mark only meaningful engagement statuses as `Responded = True`.
4. **Verify Hidden Form Fields & Cookie Persistence:** Confirm that first-touch and last-touch UTMs, `gclid`, `li_fat_id`, `fbclid`, and Self-Reported Attribution (`How did you hear about us?`) persist across multi-page sessions and map to CRM Lead/Contact fields.

---

### Phase 3: Pixel, CAPI & Conversion Tracking QA (`T-2` Business Days)
**Owner:** RevOps Lead + Paid Media Lead

Execute a **live end-to-end test** in an incognito browser using a clearly tagged test email (`qa+campaignname-YYYYMMDD@yourdomain.com`):

#### Pre-Launch Tracking & Technical QA Checklist

- [ ] **Landing Page Experience:** Loads in `< 2.5s` on desktop and mobile; zero broken images, typos, or console errors; clear above-the-fold headline and CTA.
- [ ] **Consent & Privacy Compliance:** Cookie banner respects GDPR/CCPA opt-out; privacy policy link functional.
- [ ] **Client-Side Pixels Verified:** Google Tag Manager Preview, LinkedIn Insight Tag Helper, and Meta Pixel Helper confirm pageview and conversion events fire **once** (no double-firing).
- [ ] **Server-Side / CAPI & Offline Conversions Verified:** Test event received in Google Enhanced Conversions / LinkedIn CAPI / Meta Events Manager with Event Match Quality / Deduplication ID (`event_id`) confirmed.
- [ ] **UTM Persistence Tested:** Click test URL with full UTMs -> navigate to a second page -> return to form -> submit -> confirm all 5 UTM fields + Click IDs populated accurately in CRM.
- [ ] **Self-Reported Attribution (SRA) Present:** On all high-intent demo/contact forms, verify open-text `"How did you hear about us?"` field is visible and mapped to CRM.
- [ ] **CRM Campaign Association:** Test record automatically added to the exact Child Campaign with the correct `Member Status`.
- [ ] **Enrichment & Routing Verified:** Test record runs through enrichment waterfall and lands with the intended test owner/queue per [SOP 05: Lead Routing & Speed-to-Lead](./05-lead-routing-and-speed-to-lead-sop.md).
- [ ] **Confirmation & Auto-Responder:** Thank-you page displays calendar scheduler (if high-intent) or asset download immediately; confirmation email delivers with valid links and proper DKIM/SPF alignment.
- [ ] **Test Record Cleanup:** After QA sign-off, mark test record as `Test / Internal` and exclude from reporting dashboards.

---

### Phase 4: Sales Enablement & Slack Alerts (`T-1` Business Day)
**Owner:** Campaign Manager + SDR Manager / PMM

Never surprise Sales with inbound replies or demo requests from an unfamiliar campaign.

1. **Publish 1-Page Campaign Battlecard** in `#gtm-sales-enablement` and CRM Campaign description:
   - What the buyer just saw/clicked (include ad creative screenshots and landing page URL).
   - Core pain point & tailored discovery opener (2–3 sentences).
   - Recommended follow-up sequence name in Sales Engagement Platform (Outreach / Salesloft / Apollo).
   - Expected objections & talk tracks.
2. **Configure Real-Time Slack Alerts:**
   - Route high-intent conversions (`Demo / Pricing / Trial`) to `#inbound-hot-leads` with: Lead Name, Title, Company, Employee Count, Tech Stack, Campaign Name, SRA Verbatim, and direct CRM Link.
   - Route Tier-1 Target Account ad/content engagements to `#abx-account-signals` tagging the Account Owner.
3. **Confirm SDR/AE Capacity:** Verify SDR Manager has acknowledged expected lead volume and staffed coverage for launch week.

---

### Phase 5: Launch Execution & `T+48h` Verification (`T-0` to `T+2` Days)
**Owner:** Paid Media Lead + Campaign Manager

1. **T-0 (Launch):** Activate ad sets, email sends, or syndication drops. Post launch announcement in `#demand-gen-ops`.
2. **T+4 Hours Sanity Check:**
   - Confirm ad impressions are serving (no ad disapprovals or billing holds).
   - Confirm daily spend pacing is not running away due to broad-match or audience expansion misconfiguration.
   - Verify audience exclusions (Audience Expansion / LinkedIn Audience Network disabled unless explicitly tested).
3. **T+24 Hours Data Integrity Check:**
   - Verify real production leads have clean UTMs, zero blank `Lead Source` fields, and 100% CRM Campaign attribution.
   - Spot-check actual Speed-to-Lead on the first 5 conversions.
4. **T+48 Hours Early-Signal Check:**
   - Check landing page bounce rate, form start-to-submit rate, and ad CTR vs. baseline.
   - Confirm with SDR Manager that lead quality matches ICP expectations (flag off-ICP titles immediately to tighten targeting).

---

### Phase 6: 30-Day Campaign Post-Mortem (`T+30` Days)
**Owner:** Campaign Manager | **Reviewers:** Head of Demand Gen, RevOps, SDR Manager

Complete a 1-page Campaign Post-Mortem and share in the Monthly Demand Review:

| Metric Category | Target | 30-Day Actual | Variance | Notes / Root Cause |
| :--- | :---: | :---: | :---: | :--- |
| **Total Spend ($)** | `$___` | `$___` | `___%` | Media + creative + tooling |
| **Target Account Reach / Impressions** | `___` | `___` | `___%` | % of ICP TAM reached |
| **Declared-Intent Conversions (#)** | `___` | `___` | `___%` | Demo / Trial / Consultation |
| **SALs Accepted (# / Accept Rate %)** | `___ / ___%` | `___ / ___%` | `___%` | Sales quality validation |
| **SQOs & Pipeline Created (# / $)** | `___ / $___` | `___ / $___` | `___%` | Direct + influenced + SRA |
| **Cost per SQO / Pipeline-to-Spend** | `$___ / ___x` | `$___ / ___x` | `___%` | Blended efficiency |

**Post-Mortem Decisions (Required):**
- **What worked (Keep/Scale):** Top 1–2 creatives, audiences, or landing page elements to promote to evergreen.
- **What broke (Fix):** Any QA misses, targeting drift, or sales handoff friction.
- **Action Items:** Updates to targeting exclusions, creative matrix, or SOP checklists.

---

## 4. Rollback & Emergency Escalation Protocol

| Defect Detected Post-Launch | Action Required | Escalation Owner | Time-to-Fix SLA |
| :--- | :--- | :--- | :---: |
| Broken landing page / 404 / non-submitting form | **Immediately pause all paid ad sets** pointing to the URL; notify `#demand-gen-ops`. | Paid Media Lead + Web Owner | **< 30 minutes** |
| Missing UTMs or broken CRM sync | Keep creation ads live if page works; pause high-CPC capture if routing is broken; backfill leads via form CSV export. | RevOps Lead | **< 2 hours** |
| >40% off-ICP leads (students, competitors, <25 emp) | Audit ad targeting, disable Audience Expansion/Search Partners, add negative keywords/exclusions immediately. | Paid Media Lead | **< 4 hours** |
| Unworked inbound leads piling up (>15 min SLA breach) | Escalate to SDR Manager + VP Sales; activate backup round-robin pool. | RevOps + SDR Manager | **< 1 hour** |

---

## Related Playbooks

- [Paid Media Architecture](../03-core-methodologies/04-paid-media-architecture.md)
- [CRO & Conversion Architecture](../03-core-methodologies/06-cro-and-conversion-architecture.md)
- [Hybrid Attribution Framework](../04-measurement-and-analytics/01-hybrid-attribution-framework.md)
- [SOP 01: Weekly Demand Operating Cadence](./01-weekly-demand-operating-cadence.md)
- [SOP 04: Paid Creative Testing](./04-paid-creative-testing-sop.md)
- [SOP 05: Lead Routing & Speed-to-Lead](./05-lead-routing-and-speed-to-lead-sop.md)
- [Template 05: UTM & Campaign Taxonomy](../06-templates/05-utm-and-campaign-taxonomy.md)
