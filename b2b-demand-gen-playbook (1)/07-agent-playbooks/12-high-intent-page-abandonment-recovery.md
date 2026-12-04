# `[ESTABLISHED]` PB-12: High-Intent Page Abandonment → Objection-Matched Recovery Waterfall

> **Playbook ID:** `PB-12` | **Lifecycle Status:** `ESTABLISHED`: site retargeting and visitor-intent routing are standard practice. Every threshold here is a planning default until your data replaces it (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)). | **Funnel Stage:** Capture / late consideration | **Best Fit Motions:** Mid-Market Sales-Led, High-Velocity SMB, PLG/PLS | **Autonomy Tier:** `L3` (audience hygiene, pacing, and creative rotation run automatically; human approval for any outreach copy, new offers, or pricing claims) | **Category:** Search & Paid Capture | **Entry Level:** Basic

---

## 0. Evidence Basis

| Layer | Status | Basis |
| :--- | :--- | :--- |
| Site-visitor retargeting on Google, LinkedIn, and Meta | **Established (platform-documented)** | Each platform documents website audiences and their minimum sizes. Verify current minimums in each account. |
| Routing known high-intent visitors to sales | **Established in practice** | Standard inbound and RevOps practice; see [SOP 05](../05-sops/05-lead-routing-and-speed-to-lead-sop.md). |
| Matching retargeting messages to the page that was abandoned | **Established in practice** | Message-match principle in [Methodology 10](../03-core-methodologies/10-landing-pages-tracking-and-message-match.md). |
| Recovery lift over visitors who would return anyway | **Unknown until measured** | High-intent visitors have a high natural return rate. Only a holdout (§10) shows incremental value. |
| Dwell thresholds, windows, caps, and budget split | **Unvalidated assumptions** | Planning defaults. |

---

## 1. Thesis

The pricing, demo, and comparison pages are where buyers ask commercial questions. Most visitors to those pages leave without submitting a form. They have **already declared category interest by behavior**, but they hit an objection: price uncertainty, effort to evaluate, risk of switching, or simply bad timing.

PB-12 treats each abandoned page as a statement of **which objection stopped the buyer**, then answers that objection in the channels where the buyer is reachable. It does not repeat "Book a demo" at someone who just chose not to book a demo.

---

## 2. When to Choose PB-12

**Choose it when:**
- Pricing, demo, or comparison pages receive steady traffic (enough to build platform audiences above their minimum sizes).
- The site has (or can add) server-side tracking and a page-level event for each high-intent page.
- You can produce at least one objection-answering asset per page type (pricing FAQ, short tour, honest comparison).
- Sales can accept a same-business-day account task for Tier 1 and Tier 2 visitors.

**Do not choose it when:**
- High-intent page traffic is too small to fill a retargeting audience. Fix capture first with [PB-05](./05-google-search-intent-ladder-and-rlsa-loop.md).
- Most pricing-page traffic is existing customers (check with CRM match). Route that traffic to [PB-14](./14-customer-expansion-and-cross-sell-waterfall.md) instead.
- You cannot honor privacy and consent rules for identifying visitors in your markets. Run anonymous retargeting only.

---

## 3. Required Inputs (Pre-Flight Gate)

- [ ] Page inventory with intent class: `pricing`, `demo_request`, `comparison`, `security_trust`, `integration_detail`.
- [ ] Server-side events: `hi_page_view`, `hi_page_dwell_30s`, `form_started`, `form_submitted`, with page class attached.
- [ ] Consent and privacy rules per region, reviewed by whoever owns them (see the form-abandon rule in §5).
- [ ] CRM exclusions: customers, open opportunities, employees, competitors, careers-page and support-page visitors.
- [ ] One approved objection asset per page class, with `claim_id` on every number.
- [ ] Account identification method (if any) and its known accuracy. Treat reverse-IP matches as probabilistic.
- [ ] Sales owner for Tier 1/2 account tasks and a written rule that outreach never cites the page visit.

---

## 4. Architecture

```mermaid
flowchart LR
    subgraph IN["Ingress: High-Intent Pages"]
        P1["/pricing\nDwell 30s or more"]
        P2["/demo\nForm viewed, not submitted"]
        P3["/compare/*\nComparison page read"]
    end

    subgraph ID["Identity Resolution"]
        K["Known contact\n(cookie or CRM match)"]
        A["Account identified only\n(probabilistic match)"]
        N["Fully anonymous"]
    end

    subgraph REC["Objection-Matched Recovery (14 days)"]
        R1["Pricing objection:\nPlain pricing FAQ + ROI worksheet"]
        R2["Effort objection:\n3-minute ungated tour"]
        R3["Risk objection:\nHonest comparison + migration plan"]
    end

    HR["Hand-Raiser:\nWorking session or\npricing walkthrough"]

    P1 --> K
    P2 --> K
    P3 --> K
    P1 --> A
    P1 --> N
    K --> R1
    A --> R2
    N --> R3
    R1 --> HR
    R2 --> HR
    R3 --> HR
```

The page class decides the **message**. The identity level decides the **channel**. Every visitor gets the message for the page they abandoned; only the channels change.

---

## 5. Audiences, Triggers & Thresholds

| Audience | Trigger | Window | Notes |
| :--- | :--- | :--- | :--- |
| `HI_PRICING_7D` | `/pricing` with dwell of 30s or more, or 2 or more pricing sessions | 7 days for paid, 14 days for email | Exclude visitors who also viewed `/support` or logged into the app (likely customers). |
| `HI_DEMO_ABANDON_7D` | `/demo` viewed and no `form_submitted` | 7 days | Do not capture partially typed form fields unless your consent notice and jurisdiction explicitly permit it. Otherwise treat as anonymous. |
| `HI_COMPARE_14D` | `/compare/*` read past 50% scroll | 14 days | Tag the competitor slug so the comparison asset matches. |
| `HI_KNOWN` | Any of the above plus a known contact | 14 days | Email and sales task allowed. |
| `HI_ACCOUNT_T12` | Any of the above, account identified, Tier 1 or 2 | 14 days | Account-level ads and a research task, never contact-level outreach that cites the visit. |

**Platform-dependent:** Website audiences on LinkedIn must reach the platform's minimum (300 matched members at the time of writing) before ads deliver. Google and Meta have their own minimums. If an audience is below minimum, merge page classes rather than lowering the dwell threshold.

---

## 6. Branch Logic

```mermaid
flowchart TD
    V["High-intent page abandoned"] --> Q1{"Known contact?"}
    Q1 -- "Yes" --> Q2{"ICP Tier 1 or 2?"}
    Q2 -- "Yes" --> B1["Branch 1: Known, Tier 1-2\nSales task same business day\n+ objection email + paid"]
    Q2 -- "No" --> B2["Branch 2: Known, other tier\nObjection email sequence\n+ paid, no sales task"]
    Q1 -- "No" --> Q3{"Account identified\nas Tier 1 or 2?"}
    Q3 -- "Yes" --> B3["Branch 3: Account only\nAccount-level LinkedIn\n+ SDR research, no visit mention"]
    Q3 -- "No" --> B4["Branch 4: Anonymous\nPaid retargeting only\n14 days, capped"]
    B1 --> Q4{"Hand-raiser within 14 days?"}
    B2 --> Q4
    B3 --> Q4
    B4 --> Q4
    Q4 -- "Yes" --> HO["Suppress recovery ads\nRoute per SOP 05"]
    Q4 -- "No" --> NU["Expire to 45-day\nlow-frequency nurture"]
```

- **Branch 1 (known, Tier 1–2):** Same-business-day sales task with the page class and the matching asset attached. The opener references the buyer's likely question (pricing structure, evaluation effort, migration), never the visit. Email Day 0 sends the objection asset. Paid retargeting runs the same objection message.
- **Branch 2 (known, other tiers):** Email and paid only. No sales task, so sales capacity stays on Tier 1–2.
- **Branch 3 (account only):** The identity is probabilistic. Use account-level LinkedIn ads with the objection message, and give the SDR an account research task. Contacting a named person based on an IP match is both creepy and often wrong.
- **Branch 4 (anonymous):** Paid retargeting with the objection asset, capped, for 14 days.
- **Exit:** A hand-raise suppresses all recovery ads and routes per [SOP 05](../05-sops/05-lead-routing-and-speed-to-lead-sop.md). No hand-raise after 14 days moves the visitor into low-frequency nurture. A return visit to a high-intent page restarts the branch once; a third visit escalates Tier 1–2 accounts to a human review.

---

## 7. Asset & Message Sequence

| Day | Page class: pricing | Page class: demo abandon | Page class: comparison |
| :--- | :--- | :--- | :--- |
| **0–2** | "How pricing works" FAQ with real tiers or ranges (only what is published) | 3-minute ungated product tour | Honest comparison: where each option fits |
| **3–7** | ROI worksheet the buyer fills in themselves | Short clip answering the top setup or security question | Migration plan outline with effort estimate (approved `claim_id`) |
| **8–14** | Offer: 20-minute pricing walkthrough for their scope | Offer: working session on their use case | Offer: switch assessment |

**Message rule:** The first touch answers the question. The second touch removes effort. Only the third touch asks for a meeting.

```mermaid
sequenceDiagram
    participant WEB as Website (sGTM)
    participant CDP as Audience Builder
    participant ADS as Paid Channels
    participant MAP as Email (MAP)
    participant SDR as SDR / AE
    WEB->>CDP: hi_page_dwell_30s with page_class
    CDP->>CDP: Apply exclusions and tier lookup
    CDP->>ADS: Add to page-class audience
    alt Known contact
        CDP->>MAP: Start objection sequence for page_class
        opt Tier 1 or 2
            CDP->>SDR: Same-day task with asset, no visit citation
        end
    else Account identified only
        CDP->>ADS: Add account to LinkedIn account list
        CDP->>SDR: Account research task
    end
    WEB->>CDP: form_submitted
    CDP->>ADS: Remove from all recovery audiences
    CDP->>MAP: Stop sequence
    CDP->>SDR: Route as declared intent per SOP 05
```

---

## 8. Hand-Raiser Conversion Path

- **CTA:** One per page class (see §7, days 8–14). The offer is specific to the objection: a pricing walkthrough, a working session, or a switch assessment.
- **Landing page:** Pre-fills known fields, keeps the form to work email plus one qualifying field, and shows a calendar on submit.
- **Routing:** Declared intent follows the speed-to-lead SLA in [SOP 05](../05-sops/05-lead-routing-and-speed-to-lead-sop.md).

---

## 9. Exclusions & Fatigue Controls

- **Always exclude:** customers, open opportunities, demo booked in the last 30 days, employees, competitors, agencies, careers-page visitors, and support-page visitors.
- **Frequency:** Planning default of 3 impressions per user per 7 days per channel, with a 14-day hard stop.
- **Sequence collisions:** If the visitor is already in another playbook's sequence (for example PB-01 Branch 3), the higher-intent sequence wins and PB-12 suppresses itself.

---

## 10. Measurement & Attribution Caveats

1. **High natural return rate.** Many pricing visitors would come back on their own. Platform-reported "recovered conversions" overstate the effect.
2. **Run a holdout** on Branch 4 (anonymous retargeting): exclude a random share of the audience for one cycle and compare hand-raise rates by assignment.
3. **Account identification is probabilistic.** Report match confidence and never treat an IP match as a person.
4. **View-through conversions** from retargeting are directional only.
5. **Primary metric:** hand-raisers per 1,000 abandoned high-intent sessions, compared between holdout and exposed arms. Secondary: SQO rate of recovered hand-raisers versus first-touch hand-raisers.

---

## 11. Test Plan

1. **Weeks 1–2:** Instrument page classes; build audiences; confirm exclusion of customers and support visitors.
2. **Weeks 3–8:** Run all branches with a 20% holdout on Branch 4 (size per the formula in [PB-01 §10.2](./01-youtube-video-waterfall-to-handraiser.md#102-test-plan-bounded-staged)).
3. **Week 8 review:** Compare hand-raise rate by assignment. Decide to scale, change assets, or cut Branch 4 to email-only.

---

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Pricing is not public | Replace the pricing FAQ with "what drives cost" plus a range calculator; never invent prices. |
| PLG product | Replace the demo-abandon offer with "start free" plus an in-app guided setup. |
| Enterprise ACV | Collapse branches 2 and 4; focus spend on Branch 1 and Branch 3 accounts. |
| Regulated buyers | Make the security/trust page its own class with a compliance pack as the first asset. |

**Escalate to a human** for any change to pricing language, competitor claims, or identification methods.

---

## 13. Failure Modes

1. **Repeating "Book a demo" to demo-page abandoners.** They already declined it. Answer the objection first.
2. **Creepy outreach** ("I saw you were on our pricing page"). Always lead with the likely question.
3. **Retargeting customers** who check pricing for renewals. Exclude logged-in and support visitors.
4. **Capturing typed form fields without consent.** A privacy and trust failure. Treat as anonymous unless explicitly permitted.
5. **Counting all returns as recovered.** Without a holdout, the play takes credit for natural returns.

---

## 14. Next Decision

- **Scale:** holdout shows positive lift and recovered hand-raisers qualify at a similar rate to first-touch.
- **Iterate:** lift is positive but one page class underperforms → change that class's asset only.
- **Cut to email-only:** no measurable lift from anonymous paid retargeting.
- **Escalate:** any pricing, legal, or identification question.

---

## 15. YAML Spec

```yaml
playbook_id: "PB-12"
name: "High-Intent Page Abandonment Recovery"
status: "ESTABLISHED"
version: "1.0.0"
autonomy_tier: "L3_SUPERVISED_CLOSED_LOOP"
funnel_stage: "capture"
page_classes: ["pricing", "demo_request", "comparison", "security_trust", "integration_detail"]
audiences:
  HI_PRICING_7D:      { trigger: "pricing dwell>=30s OR pricing_sessions>=2", window_days: 7 }
  HI_DEMO_ABANDON_7D: { trigger: "demo viewed AND NOT form_submitted", window_days: 7, partial_form_capture: "only_if_consent_permits" }
  HI_COMPARE_14D:     { trigger: "compare scroll>=50%", window_days: 14, tag: "competitor_slug" }
branches:
  known_tier_1_2:  ["sales_task_same_business_day", "objection_email", "paid"]
  known_other:     ["objection_email", "paid"]
  account_only:    ["linkedin_account_ads", "sdr_research_task"]
  anonymous:       ["paid_retargeting_14d"]
sales_rules:
  never_cite_page_visit: true
exclusions: ["customers", "open_opps", "demo_booked_30d", "employees", "competitors", "careers_visitors", "support_visitors"]
frequency_cap_per_channel_7d: 3     # ASSUMPTION
measurement:
  primary: "hand_raisers_per_1000_abandoned_sessions_by_assignment"
  holdout: { branch: "anonymous", share_pct: 20 }
```

---

## Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nPage-class retargeting"]
    L2["Level 2: Advanced\nIdentity-split recovery"]
    L3["Level 3: Expert\nHoldout + PB-21 assist"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Retargeting audiences per high-intent page class with objection-matched creative. | Page events; exclusions. | Audiences fill and assets exist per class. |
| **2. Advanced** | Identity split (known, account-only, anonymous) with email and SDR tasks; holdout on anonymous branch. | Known-contact matching; SDR rules. | Holdout shows lift. |
| **3. Expert** | Recovery combined with AI chat concierge (PB-21) and pricing builder (PB-86); assets refreshed from transcripts. | Those plays running. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

---

## Related Playbooks & Templates

- [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [PB-05: Search Intent Ladder](./05-google-search-intent-ladder-and-rlsa-loop.md) · [PB-03: Competitor Displacement](./03-competitor-displacement-surround-sound.md) · [PB-21: AI Chat Concierge](./21-exp-ai-chat-concierge-inbound-qualification.md)
- [Methodology 06: CRO & Split-Funnel](../03-core-methodologies/06-cro-and-conversion-architecture.md) · [Methodology 10: Landing Pages & Tracking](../03-core-methodologies/10-landing-pages-tracking-and-message-match.md) · [SOP 05: Lead Routing](../05-sops/05-lead-routing-and-speed-to-lead-sop.md)
- [Playbook Map](../PLAYBOOK-MAP.md)
