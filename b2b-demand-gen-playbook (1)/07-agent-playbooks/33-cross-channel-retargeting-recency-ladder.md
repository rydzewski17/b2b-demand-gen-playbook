# `[ESTABLISHED]` PB-33: Cross-Channel Retargeting Recency Ladder (0–7 / 8–30 / 31–90 Days)

> **Playbook ID:** `PB-33` | **Lifecycle Status:** `ESTABLISHED`: the mechanics are documented by platforms or are standard practice. Every threshold is a planning default until your own data replaces it (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)) | **Category:** Video & Paid Social | **Entry Level:** Basic | **Funnel Stage:** Consideration → capture | **Best Fit Motions:** All | **Autonomy Tier:** `L3`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| Site retargeting audiences with configurable windows on Google, LinkedIn, Meta | **Established (platform-documented)** | Each platform documents membership duration and minimum sizes (LinkedIn: 300 matched members). |
| Recency matters for intent | **Established in practice** | Standard retargeting practice. |
| Incremental effect of retargeting | **Unknown until measured** | Retargeting often claims conversions that would happen anyway; holdout needed. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Thesis

Most retargeting shows one generic ad to every past visitor for 180 days. That wastes impressions on people who forgot you and under-serves people who were on the pricing page yesterday. PB-33 splits visitors by **recency and page intent** into three windows, each with its own message, offer, and cap, and stops after 90 days.

## 2. When to Choose PB-33

**Choose it when:**
- Steady site traffic.
- Tracking on at least Google and one social platform.
- At least two message types available: proof and offer.

**Do not choose it when:**
- Traffic too low to fill audiences (merge windows).
- No exclusions for customers.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Page intent classes (high: pricing, demo, compare; medium: product, solution; low: blog).
- [ ] Audience windows per platform.
- [ ] Creative per window.
- [ ] Exclusions synced daily.

## 4. Architecture

```mermaid
flowchart LR
    S0["Visitor by page intent
and recency"]
    S1["0-7 days high intent:
offer + objection answer"]
    S2["8-30 days:
proof and case studies"]
    S3["31-90 days:
low-frequency POV content"]
    S4["Expire at 90 days"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| High-intent visit, 0–7 days | pricing/demo/compare | Offer-led creative; hand over to PB-12 if abandoned form |
| Any product page, 8–30 days | No conversion | Proof creative |
| Any visit, 31–90 days | No conversion | One POV piece per 2 weeks |
| Conversion | Demo or trial | Remove from all windows |

## 6. Branch Logic

```mermaid
flowchart TD
    V["Past visitor"] --> Q1{"Converted?"}
    Q1 -- "Yes" --> X["Suppress all windows"]
    Q1 -- "No" --> Q2{"Days since\nlast visit?"}
    Q2 -- "0-7" --> W1["Window 1: offer\ncap 3 per 7 days"]
    Q2 -- "8-30" --> W2["Window 2: proof\ncap 2 per 7 days"]
    Q2 -- "31-90" --> W3["Window 3: POV\ncap 1 per 7 days"]
    Q2 -- "Over 90" --> E["Expire"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\n3 windows, 2 platforms"]
    L2["Level 2: Advanced\nIntent classes + holdout"]
    L3["Level 3: Expert\nAutomated matrix"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Three windows on Google display/YouTube and one social platform with distinct creative. | Pixel or tag on site; customer exclusion. | Audiences fill and creative is in place for each window. |
| **2. Advanced** | Page-intent classes inside each window; server-side tracking; daily exclusion sync; holdout on Window 3. | sGTM; CRM exclusion sync. | Holdout shows which windows add incremental conversions. |
| **3. Expert** | Recency × intent matrix automated across all platforms with per-person frequency caps; budgets shift to windows proven incremental. | Cross-platform audience sync; rules engine. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

Window 1 offers a specific next step matched to the page class; windows 2–3 offer proof that leads back to Window 1 behavior.

## 9. Exclusions & Fatigue Controls

- Customers, open opps, employees, job seekers (careers visitors).
- Visitors under a few seconds of dwell (accidental clicks).

## 10. Measurement & Attribution Caveats

1. Hold out a random share of each window to measure incremental conversions.
2. Report per-person frequency, not just per-platform.
3. Platform view-through conversions are directional.

## 11. Test Plan

1. Holdout 20% per window for 6 weeks.
2. Cut any window with no lift.

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Low traffic | Two windows: 0–30, 31–90. |
| Enterprise | Run at account level with LinkedIn company lists. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. One generic ad for 180 days.
2. Retargeting customers.
3. No caps across platforms.

## 14. Next Decision

- Keep windows with lift; cut or merge the rest.

## 15. YAML Spec

```yaml
playbook_id: PB-33
name: Cross-Channel Retargeting Recency Ladder (0–7 / 8–30 / 31–90 Days)
status: ESTABLISHED
version: 1.0.0
category: Video & Paid Social
entry_level: Basic
autonomy_tier: L3_SUPERVISED_CLOSED_LOOP
funnel_stage: Consideration → capture
triggers:
- signal: High-intent visit, 0–7 days
  rule: pricing/demo/compare
  action: Offer-led creative; hand over to PB-12 if abandoned form
- signal: Any product page, 8–30 days
  rule: No conversion
  action: Proof creative
- signal: Any visit, 31–90 days
  rule: No conversion
  action: One POV piece per 2 weeks
- signal: Conversion
  rule: Demo or trial
  action: Remove from all windows
levels:
  basic: Three windows on Google display/YouTube and one social platform with distinct creative.
  advanced: Page-intent classes inside each window; server-side tracking; daily exclusion sync; holdout on Window 3.
  expert: Recency × intent matrix automated across all platforms with per-person frequency caps; budgets shift to windows
    proven incremental.
exclusions:
- Customers, open opps, employees, job seekers (careers visitors).
- Visitors under a few seconds of dwell (accidental clicks).
measurement:
  primary: Hold out a random share of each window to measure incremental conversions.
```

---

## Related Playbooks & Templates

- [PB-12](./12-high-intent-page-abandonment-recovery.md) · [PB-01](./01-youtube-video-waterfall-to-handraiser.md) · [PB-34](./34-linkedin-document-ads-preview-gated.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
