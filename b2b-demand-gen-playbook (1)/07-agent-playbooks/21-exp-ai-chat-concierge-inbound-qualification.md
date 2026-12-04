# `[EXPERIMENTAL]` PB-21: AI Chat Concierge on High-Intent Pages → Instant Booking

> **Playbook ID:** `PB-21` | **Lifecycle Status:** `EXPERIMENTAL` (Sandbox 20% Pool) | **Funnel Stage:** Capture and conversion on pricing, demo, and comparison pages | **Best Fit Motions:** Mid-Market, High-Velocity SMB, PLG/PLS | **Autonomy Tier:** `L2` (the assistant answers only from an approved knowledge base; any change to its instructions, knowledge, or booking rules needs human approval) | **Category:** AI-Native Experiments | **Entry Level:** Advanced

---

## 0. Evidence Basis

| Layer | Status | Basis |
| :--- | :--- | :--- |
| Live chat and scheduling on high-intent pages | **Established in practice** | Conversational marketing is common. |
| An AI assistant that answers buyer questions from an approved knowledge base and offers a booking | **Hypothesis** | Effect on qualified pipeline is not established. |
| Risk of wrong or invented answers | **Known risk** | Must be controlled (§4) and audited (§7). |
| Disclosure that the buyer is talking to an AI | **Legal requirement in some jurisdictions; good practice everywhere** | Check local rules. |

---

## 1. Hypothesis

**H1:** On high-intent pages, an AI assistant that answers the buyer's actual question (from approved content only) and then offers instant booking increases **SQOs per 1,000 high-intent sessions** compared with the standard page (form + calendar), without lowering the SQO rate of hand-raisers.

**What is uncertain:**
- Whether buyers trust and use it, or ignore or close it.
- Whether answering questions reduces the need to talk to sales (fewer bookings) or removes friction (more bookings).
- Answer accuracy on edge cases (pricing exceptions, security specifics, roadmap).
- Whether qualification inside chat screens out good buyers who did not want to answer questions.

---

## 2. Architecture

```mermaid
flowchart LR
    subgraph PAGES["High-Intent Pages"]
        P1["/pricing"]
        P2["/demo"]
        P3["/compare/*"]
    end

    SPLIT{"Random session\nassignment"}

    subgraph CTRL["Control Arm"]
        F["Standard form\n+ calendar"]
    end

    subgraph TREAT["Treatment Arm"]
        C1["AI assistant, disclosed\nanswers from approved KB"]
        C2["Light qualification:\nrole, team size, use case"]
        C3["Instant booking offer\nor human handoff"]
    end

    KB["Approved knowledge base:\npricing page, docs, security pack,\nclaim-evidence library"]
    ESC["Human escalation:\nsales or support"]
    HR["Hand-raiser:\nbooked meeting"]

    P1 --> SPLIT
    P2 --> SPLIT
    P3 --> SPLIT
    SPLIT -- "Control" --> F
    SPLIT -- "Treatment" --> C1
    KB --> C1
    C1 --> C2
    C2 --> C3
    C1 -- "Out of scope or asks for human" --> ESC
    F --> HR
    C3 --> HR
    ESC --> HR
```

---

## 3. Required Inputs

- [ ] Approved knowledge base: only published pricing, documentation, security pack, and approved claims (`claim_id`). No internal notes.
- [ ] Out-of-scope list the assistant must refuse and hand off: discounts, contract terms, roadmap commitments, legal or compliance guarantees, anything not in the knowledge base.
- [ ] Disclosure text ("You're chatting with an AI assistant. A person can take over at any time.").
- [ ] Privacy notice covering chat transcripts, retention period, and PII handling.
- [ ] Booking integration with routing rules from [SOP 05](../05-sops/05-lead-routing-and-speed-to-lead-sop.md).
- [ ] Human escalation path during business hours and a clear "leave a message" path outside them.
- [ ] Transcript audit process and reviewer (§7).

---

## 4. Guardrails (Non-Negotiable)

1. **Grounded answers only.** If the answer is not in the knowledge base, say so and offer a human.
2. **No commitments.** Never quote a non-published price, discount, term, date, or guarantee.
3. **Disclose** that it is an AI, at the start.
4. **Easy human path** at every turn.
5. **Minimal data.** Ask only what routing needs (role, team size, use case). Never ask for sensitive data.
6. **Kill switch.** One setting turns the treatment arm back to the control experience.

---

## 5. Branch Logic

```mermaid
flowchart TD
    S["Treatment session opens chat"] --> Q1{"Question answerable\nfrom approved KB?"}
    Q1 -- "No" --> H["Say so plainly.\nOffer human or message"]
    Q1 -- "Yes" --> A["Answer with source link"]
    A --> Q2{"Buyer shows\nbuying intent?"}
    Q2 -- "No" --> R["Offer relevant asset\n(tour, pricing FAQ). No push"]
    Q2 -- "Yes" --> Q3{"Fits routing rules?\n(role, size, use case)"}
    Q3 -- "Tier 1 or 2" --> B["Offer instant booking\nwith AE calendar"]
    Q3 -- "Other" --> SS["Offer self-serve path\nor trial"]
    Q3 -- "Unclear" --> B
    H --> Q4{"Human available?"}
    Q4 -- "Yes" --> LIVE["Live handoff\nwith transcript"]
    Q4 -- "No" --> MSG["Capture message,\nfollow up next business day"]
```

**"Unclear" routes to booking.** When the assistant cannot tell fit, it should not screen the buyer out. Over-qualification is a listed risk.

---

## 6. Handoff Sequence

```mermaid
sequenceDiagram
    participant BUY as Buyer
    participant BOT as AI Assistant
    participant KB as Knowledge Base
    participant CAL as Scheduler
    participant AE as AE
    BUY->>BOT: Question about pricing for 40 users
    BOT->>KB: Retrieve published pricing
    KB->>BOT: Tier table and FAQ
    BOT->>BUY: Answer with link, disclosure shown
    BUY->>BOT: Can we get a discount for 2 years
    BOT->>BUY: That needs a person. Book 20 minutes or leave a message
    BUY->>CAL: Books slot
    CAL->>AE: Meeting + transcript + stated questions
    AE->>BUY: Prepares answer on discount and term
```

---

## 7. Bounded Test

- **Unit:** high-intent page sessions, randomized 50/50 at session level (sticky per visitor).
- **Window:** fixed (planning default 6–8 weeks) or until the pre-registered sample size is reached, whichever is later.
- **Primary metric:** SQOs per 1,000 high-intent sessions, by arm, measured 45 days after the session.
- **Secondary:** bookings per 1,000 sessions; SQO rate of bookings; no-show rate.
- **Guardrails (stop the test if breached):**
  - Wrong-answer rate on audited transcripts above the threshold set before launch. Audit a random sample weekly.
  - Any commitment the assistant was not allowed to make.
  - Complaint or opt-out rate above a set threshold.

| Result | Decision |
| :--- | :--- |
| **Pass:** treatment SQOs per 1,000 sessions higher by at least the MDE; guardrails held | Graduate to `ESTABLISHED` for tested pages; extend one page class at a time |
| **Fail:** no lift or lower, with a precise estimate | Remove; keep the transcript data as a source of real buyer questions for content |
| **Guardrail breach** | Stop immediately via kill switch; fix and re-run only after review |
| **Inconclusive** | Extend once; then stop |

---

## 8. Exclusions & Fatigue Controls

- Do not open chat proactively in the first 10 seconds of a session (planning default); let the buyer read.
- Existing customers (logged in) get support routing, not sales routing.
- Never re-open a chat the buyer closed in the same session.

---

## 9. Measurement & Attribution Caveats

1. **Analyze by assigned arm,** not by "used chat." Users who choose to chat are self-selected.
2. Transcripts are a rich source of objections. Feed recurring questions into [PB-12](./12-high-intent-page-abandonment-recovery.md) assets regardless of the test result.
3. Platform "conversations started" is not an outcome.

---

## 10. Failure Modes

1. **Invented answers** about pricing or security. The knowledge base and refusal rules prevent this; the audit catches the rest.
2. **Over-qualifying** and screening out good buyers.
3. **Hiding the human path.** Frustrates exactly the buyers most ready to talk.
4. **Measuring chat users versus non-users.** Selection bias; use the randomized arms.

---

## 11. Next Decision

Graduate, remove, or extend once. Any expansion to new page classes is a new bounded test, not an automatic rollout.

---

## 12. YAML Spec

```yaml
playbook_id: "PB-21"
name: "AI Chat Concierge on High-Intent Pages"
status: "EXPERIMENTAL"
version: "1.0.0"
autonomy_tier: "L2_DRAFT_ONLY"
budget_pool: "SANDBOX_20_PCT"
guardrails:
  grounded_answers_only: true
  forbidden: ["unpublished_price", "discount", "contract_terms", "roadmap_dates", "legal_guarantees"]
  disclose_ai: true
  human_path_every_turn: true
  kill_switch: true
  unclear_fit_routes_to: "booking"
test:
  unit: "high_intent_session"
  split: "50_50_sticky_per_visitor"
  primary: "sqos_per_1000_sessions_45d_by_arm"
  guardrail_metrics: ["audited_wrong_answer_rate", "forbidden_commitments", "complaint_rate"]
  thresholds: null                         # REQUIRED before launch
```

---

## Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nFAQ assistant on one page"]
    L2["Level 2: Advanced\nRandomized session test"]
    L3["Level 3: Expert\nGraduated concierge"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Grounded FAQ assistant on one page with human handoff, no booking. | Approved knowledge base. | Accuracy audits pass. |
| **2. Advanced** | Randomized session test with booking and guardrails. | Audit process. | Readout passes. |
| **3. Expert** | Concierge on all high-intent pages, transcripts feeding content. | Graduation. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

---

## Related Playbooks & Templates

- [PB-12: High-Intent Page Recovery](./12-high-intent-page-abandonment-recovery.md) · [PB-17: Trial Activation to PQL](./17-free-trial-activation-to-pql-handraiser.md) · [PB-07: Autonomous Full-Stack Co-Evolution](./07-exp-autonomous-full-stack-lp-and-ad-co-evolution.md)
- [Methodology 06: CRO & Split-Funnel](../03-core-methodologies/06-cro-and-conversion-architecture.md) · [SOP 05: Lead Routing](../05-sops/05-lead-routing-and-speed-to-lead-sop.md)
- [Playbook Map](../PLAYBOOK-MAP.md)
