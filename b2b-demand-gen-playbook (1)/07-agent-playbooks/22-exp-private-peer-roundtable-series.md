# `[EXPERIMENTAL]` PB-22: Private Peer Roundtable Series → Account-Level Hand-Raiser

> **Playbook ID:** `PB-22` | **Lifecycle Status:** `EXPERIMENTAL` (Sandbox 20% Pool) | **Funnel Stage:** Creation and trust-building with senior buyers | **Best Fit Motions:** Enterprise ABM, Mid-Market Sales-Led with senior buyers, Advisory | **Autonomy Tier:** `L2` (all invites, session content, and follow-ups are human-approved) | **Category:** Communities & Peer | **Entry Level:** Advanced

---

## 0. Evidence Basis

| Layer | Status | Basis |
| :--- | :--- | :--- |
| Peer communities and roundtables as a trust channel | **Established in practice as a channel** | Common in enterprise marketing; see [Dark Social](../03-core-methodologies/01-dark-social-and-zero-click.md). |
| A recurring virtual roundtable series (8–15 peers, vendor-light) creates more pipeline per account than one-off webinars | **Hypothesis** | This playbook tests it. |
| Attendance, repeat rates, and time to opportunity | **Unknown** | Measured in the pilot. |

---

## 1. Hypothesis

**H1:** A recurring, invite-only, virtual roundtable series for one senior persona produces more meetings and opportunities per invited Tier 1/2 account within 120 days than the account's current webinar program, because repeated small-group peer discussion builds trust that one-off broadcasts do not.

**What is uncertain:**
- Whether senior buyers attend more than once.
- Whether guests perceive it as a sales trap if the host company is visible.
- Whether trust converts to pipeline within a measurable window.
- Small numbers: one series may produce too few accounts to read.

---

## 2. Architecture

```mermaid
flowchart LR
    subgraph SEL["Select"]
        S1["One persona,\none problem area"]
        S2["Tier 1-2 accounts\nrandomized: invite vs control"]
    end

    subgraph SERIES["Series: 3 sessions, monthly"]
        R1["Session 1:\nPeer problem mapping"]
        R2["Session 2:\nWhat worked, what failed"]
        R3["Session 3:\nPeer benchmark readout"]
    end

    subgraph RULES["House Rules"]
        H1["Independent moderator"]
        H2["Chatham House rule"]
        H3["No product pitch in session"]
    end

    SUM["Anonymized summary\nafter each session"]
    ONE["Separate 1:1 offer\n(outside the session)"]
    HR["Hand-raiser:\n1:1 working session"]

    S1 --> S2
    S2 --> R1
    R1 --> R2
    R2 --> R3
    H1 --> R1
    H2 --> R1
    H3 --> R1
    R1 --> SUM
    R2 --> SUM
    R3 --> SUM
    SUM --> ONE
    ONE --> HR
```

---

## 3. Required Inputs

- [ ] One persona and one problem area, validated by 3–5 customer interviews.
- [ ] Tier 1/2 account list large enough to randomize into invite and control groups.
- [ ] Moderator who is not a seller (customer, analyst, or practitioner).
- [ ] Session format, house rules, and privacy notice (including how notes are kept and anonymized).
- [ ] AE owners for follow-up, who agree not to attend as sellers.
- [ ] Pre-registered metrics and window (§5).

---

## 4. Branch Logic

```mermaid
flowchart TD
    I["Invited contact"] --> Q1{"Attended session 1?"}
    Q1 -- "No" --> N1["Summary + invite to session 2.\nAfter 2 misses: summary only"]
    Q1 -- "Yes" --> Q2{"Attended 2 or more?"}
    Q2 -- "No" --> ONE1["One-time attendee:\nsummary + benchmark"]
    Q2 -- "Yes" --> REP["Repeat attendee:\ncore community member"]
    REP --> Q3{"Raised a problem\nwe solve?"}
    Q3 -- "Yes" --> OFF["Separate 1:1 offer\nfrom moderator intro, not AE cold email"]
    Q3 -- "No" --> KEEP["Keep in series.\nNo sales offer"]
    ONE1 --> Q3
    OFF --> Q4{"Accepted?"}
    Q4 -- "Yes" --> OPP["Meeting, campaign = PB-22"]
    Q4 -- "No" --> KEEP
```

---

## 5. Bounded Test

```mermaid
sequenceDiagram
    participant OWN as Owner
    participant AG as Agent
    participant MOD as Moderator
    participant AE as AE
    participant CRM as CRM
    OWN->>AG: Pre-register persona, accounts, window, MDE
    AG->>AG: Randomize Tier 1-2 accounts into invite and control
    AG->>MOD: Invite list for series
    MOD->>MOD: Runs 3 monthly sessions, no pitching
    MOD->>AG: Attendance and anonymized notes
    AG->>AE: Follow-up drafts for attendees who raised a fit problem
    CRM->>AG: Meetings and opps by account group at day 120
    AG->>OWN: Readout by assignment, plus attendance and repeat rates
```

- **Unit:** accounts, randomized into invite and control groups.
- **Primary metric:** meetings and opportunities per account within 120 days of the first session, by assignment.
- **Operating metrics:** acceptance rate, attendance rate, repeat-attendance rate.
- **Budget cap:** moderator fee, tooling, and staff time, set before launch.

| Result | Decision |
| :--- | :--- |
| **Pass:** invited group beats control by at least the MDE and repeat attendance is healthy | Graduate to a standing series; add a second persona as a new test |
| **Fail:** no difference, with a precise estimate | Stop the series; reuse summaries as content |
| **Inconclusive** (common, given small numbers) | Run one more series with the same persona before deciding |
| **Low attendance** after session 1 and 2 | Change the topic or moderator once; if still low, stop |

---

## 6. Exclusions & Fatigue Controls

- Exclude competitors and vendors from the guest list.
- Customers may attend as peers (often the main draw); label the series honestly.
- One series invite per contact at a time.

---

## 7. Measurement & Attribution Caveats

1. **Analyze by assignment** (invited versus control), not by attendance. Attendees are self-selected.
2. **120 days may be short** for enterprise cycles. Record pipeline at 120 and 180 days.
3. Qualitative notes matter: themes raised are inputs to messaging ([Foundations 03](../01-foundations/03-messaging-category-design.md)).

---

## 8. Failure Modes

1. **Pitching in the room.** Destroys the format.
2. **AE cold emails citing what someone said in a Chatham House session.** Breaks the rule and the trust.
3. **Judging on one series** without enough accounts.
4. **Choosing a topic the vendor cares about** instead of one the guests own.

---

## 9. Next Decision

Graduate, stop, or run one more series. Record the decision and the attendance data in the experiment log.

---

## 10. YAML Spec

```yaml
playbook_id: "PB-22"
name: "Private Peer Roundtable Series"
status: "EXPERIMENTAL"
version: "1.0.0"
autonomy_tier: "L2_DRAFT_ONLY"
budget_pool: "SANDBOX_20_PCT"
series:
  sessions: 3
  cadence: "monthly"
  guests_per_session: [8, 15]              # ASSUMPTION
  moderator_not_seller: true
  rules: ["chatham_house", "no_pitch_in_session"]
test:
  unit: "tier_1_2_accounts"
  assignment: "random_invite_vs_control"
  primary: "meetings_opps_per_account_120d_by_assignment"
  secondary_window_days: 180
  mde: null                                # REQUIRED before launch
```

---

## Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nOne roundtable"]
    L2["Level 2: Advanced\n3-session randomized series"]
    L3["Level 3: Expert\nStanding series per persona"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | One moderated roundtable with a validated topic. | Moderator. | Attendance and feedback good. |
| **2. Advanced** | Three-session series with randomized invites and control. | Account list for randomization. | Readout passes. |
| **3. Expert** | Standing series per persona feeding PB-23. | Graduation. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

---

## Related Playbooks & Templates

- [PB-16: Executive Dinner Waterfall](./16-executive-dinner-and-field-event-waterfall.md) · [PB-06: Live Workshop Waterfall](./06-webinar-and-live-workshop-conversion-waterfall.md) · [PB-15: Advocacy & Referral](./15-customer-advocacy-referral-flywheel.md)
- [Methodology 01: Dark Social & Zero-Click](../03-core-methodologies/01-dark-social-and-zero-click.md) · [Template 04: Experiment Brief & Log](../06-templates/04-experiment-brief-and-log.md)
- [Playbook Map](../PLAYBOOK-MAP.md)
