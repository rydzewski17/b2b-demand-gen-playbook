# `[ESTABLISHED]` PB-19: Tier 1 Direct Mail + Digital Surround (Offer-Led, Not Swag-Led)

> **Playbook ID:** `PB-19` | **Lifecycle Status:** `ESTABLISHED`: direct mail coordinated with account-level ads and SDR follow-up is standard ABM practice. Costs, response windows, and caps are planning assumptions (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)). | **Funnel Stage:** Creation and meeting-setting inside named accounts | **Best Fit Motions:** Enterprise ABM, Mid-Market Tier 1 lists | **Autonomy Tier:** `L2` (send lists, notes, and follow-ups are human-approved) | **Category:** ABM & Enterprise | **Entry Level:** Advanced

---

## 0. Evidence Basis

| Layer | Status | Basis |
| :--- | :--- | :--- |
| Physical mail to named contacts, timed with digital touches | **Established in practice** | ABM practice. |
| Recipient-confirmed address capture (gifting platforms that ask the recipient) | **Established in practice** | Avoids mailing to offices people no longer visit and avoids guessing home addresses. |
| Meetings caused by the mailer | **Unknown until measured** | Use matched control accounts (§10). |
| Costs per send, response windows, caps | **Unvalidated assumptions** | Vary by item, region, and vendor. |

---

## 1. Thesis

Direct mail cuts through because it is rare, but swag alone creates thank-you notes, not meetings. PB-19 sends an **object tied to an offer**: a printed benchmark for the recipient's industry, a short book with a tabbed chapter relevant to their problem, a workshop kit. The ads before the send make the brand familiar; the SDR follow-up after delivery references the content, not the gift.

---

## 2. When to Choose PB-19

**Choose it when:**
- The account list is small and valuable (Tier 1), and contacts are verified.
- A physical asset can carry the offer (benchmark, guide, kit).
- SDR or AE capacity exists to follow up within days of delivery.

**Do not choose it when:**
- You cannot confirm addresses with the recipient's consent. Do not guess home addresses.
- The sector restricts gifts (government, some regulated industries). Use a content-only mailer below gift thresholds, or skip.
- The list is large and low-value. Digital plays are cheaper per account.

---

## 3. Required Inputs

- [ ] Tier 1 account list with 1–3 verified contacts per account.
- [ ] Address method: recipient-confirmed (email invite to claim) or verified business address.
- [ ] Gift and hospitality policy check for the sector; value cap per recipient.
- [ ] The offer object and its matching digital asset and landing page.
- [ ] SDR/AE follow-up owner per account and a delivery-tracking feed.
- [ ] Control group: matched Tier 1 accounts not mailed this cycle.

---

## 4. Architecture

```mermaid
flowchart LR
    subgraph WARM["Weeks -2 to 0: Warm"]
        W1["Account-level LinkedIn\nads with the offer theme"]
        W2["Exec POV post\non the same theme"]
    end

    subgraph SEND["Week 0: Send"]
        S1["Claim email:\nrecipient confirms address"]
        S2["Mail: offer object\n+ handwritten note"]
    end

    subgraph FOLLOW["Days 0 to 21: Follow-Up"]
        F1["Delivery confirmed:\nSDR call or email in 2 days"]
        F2["Ads switch to\noffer CTA"]
        F3["Second contact in account\nreferences colleague's copy"]
    end

    HR["Hand-raiser:\nWalkthrough of the\nbenchmark for their team"]

    W1 --> S1
    W2 --> S1
    S1 --> S2
    S2 --> F1
    S2 --> F2
    F1 --> F3
    F1 --> HR
    F2 --> HR
    F3 --> HR
```

---

## 5. Triggers & Timing

| Step | Trigger | Timing (planning default) | Content |
| :--- | :--- | :--- | :--- |
| Warm | Account added to cycle | 2 weeks before send | Ads on the offer theme |
| Claim | Warm period done | Week 0 | Email: "We made a printed [benchmark]. Where should we send it?" |
| Send | Address confirmed | Within 3 days of claim | Offer object + note referencing the problem |
| Follow-up 1 | Delivery confirmed | Within 2 business days | SDR email or call about the content |
| Follow-up 2 | No reply in 7 days | Day 9 | Different angle: one finding from the benchmark relevant to their company |
| Close | No reply in 21 days | Day 21 | Final note with digital copy; return to air cover |

---

## 6. Branch Logic

```mermaid
flowchart TD
    A["Tier 1 contact in cycle"] --> Q1{"Claimed or address\nverified?"}
    Q1 -- "No" --> D["Digital-only path:\nemail digital copy + ads"]
    Q1 -- "Declined" --> RES["Respect it.\nDigital copy only if asked"]
    Q1 -- "Yes" --> S["Send offer object"]
    S --> Q2{"Delivered?"}
    Q2 -- "No or returned" --> D
    Q2 -- "Yes" --> F["SDR follow-up\nwithin 2 business days"]
    F --> Q3{"Reply or meeting\nwithin 21 days?"}
    Q3 -- "Meeting" --> OPP["Meeting or opportunity,\ncampaign = PB-19"]
    Q3 -- "Reply, not now" --> LATER["Note timing.\nPB-13-style trigger watch"]
    Q3 -- "No reply" --> AIR["Account air cover 30 days,\nthen next cycle eligibility"]
    D --> Q3
```

---

## 7. Coordination Sequence

```mermaid
sequenceDiagram
    participant AG as Agent
    participant LI as LinkedIn Ads
    participant GP as Gifting Platform
    participant SDR as SDR
    participant BUY as Contact
    AG->>LI: Add Tier 1 accounts, warm creative
    AG->>GP: Create claim links per contact
    GP->>BUY: Claim email
    BUY->>GP: Confirms address
    GP->>BUY: Ships offer object
    GP->>AG: Delivery confirmed
    AG->>SDR: Task: follow up in 2 business days
    AG->>LI: Switch account creative to offer CTA
    SDR->>BUY: Email about one finding in the benchmark
    BUY->>SDR: Reply or meeting
```

---

## 8. Hand-Raiser Path

- **Offer:** a 30-minute walkthrough of the benchmark (or kit) applied to their team's numbers.
- **Follow-up language** references the content, not the gift ("Page 4 compares teams of your size..."), and never asks "Did you get our package?" as the main point.

---

## 9. Exclusions & Fatigue Controls

- Exclude customers (unless running an expansion variant), open opportunities in late stage (ask the AE), competitors, and sectors with gift restrictions.
- One mailer per contact per 6 months (planning default).
- Respect declines; do not mail anyone who declined the claim.

---

## 10. Measurement & Attribution Caveats

1. **Control accounts:** randomly hold back a share of eligible Tier 1 accounts each cycle. Compare meetings per account within 45 days.
2. **Claim rate** and **delivery rate** are operating metrics, not outcomes.
3. **Cost per meeting** includes item, shipping, platform, and SDR time.
4. Small samples: judge across several cycles.

---

## 11. Test Plan

1. **Cycle 1:** 30–60 Tier 1 accounts, 20% held back. Track claim, delivery, reply, meeting.
2. **Cycle 2:** Change one variable (offer object or follow-up angle).
3. **After 2–3 cycles:** Compare meetings per account against controls; decide to continue, change the object, or stop.

---

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Mostly remote buyers | Claim flow is mandatory; digital-only fallback is the default branch. |
| Gift-restricted sectors | Content-only mailer (printed report) under the value cap, with policy check. |
| Mid-market | Lower-cost object (printed guide) and automated follow-up. |

---

## 13. Failure Modes

1. **Swag without an offer.** Produces thanks, not meetings.
2. **Guessing home addresses.** A privacy and trust failure.
3. **"Did you get our gift?" follow-ups.** Make it about the content.
4. **Slow follow-up.** The moment passes within days of delivery.
5. **Ignoring gift rules.** Can embarrass the recipient.

---

## 14. Next Decision

- **Continue** if meetings per account beat controls across cycles.
- **Change the object** if claim rate is low (the offer did not appeal).
- **Change the follow-up** if claim rate is high but meetings are rare.

---

## 15. YAML Spec

```yaml
playbook_id: "PB-19"
name: "Tier 1 Direct Mail and Digital Surround"
status: "ESTABLISHED"
version: "1.0.0"
autonomy_tier: "L2_DRAFT_ONLY"
timeline:
  warm_weeks_before_send: 2
  followup_after_delivery_business_days: 2
  second_followup_day: 9
  close_day: 21
rules:
  recipient_confirmed_address_or_verified_business: true
  gift_policy_check: true
  value_cap_per_recipient: null            # REQUIRED: set by policy
  max_mailers_per_contact_6m: 1
  followup_references_content_not_gift: true
measurement:
  primary: "meetings_per_account_45d_vs_control"
  control_share_pct: 20
```

---

## Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nSmall mail pilot"]
    L2["Level 2: Advanced\nOffer-led cycles + control"]
    L3["Level 3: Expert\nInside PB-23 Tier 1"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Mail an offer object to 20-30 Tier 1 contacts with recipient-confirmed addresses. | Gift policy check; claim flow. | Claim and reply rates measurable. |
| **2. Advanced** | Cycles with warm-up ads, delivery-triggered follow-up, and control accounts. | Gifting platform; SDR. | Meetings beat controls. |
| **3. Expert** | Mail as a Tier 1 stage play inside PB-23. | ABM program. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

---

## Related Playbooks & Templates

- [PB-16: Executive Dinner Waterfall](./16-executive-dinner-and-field-event-waterfall.md) · [PB-04: LinkedIn TL → ABX Harvest](./04-linkedin-thought-leader-to-search-and-abx-harvest.md) · [PB-10: Signal Spike Blitz](./10-exp-dark-funnel-trigger-to-instant-surround-sound.md)
- [Motion 01: Enterprise ABM](../02-gtm-motions/01-enterprise-abm-sales-led.md) · [Template 03: ABX Account Play Brief](../06-templates/03-abx-account-play-brief.md)
- [Playbook Map](../PLAYBOOK-MAP.md)
