# `[ESTABLISHED]` PB-16: Executive Dinner & Field Event → 5-Cohort Attendance Waterfall

> **Playbook ID:** `PB-16` | **Lifecycle Status:** `ESTABLISHED`: small in-person executive events for target accounts are standard ABM practice. Invite ratios, cadences, and costs are planning assumptions (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)). | **Funnel Stage:** Acceleration and creation inside named accounts | **Best Fit Motions:** Enterprise ABM, Mid-Market Sales-Led with Tier 1 lists, Advisory | **Autonomy Tier:** `L2` (invites and follow-ups are drafted for human approval; audience and reminder logistics may run at `L3`) | **Category:** Events & Field | **Entry Level:** Advanced

---

## 0. Evidence Basis

| Layer | Status | Basis |
| :--- | :--- | :--- |
| Invite-only executive events for named accounts | **Established in practice** | ABM practice; see [Motion 01](../02-gtm-motions/01-enterprise-abm-sales-led.md). |
| Splitting follow-up by attendance behavior | **Established in practice** | Same logic as the webinar cohorts in [PB-06](./06-webinar-and-live-workshop-conversion-waterfall.md). |
| Pipeline caused by the event | **Unknown until measured** | Small numbers per event. Compare attending accounts with matched non-invited accounts across several events. |
| Invite-to-attend ratios, costs, venue size | **Unvalidated assumptions** | Vary by city, seniority, and season. |

---

## 1. Thesis

Senior buyers rarely attend webinars and rarely click ads, but many will spend an evening with peers discussing a problem they own. An executive dinner works when the **peers are the draw**, the vendor talks less than the guests, and the follow-up is specific to what each guest said.

PB-16 runs the event as a waterfall: target accounts are warmed before the invite, the invite is personal, and the follow-up splits guests into five cohorts with different next steps.

---

## 2. When to Choose PB-16

**Choose it when:**
- ACV supports a per-attendee cost that is high compared with digital (roughly the enterprise band in [Motion 05](../02-gtm-motions/05-motion-selection-matrix.md)).
- There are enough Tier 1 accounts within travel distance of one city to fill a table of 8–14 senior guests.
- A credible host is available: a customer executive, an analyst, or a well-known practitioner. Not only your own sales leader.
- AEs will personally invite and personally follow up.

**Do not choose it when:**
- Target accounts are spread too thin geographically. Use [PB-22](./22-exp-private-peer-roundtable-series.md) (virtual roundtables) instead.
- Guests would be mostly junior. A dinner for the wrong level is expensive and teaches little.
- Gift and hospitality rules in the target sector prohibit it (government, some regulated industries). Check before inviting.

---

## 3. Required Inputs

- [ ] Tier 1 account list within the event city, with 2–4 senior contacts per account.
- [ ] Topic that the guests own and want to discuss, validated with 2–3 customers.
- [ ] Host or co-host who is not a seller.
- [ ] Hospitality policy check per target sector and per guest's employer where known.
- [ ] Invite owner per account (AE) and an exec sponsor for follow-up.
- [ ] Budget per seat and a cap on total seats (planning assumption to be set by you).

---

## 4. Architecture

```mermaid
flowchart LR
    subgraph PRE["Weeks -6 to -3: Warm"]
        W1["Account-level LinkedIn ads\nwith the event topic"]
        W2["Host's point-of-view post\nor short video"]
    end

    subgraph INV["Weeks -4 to -1: Invite"]
        I1["Personal AE invite\n(not a mass email)"]
        I2["Exec sponsor letter\nto top contact"]
        I3["Reminder with guest list\nby title, not name"]
    end

    EV["Event:\n8-14 guests\nvendor speaks under 20%"]

    subgraph POST["Days 0 to 21: Cohort Follow-Up"]
        C1["Engaged attendee"]
        C2["Quiet attendee"]
        C3["Registered no-show"]
        C4["Declined"]
        C5["No response"]
    end

    HR["Hand-raiser:\n1:1 working session\non their stated problem"]

    W1 --> I1
    W2 --> I1
    I1 --> I2
    I2 --> I3
    I3 --> EV
    EV --> C1
    EV --> C2
    EV --> C3
    I1 --> C4
    I1 --> C5
    C1 --> HR
    C2 --> HR
    C3 --> HR
```

---

## 5. Cohorts & Follow-Up

| Cohort | Definition | Follow-up (within) | Offer | Owner |
| :--- | :--- | :--- | :--- | :--- |
| **1. Engaged attendee** | Attended and raised a specific problem or asked a follow-up question | Personal note within 24 hours, citing what they said | 1:1 working session on that problem | AE + exec sponsor |
| **2. Quiet attendee** | Attended, little engagement | Note within 48 hours with the discussion summary | Summary + peer benchmark; offer a short call | AE |
| **3. Registered no-show** | Accepted, did not attend | Note within 48 hours: "sorry we missed you" + summary | Invite to the next event or a 1:1 coffee | AE |
| **4. Declined** | Said no to the invite | One note after the event with the summary | Next event invite (once) | Marketing via AE |
| **5. No response** | Never replied | Account-level ads with the summary for 21 days | None direct; await another trigger | Marketing |

**The guest notes are the asset.** A short, anonymized summary of what peers said (Chatham House style: what was said, not who said it) is the most useful follow-up for every cohort.

---

## 6. Branch Logic

```mermaid
flowchart TD
    A["Invited contact"] --> Q1{"Responded?"}
    Q1 -- "No" --> C5["Cohort 5: Ads with summary\n21 days, then wait"]
    Q1 -- "Declined" --> C4["Cohort 4: One summary note\n+ next-event invite"]
    Q1 -- "Accepted" --> Q2{"Attended?"}
    Q2 -- "No" --> C3["Cohort 3: Summary + 1:1 coffee\nor next event"]
    Q2 -- "Yes" --> Q3{"Raised a specific\nproblem?"}
    Q3 -- "Yes" --> C1["Cohort 1: 24h personal note\n+ working-session offer"]
    Q3 -- "No" --> C2["Cohort 2: Summary + benchmark\n+ short-call offer"]
    C1 --> Q4{"Meeting booked\nwithin 21 days?"}
    C2 --> Q4
    C3 --> Q4
    Q4 -- "Yes" --> OPP["Opportunity or meeting\nlinked to event campaign"]
    Q4 -- "No" --> NX["Next-event invite list\n+ account air cover"]
```

---

## 7. Event-Day and Follow-Up Sequence

```mermaid
sequenceDiagram
    participant HOST as Host
    participant AE as AE
    participant SCR as Scribe (marketing)
    participant AG as Agent
    participant CRM as CRM
    HOST->>HOST: Opens with the problem, not the product
    SCR->>SCR: Notes per guest: stated problem, questions
    Note over HOST,SCR: Vendor talk time under 20 percent
    SCR->>AG: Notes and attendance within 2 hours
    AG->>AG: Assign cohorts, draft notes per guest
    AG->>AE: Drafts for Cohort 1 and 2 for review
    AE->>AE: Edits and sends within 24 to 48 hours
    AG->>CRM: Log attendance, cohort, and stated problem
    AG->>AG: Launch Cohort 5 account ads with summary
```

---

## 8. Hand-Raiser Path

- **Offer:** a 1:1 working session on the problem the guest raised, with a subject-matter expert, not a standard demo.
- **Owner:** the AE who invited them.
- **CRM:** campaign member status per cohort; meetings and opportunities linked to the event campaign.

---

## 9. Exclusions & Fatigue Controls

- Exclude customers from prospecting invites unless the event is designed to mix customers and prospects (customers as peers is often the strongest draw; label it).
- Maximum of one event invite per contact per quarter (planning default).
- Exclude competitors, vendors, and anyone whose employer prohibits accepting hospitality.

---

## 10. Measurement & Attribution Caveats

1. **Small numbers.** One dinner produces too few accounts to judge. Evaluate across a series (planning default: at least 4 events).
2. **Selection effect.** Accounts that accept are already warmer. Compare attended accounts with **invited-but-did-not-attend** accounts and with **matched non-invited** Tier 1 accounts.
3. **Primary metric:** meetings and opportunities per invited account within 90 days, by cohort and against the matched group.
4. **Cost metric:** total cost per attended Tier 1 account. Report it, but judge the play on pipeline.

---

## 11. Test Plan

1. **Event 1:** Pilot one city with a validated topic. Track response rate, attendance, and cohort mix.
2. **Events 2–4:** Keep the format, vary one thing (topic or host type).
3. **After 4 events:** Compare 90-day pipeline per invited account against matched non-invited accounts. Decide whether to run a series, change format, or stop.

---

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Lower ACV / mid-market | Breakfast or a 60-minute roundtable at a conference instead of a dinner. |
| Geographically dispersed | Run virtually as PB-22 or attach to an industry event where guests already are. |
| Customer-heavy guest list | Make a customer the host; prospects attend to hear peers. |

---

## 13. Failure Modes

1. **A sales pitch disguised as a dinner.** Guests do not come back. Keep vendor talk under 20%.
2. **Mass-email invites.** Senior guests ignore them. Invites are personal.
3. **Generic follow-up.** "Thanks for coming" wastes the one asset you have: what they said.
4. **Judging on one event.** Run a series and compare against matched accounts.
5. **Hospitality rule breaches.** Check sector and employer rules before inviting.

---

## 14. Next Decision

- **Run a series** if pipeline per invited account beats the matched group across several events.
- **Change the format** if attendance is good but meetings are rare (topic or host problem).
- **Stop** if attendance is consistently low after the topic and host were changed once.

---

## 15. YAML Spec

```yaml
playbook_id: "PB-16"
name: "Executive Dinner and Field Event Waterfall"
status: "ESTABLISHED"
version: "1.0.0"
autonomy_tier: "L2_DRAFT_ONLY"
event:
  guests_target: [8, 14]                     # ASSUMPTION
  vendor_talk_time_max_pct: 20
  host_not_seller: true
timeline_weeks: { warm: [-6, -3], invite: [-4, -1], follow_up_days: 21 }
cohorts:
  engaged_attendee: { sla_hours: 24, offer: "1to1_working_session" }
  quiet_attendee:   { sla_hours: 48, offer: "summary_benchmark_short_call" }
  no_show:          { sla_hours: 48, offer: "summary_and_next_event_or_coffee" }
  declined:         { offer: "one_summary_note_next_event_invite" }
  no_response:      { offer: "account_ads_summary_21d" }
rules:
  hospitality_policy_check: true
  max_invites_per_contact_per_quarter: 1
measurement:
  primary: "meetings_opps_per_invited_account_90d_vs_matched_noninvited"
  min_events_before_decision: 4
```

---

## Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nOne dinner pilot"]
    L2["Level 2: Advanced\nDinner series + cohorts"]
    L3["Level 3: Expert\nSeries inside PB-23"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | One dinner in one city with a validated topic and non-seller host. | Tier 1 list; host. | Attendance and cohort mix measurable. |
| **2. Advanced** | Series of 4+ events with 5-cohort follow-up and matched account comparison. | Budget; AE participation. | Pipeline per invited account beats matched accounts. |
| **3. Expert** | Dinners as a Tier 1 play inside PB-23 with exec sponsors (PB-75). | ABM program. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

---

## Related Playbooks & Templates

- [PB-06: Live Workshop Waterfall](./06-webinar-and-live-workshop-conversion-waterfall.md) · [PB-04: LinkedIn Thought Leader → ABX Harvest](./04-linkedin-thought-leader-to-search-and-abx-harvest.md) · [PB-19: Direct Mail + Digital Surround](./19-tier1-direct-mail-and-digital-surround.md) · [PB-22: Peer Roundtable Series](./22-exp-private-peer-roundtable-series.md)
- [Motion 01: Enterprise ABM](../02-gtm-motions/01-enterprise-abm-sales-led.md) · [Template 03: ABX Account Play Brief](../06-templates/03-abx-account-play-brief.md)
- [Playbook Map](../PLAYBOOK-MAP.md)
