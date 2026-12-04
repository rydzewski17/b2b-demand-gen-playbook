# `[ESTABLISHED]` PB-15: Customer Advocacy → Referral & Peer-Proof Flywheel

> **Playbook ID:** `PB-15` | **Lifecycle Status:** `ESTABLISHED`: advocacy programs, review generation, reference programs, and referral asks are standard B2B practice. Thresholds and cadences are planning defaults (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)). | **Funnel Stage:** Proof supply (feeds every other playbook) + referral capture | **Best Fit Motions:** All, especially Advisory, Mid-Market, Enterprise | **Autonomy Tier:** `L2` (every customer-facing ask is drafted for human approval) | **Category:** Customer & Expansion | **Entry Level:** Basic

---

## 0. Evidence Basis

| Layer | Status | Basis |
| :--- | :--- | :--- |
| Asking satisfied customers for reviews, references, case studies, and introductions | **Established in practice** | Standard customer-marketing practice. |
| Peer proof improves conversion of other playbooks | **Established in practice, effect size unknown** | Measure as a message test inside the consuming playbook. |
| Referral incentives | **Platform- and policy-dependent** | Must follow the customer's gift policy, anti-bribery rules, review-site rules (most prohibit incentivized reviews without disclosure, some prohibit them entirely), and local law. |
| Promoter thresholds, ask cadences, ladder timing | **Unvalidated assumptions** | Planning defaults. |

---

## 1. Thesis

Every other playbook in this library needs approved proof: named outcomes, quotes, reviews, reference calls. Those are the `claim_id` entries that PB-01 through PB-14 require before an asset can ship. PB-15 is the **supply line for that proof**, and it captures referrals along the way.

It works as a **ladder**: each customer is asked for the smallest useful thing first, and only customers who say yes to one rung are asked for the next. That keeps asks proportional to the relationship and protects the customer's goodwill.

---

## 2. When to Choose PB-15

**Choose it when:**
- Other playbooks are blocked by missing proof (no approved `claim_id` for the outcome you want to claim).
- There is a measurable success signal per customer (outcome achieved, health score, survey response).
- Someone owns the advocate relationship and can track asks so customers are not over-asked.

**Do not choose it when:**
- Retention is poor or satisfaction is unknown. Fix the product experience first.
- Customers are contractually barred from public endorsement (common in government, defense, some finance). Use anonymized proof and private references only.

---

## 3. Required Inputs

- [ ] Success signal per account (outcome reached, health score, survey score) and its data source.
- [ ] Ask log: every advocacy ask, by customer and contact, with date and response.
- [ ] Customer endorsement restrictions (contract clauses, sector rules).
- [ ] Legal-approved templates for quotes, case-study releases, and logo use.
- [ ] Referral incentive policy reviewed against gift and anti-bribery rules, and against the rules of each review site used.
- [ ] Claim-evidence library where approved proof is stored with `claim_id`, permission scope, and expiry date.

---

## 4. The Advocacy Ladder

```mermaid
flowchart LR
    T["Trigger: success moment\n(outcome reached, milestone,\nstrong survey response)"] --> R1["Rung 1: Rate or review\n(5 minutes)"]
    R1 --> R2["Rung 2: Approved quote\nor metric with permission"]
    R2 --> R3["Rung 3: Case study\nor short video"]
    R3 --> R4["Rung 4: Reference call\nfor active deals"]
    R4 --> R5["Rung 5: Referral intro\nto a peer"]
    R5 --> R6["Rung 6: Speaker or\nadvisory board"]
    R2 --> LIB["Claim-Evidence Library\n(claim_id, scope, expiry)"]
    R3 --> LIB
    LIB --> USE["Used by PB-01 to PB-14\nas approved proof"]
    R5 --> HR["Referred hand-raiser\nwarm intro meeting"]
```

Each rung is asked **only after the customer said yes to the previous one**, and never more than once per 60 days per contact (planning default).

---

## 5. Triggers & Asks

| Trigger (planning definition) | Rung to ask | Who asks | Channel |
| :--- | :--- | :--- | :--- |
| Customer reaches a defined outcome milestone | Rung 1 (review) | CSM | Email with direct link |
| Strong survey response (top score band) | Rung 1 or 2 | CSM | Reply to survey + email |
| Renewal signed with expansion | Rung 2 or 3 | CSM + marketing | Call, then email |
| Champion praises the product in a QBR | Rung 3 or 4 | CSM | In the QBR follow-up |
| Rung 3 completed and relationship strong | Rung 5 (referral) | AE or exec sponsor | Personal note |
| Repeated advocate | Rung 6 | Marketing lead | Invitation |

---

## 6. Branch Logic

```mermaid
flowchart TD
    C["Customer contact at success moment"] --> Q0{"Endorsement\nrestricted?"}
    Q0 -- "Yes" --> P["Private path only:\nanonymized proof,\nprivate references"]
    Q0 -- "No" --> Q1{"Asked anything\nin last 60 days?"}
    Q1 -- "Yes" --> W["Wait. No ask."]
    Q1 -- "No" --> Q2{"Highest rung\ncompleted?"}
    Q2 -- "None" --> A1["Ask Rung 1"]
    Q2 -- "Rung 1-2" --> A2["Ask next rung"]
    Q2 -- "Rung 3+" --> A3["Ask referral or\nreference, as needed"]
    A1 --> Q3{"Response?"}
    A2 --> Q3
    A3 --> Q3
    Q3 -- "Yes" --> LOG["Log, thank, deliver\nproof to library"]
    Q3 -- "No or declined" --> COOL["Log. Cool off 120 days.\nNever re-ask same rung twice"]
```

---

## 7. Referral Handoff Sequence

```mermaid
sequenceDiagram
    participant ADV as Advocate (customer)
    participant AE as AE / Exec sponsor
    participant PEER as Referred peer
    participant CRM as CRM
    AE->>ADV: Ask: is there a peer facing the same problem?
    ADV->>AE: Yes, with permission to mention them
    ADV->>PEER: Introduces AE (advocate sends, not AE)
    PEER->>AE: Replies to the intro
    AE->>CRM: Create opp, source = referral, link advocate
    AE->>ADV: Thank-you note and outcome update
    Note over AE,ADV: Incentive only if policy-compliant and disclosed
```

The **advocate sends the introduction**. An AE writing to a peer "on behalf of" a customer, without the customer sending it, is not a referral and erodes trust.

---

## 8. Hand-Raiser Path

- **Referral path:** the referred peer's reply is the hand-raise. Route to the AE within the declared-intent SLA in [SOP 05](../05-sops/05-lead-routing-and-speed-to-lead-sop.md).
- **Proof path:** proof does not create hand-raisers directly. It raises conversion inside other playbooks; measure it there (§10).

---

## 9. Exclusions & Fatigue Controls

- No asks to at-risk accounts, accounts with open escalations, or contacts who declined in the last 120 days.
- One ask per contact per 60 days across all teams. The ask log is the single source of truth; sales and marketing both check it.
- Proof expires: permissions and metrics carry an expiry date (planning default 12 months). Expired proof is removed from live assets.

---

## 10. Measurement & Attribution Caveats

1. **Proof value is measured where it is used.** Run a message test in a consuming playbook: the same asset with and without the named proof point, on matched audiences.
2. **Referral pipeline** is tracked by source = referral with advocate linked. Report win rate and cycle time separately; do not assume they are better.
3. **Review volume** is an operating metric, not an outcome.
4. Report ask fatigue: decline rate by rung. A rising decline rate means asks are too frequent or too big.

---

## 11. Test Plan

1. **Month 1:** Build the ask log and endorsement restrictions; backfill existing proof into the library with expiry dates.
2. **Months 2–3:** Run Rungs 1–3 on success triggers.
3. **Month 3:** Run one proof message test in a consuming playbook (for example PB-12's pricing objection asset).
4. **Month 4+:** Add referral asks for advocates at Rung 3+.

---

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Regulated or government customers | Anonymized metrics ("a regional health system") and private references only. |
| SMB with many small customers | Automate Rung 1 at scale; keep Rungs 3+ human-led. |
| Advisory or services | Rung 3 becomes a short outcome summary; Rung 5 (referral) is often the main pipeline source. |

---

## 13. Failure Modes

1. **Over-asking the same five happy customers.** Burns your best relationships. Use the ask log.
2. **Incentivized reviews that break site rules.** Can remove reviews or the listing. Check each site's policy.
3. **Stale proof.** A metric from a customer who later churned is a credibility risk. Expire proof.
4. **AE-sent "referrals."** Not a referral unless the advocate sends it.
5. **Measuring reviews instead of pipeline.** Reviews are input, not outcome.

---

## 14. Next Decision

- **Expand** rungs with high yes-rates.
- **Shrink** asks at rungs with rising decline rates.
- **Escalate** endorsement or incentive questions to legal before launch.

---

## 15. YAML Spec

```yaml
playbook_id: "PB-15"
name: "Customer Advocacy, Referral and Peer-Proof Flywheel"
status: "ESTABLISHED"
version: "1.0.0"
autonomy_tier: "L2_DRAFT_ONLY"
ladder: ["review", "approved_quote", "case_study", "reference_call", "referral_intro", "speaker_or_board"]
rules:
  ask_next_rung_only_after_yes: true
  min_days_between_asks_per_contact: 60      # ASSUMPTION
  cooloff_days_after_decline: 120            # ASSUMPTION
  advocate_sends_intro: true
  incentives: "policy_reviewed_and_disclosed_only"
proof_library:
  fields: ["claim_id", "permission_scope", "expiry_date", "source_account"]
  default_expiry_months: 12                  # ASSUMPTION
exclusions: ["at_risk", "open_escalation", "declined_last_120d", "endorsement_restricted_public"]
measurement:
  proof: "message_test_in_consuming_playbook"
  referral: "referral_sourced_sqo_win_rate_cycle_time"
  fatigue: "decline_rate_by_rung"
```

---

## Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nReviews + quotes"]
    L2["Level 2: Advanced\nFull ladder + proof library"]
    L3["Level 3: Expert\nReferral program + proof tests"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Rung 1-2 asks (reviews, approved quotes) at success moments; ask log. | Success signal; ask log. | Steady proof supply. |
| **2. Advanced** | Full ladder with case studies and references; claim library with expiry. | Legal templates. | Proof used across playbooks. |
| **3. Expert** | Referral program and proof message tests inside consuming playbooks. | Incentive policy review. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

---

## Related Playbooks & Templates

- [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [PB-14: Customer Expansion](./14-customer-expansion-and-cross-sell-waterfall.md) · [PB-01: YouTube Waterfall](./01-youtube-video-waterfall-to-handraiser.md) (consumes proof)
- [Foundations 03: Messaging & Positioning](../01-foundations/03-messaging-category-design.md) · [Methodology 03: Content Engines](../03-core-methodologies/03-content-engines-and-exec-brand.md)
- [Playbook Map](../PLAYBOOK-MAP.md)
