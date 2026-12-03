# Template 06: Marketing ↔ Sales Service Level Agreement (SLA)

| Agreement Metadata | Fill In |
| :--- | :--- |
| **Effective Period** | `[e.g., FY2026 Q3 — YYYY-MM-DD to YYYY-MM-DD]` |
| **Marketing Signatory** | `[Name, VP of Marketing / Head of Demand Generation]` |
| **Sales Signatory** | `[Name, VP of Sales / Head of Sales Development]` |
| **RevOps Arbiter (Neutral Owner)** | `[Name, Head of Revenue Operations]` |
| **Review Cadence** | `[Weekly Audit in Pipeline Council / Quarterly Formal Recalibration]` |

> **How to Use This Template:** Fill in the agreed-upon thresholds, review jointly in your QBR, and sign at the bottom. This SLA eliminates the perennial "Marketing sends junk leads" vs. "Sales never follows up" blame game by codifying exact lifecycle definitions, mutual commitments, speed-to-lead rules, and an objective dispute-resolution protocol.

---

## 1. Shared Lifecycle Stage Definitions (Single Source of Truth)

Both teams agree that CRM reports, compensation, and Pipeline Council scorecards strictly follow these definitions:

| Stage | Operational Definition | Automated / Entry Trigger | Exit Trigger | Owner |
| :--- | :--- | :--- | :--- | :---: |
| **1. Subscriber / Known Lead** | Any person in CRM who has opted into content, newsletter, or webinar without showing buying intent. | Content download, webinar reg, newsletter signup | Hits High-Intent / PQL trigger OR stays in nurture | Marketing |
| **2. Declared-Intent Lead (High-Intent MQL)** | An ICP-qualified buyer who **explicitly raises their hand** to evaluate the product or speak to Sales. *(We do NOT count generic ebook downloads as High-Intent MQLs.)* | Form submit on `Demo`, `Contact Sales`, `Pricing Request`, `High-Intent Chat` + passes ICP filter | Accepted by Sales (`SAL`), Recycled, or Disqualified within SLA | Marketing -> Sales |
| **3. Product-Qualified Lead (PQL)** *(if PLG)* | An ICP workspace/user demonstrating verified product adoption or buying threshold inside the product. | `[e.g., >= 5 active users, SSO attempt, paywall hit, or API key created]` | Accepted by Sales (`SAL`) or automated nurture | Product / Mktg -> Sales |
| **4. Sales Accepted Lead (SAL)** | A Declared-Intent Lead, PQL, or Signal-Routed Account that Sales verifies meets baseline ICP fit and commits to actively working (or has a booked discovery meeting). | Rep sets status `Accepted / Working` OR discovery meeting booked on calendar | Converts to `SQO` OR moves to `Recycled` / `Disqualified` | SDR / AE |
| **5. Sales Qualified Opportunity (SQO — Stage 1+)** | A verified sales opportunity created after a completed discovery call meeting minimum qualification criteria (`[e.g., SPICED / MEDDPICC: Verified ICP + Active Pain + Buying Role + Mutual Next Step]`). | AE creates Opportunity and passes Stage 1 validation criteria | Closed-Won or Closed-Lost | AE |
| **6. Recycled** | Valid ICP fit, but not buying right now (timing, contract lock-in, or unreachable after full cadence). | Mandatory Recycle Reason selected (`REC-01` to `REC-04`) | Returns to Marketing Nurture + Signal Monitoring | Marketing |
| **7. Disqualified (DQ)** | Fails baseline ICP criteria (too small, unsupported geo/tech, student, competitor, spam). | Mandatory DQ Reason selected (`DQ-01` to `DQ-06`) | Suppressed from Sales follow-up | RevOps / Automated |

---

## 2. Marketing's Commitments to Sales

Marketing commits to delivering **pipeline quality over vanity lead volume**:

1. **Quarterly Qualified Pipeline & SQO Commitment:**
   - Deliver **`[___]` Marketing-Sourced SQOs** representing **`$[___]` in Qualified Pipeline** for `[Quarter]`.
   - Deliver **`[___]` Tier-1 Declared-Intent Inbound Leads** meeting ICP Tier 1–2 criteria ([Template 01](./01-icp-and-buying-committee-canvas.md)).
2. **Quality Floor Guarantee:**
   - Maintain a **Declared-Intent -> SAL Accept Rate >= `[75%]`** (if rate drops below `[65%]` for 2 consecutive weeks, Marketing immediately tightens targeting/form qualification rather than pushing volume).
   - **Zero Gated-Content "MQL Spam":** Marketing will **never** route cold content downloads, webinar registrants, or newsletter subscribers into Tier-1 Sales queues as "MQLs."
3. **Context & Enablement Guarantee:**
   - Every routed lead includes real-time enriched firmographics, `Original Source`, `Most Recent Campaign`, `Self-Reported Attribution` verbatim, and page-visit context in Slack + CRM.
   - Publish a 1-page Campaign Battlecard in `#gtm-sales-enablement` **24 hours before** any major campaign launches ([SOP 02](../05-sops/02-campaign-launch-and-qa-sop.md)).
4. **ABX Air Cover Commitment:**
   - Deliver synchronized paid air cover, custom assets, and verified buying-committee signals for the agreed list of **`[___]` Tier-1 Strategic Target Accounts**.

---

## 3. Sales' Commitments to Marketing

Sales commits to **rapid, disciplined, multi-channel follow-up and structured feedback**:

### 3.1 Lead Follow-Up SLAs by Tier

| Lead / Signal Tier | First Touch SLA (Business Hours) | Off-Hours SLA | Disposition SLA (Accept / DQ / Recycle) | Mandatory Minimum Effort Before `REC-03 (No Response)` |
| :--- | :---: | :---: | :---: | :--- |
| **Tier 1: Declared-Intent Inbound** *(Demo / Pricing / Talk to Sales)* | **< 5 minutes** *(Unbooked)*<br/>**Instant** *(Booked Modal)* | Within **30 min** of next business day start (buyer local TZ) | **< 24 hours** to Accept/DQ;<br/>**< 10 business days** to SQO/Recycle | **8 touches over 10 business days** (min 3 calls, 3 personalized emails, 2 LinkedIn touches) |
| **Tier 2: PQL & Tier-1 Buying Signals** *(Paywall, Job Change, Pricing Surge)* | **< 2 hours** | By **10:00 AM** next business day | **< 48 hours** to Accept/DQ | **6 touches over 10 business days** (Email + Phone + LinkedIn) |
| **Tier 3: Warm Event / Webinar Attendees** *(ICP Verified)* | **< 24 hours** | Next business day EOD | **< 5 business days** | **4 value-led touches** over 10 business days |

### 3.2 Compliance & Hygiene Guarantees

1. **SLA Compliance Target:** Maintain **`>= 95%`** on-time first-touch compliance across all Tier-1 Declared-Intent leads.
2. **Automated Breach Re-Assignment Acceptance:** Both teams authorize RevOps to automatically re-assign unworked Tier-1 leads at **`T+15 minutes`** per [SOP 05: Lead Routing & Speed-to-Lead](../05-sops/05-lead-routing-and-speed-to-lead-sop.md).
3. **Mandatory Disposition & Notes:** 100% of Disqualified or Recycled leads must have a structured reason code (`DQ-01`–`DQ-06` or `REC-01`–`REC-04`) and a 1-sentence note. Blank rejections are invalid and reverted to the rep.
4. **No Cherry-Picking:** Reps must work all assigned ICP Tier 1–2 inbound leads regardless of brand recognition.
5. **Discovery Quality & Recording:** Record all discovery calls (Gong/Chorus) and capture competitor/incumbent + primary pain fields in CRM so Marketing can mine real buyer language.

---

## 4. Feedback & Dispute Resolution Protocol

Disagreements over lead quality, attribution credit, or SLA compliance are resolved using **objective data, not anecdotes**, through this 3-step protocol:

1. **Weekly Disposition Spot-Audit (RevOps — Every Monday):**
   - RevOps randomly audits **15 Disqualified/Recycled leads** and **all SLA-breached leads** from the prior week.
   - Findings are presented in the Tuesday Pipeline Council ([SOP 01](../05-sops/01-weekly-demand-operating-cadence.md)).
2. **Lead Quality Dispute Process:**
   - **If Sales disputes lead quality:** SDR Manager tags the specific CRM records with `Quality_Review_Flag` (minimum 5 examples showing a systemic pattern—never a single outlier). Head of Demand Gen audits targeting/form filters within **48 hours** and reports root cause + fix.
   - **If Marketing disputes premature rejection / missed SLA:** Head of Demand Gen flags records rejected without full cadence or valid DQ criteria. SDR Manager reviews call/email logs within **48 hours** and re-opens valid leads.
3. **Tie-Breaker Authority:**
   - **RevOps Lead** serves as neutral arbiter on data definitions, CRM hygiene, and attribution rules.
   - Unresolved structural disputes escalate to the **CRO** (or CEO) within 5 business days.

---

## 5. Quarterly Recalibration Rules

This SLA is a living operational contract. Automatically trigger a recalibration review during Week 11 QBR—or mid-quarter if any of the following conditions occur:

- [ ] **Capacity Imbalance:** Inbound Declared-Intent volume exceeds SDR/AE capacity by `> 25%` for 3 consecutive weeks (action: adjust ICP routing thresholds or expand AE/SDR pool).
- [ ] **ICP or Pricing Pivot:** Company launches a new product tier, changes minimum ACV, or shifts GTM motion ([Motion Selection Matrix](../02-gtm-motions/05-motion-selection-matrix.md)).
- [ ] **Persistent Conversion Shift:** Trailing 60-day `SAL -> SQO` or `SQO -> Closed-Won` rate shifts by `> ±20%` from plan assumptions.

---

## 6. Agreement Signatures

By signing below, Marketing, Sales, and RevOps commit to operating by the definitions, SLAs, and accountability standards in this document for `[Effective Quarter]`.

| Role | Printed Name | Signature / Approval | Date |
| :--- | :--- | :--- | :--- |
| **VP Marketing / Head of Demand Gen** | `[Name]` | `[Approved / Signed]` | `[YYYY-MM-DD]` |
| **VP Sales / Head of Sales** | `[Name]` | `[Approved / Signed]` | `[YYYY-MM-DD]` |
| **SDR Manager** | `[Name]` | `[Approved / Signed]` | `[YYYY-MM-DD]` |
| **Head of Revenue Operations** | `[Name]` | `[Approved / Signed]` | `[YYYY-MM-DD]` |

---

## Related Playbooks

- [Pipeline Analytics & SLAs](../04-measurement-and-analytics/03-pipeline-analytics-and-slas.md)
- [SOP 01: Weekly Demand Operating Cadence](../05-sops/01-weekly-demand-operating-cadence.md)
- [SOP 05: Lead Routing & Speed-to-Lead](../05-sops/05-lead-routing-and-speed-to-lead-sop.md)
- [Template 01: ICP & Buying Committee Canvas](./01-icp-and-buying-committee-canvas.md)
- [Template 02: Quarterly Demand Gen Plan](./02-quarterly-demand-gen-plan.md)
