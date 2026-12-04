# `[ESTABLISHED]` PB-18: Integration Partner & Marketplace Co-Marketing → Overlap-Account Co-Sell

> **Playbook ID:** `PB-18` | **Lifecycle Status:** `ESTABLISHED`: integration co-marketing, marketplace listings, and account-mapping co-sell are standard partner practice. Thresholds are planning defaults (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)). | **Funnel Stage:** Creation and capture through a partner's audience and trust | **Best Fit Motions:** PLG/PLS, Mid-Market, Enterprise with an ecosystem | **Autonomy Tier:** `L2` (anything involving partner data or partner-facing messages needs human approval) | **Category:** Partners & Ecosystem | **Entry Level:** Advanced

---

## 0. Evidence Basis

| Layer | Status | Basis |
| :--- | :--- | :--- |
| Joint content and webinars with integration partners | **Established in practice** | Standard partner marketing. |
| Account mapping to find overlap and co-sell | **Established in practice** | Account-mapping tools exist for this; what can be shared is set by each partner agreement and privacy law. |
| Marketplace listings as a capture channel | **Established in practice; volume varies widely** | Depends on the partner's marketplace traffic. |
| Partner-sourced versus partner-influenced pipeline | **Measurement convention, not fact** | Define it in writing with each partner before launch. |
| Overlap thresholds, cadences, co-sell SLAs | **Unvalidated assumptions** | Planning defaults. |

---

## 1. Thesis

A partner whose product your buyers already use has two things you lack: **their trust and their customer list**. Co-marketing borrows the trust (joint content about a workflow that uses both products). Account mapping uses the list carefully: you learn which accounts are their customers and your prospects, and the partner's account team makes a warm introduction.

PB-18 builds the integration story first, publishes it where buyers look (marketplaces, partner channels), then runs a co-sell motion only on mapped overlap accounts.

---

## 2. When to Choose PB-18

**Choose it when:**
- A working integration exists that solves a real workflow problem for shared customers.
- The partner has a meaningful customer base in your ICP and a partner team willing to co-market.
- A data-sharing agreement for account mapping can be signed.

**Do not choose it when:**
- The integration is shallow (a logo swap). There is no story to tell.
- The partner sees you as a competitor for the same budget.
- You cannot reciprocate (no audience or introductions to give back). Partnerships that only take do not last.

---

## 3. Required Inputs

- [ ] Integration documentation and one end-to-end use case with a customer outcome (`claim_id`).
- [ ] Partner agreement covering joint marketing, lead sharing rules, and data sharing for account mapping.
- [ ] Account-mapping setup (tool or secure manual process) with agreed fields only.
- [ ] Attribution convention agreed in writing: what counts as partner-sourced and partner-influenced.
- [ ] Named partner manager on both sides; named AE owners for overlap accounts.
- [ ] Marketplace listing access for the partner's marketplace, if one exists.

---

## 4. Architecture

```mermaid
flowchart LR
    subgraph BUILD["Build the Joint Story"]
        B1["Joint use-case guide\nworkflow across both products"]
        B2["Integration walkthrough\nvideo or tour"]
        B3["Marketplace listing\nmatched to use case"]
    end

    subgraph REACH["Borrowed Reach"]
        R1["Partner newsletter\nor community post"]
        R2["Joint webinar\nwith shared customer"]
        R3["Marketplace search\nand category pages"]
    end

    subgraph MAP["Account Mapping"]
        M1["Their customer,\nour prospect"]
        M2["Our customer,\ntheir prospect"]
        M3["Both prospects"]
    end

    subgraph COSELL["Co-Sell"]
        C1["Partner AE warm intro"]
        C2["We introduce partner\n(reciprocity)"]
        C3["Joint account ads\nand outreach"]
    end

    HR["Hand-raiser:\nIntegration walkthrough\nfor their stack"]

    B1 --> R1
    B2 --> R2
    B3 --> R3
    R1 --> HR
    R2 --> HR
    R3 --> HR
    M1 --> C1
    M2 --> C2
    M3 --> C3
    C1 --> HR
    C3 --> HR
```

---

## 5. Overlap Segments & Actions

| Segment | Meaning | Action | Owner |
| :--- | :--- | :--- | :--- |
| **Their customer, our prospect** | The account already trusts the partner | Partner AE introduces our AE with the joint use case | Partner AE → our AE |
| **Our customer, their prospect** | We hold the trust | We introduce the partner (reciprocity that keeps the partnership alive) | Our CSM or AE |
| **Both prospects** | Neither has trust yet | Joint account-level ads and a joint workshop invite | Both marketing teams |
| **Both customers** | Shared customers | Adoption content for the integration; advocacy candidates for [PB-15](./15-customer-advocacy-referral-flywheel.md) | Both CS teams |

---

## 6. Branch Logic

```mermaid
flowchart TD
    A["Mapped account"] --> Q1{"ICP Tier 1 or 2\nfor us?"}
    Q1 -- "No" --> X["No co-sell.\nGeneral partner content only"]
    Q1 -- "Yes" --> Q2{"Partner's customer?"}
    Q2 -- "Yes" --> Q3{"Partner AE agrees\nto introduce?"}
    Q3 -- "Yes" --> I["Warm intro\nwith joint use case"]
    Q3 -- "No" --> J["Joint account ads only,\nno partner name in outreach"]
    Q2 -- "No" --> Q4{"Our customer?"}
    Q4 -- "Yes" --> REC["Reciprocity:\nwe introduce partner"]
    Q4 -- "No" --> J
    I --> Q5{"Meeting within\n30 days?"}
    J --> Q5
    Q5 -- "Yes" --> OPP["Opportunity tagged\npartner-sourced or influenced\nper agreement"]
    Q5 -- "No" --> W["Wait for next trigger.\nRe-map quarterly"]
```

**Rule:** Never mention the partner relationship in outreach to an account unless the partner's account team has agreed. Mapping data tells you about overlap; it is not permission to name it.

---

## 7. Co-Sell Sequence

```mermaid
sequenceDiagram
    participant US as Our Partner Manager
    participant PM as Partner Manager
    participant PAE as Partner AE
    participant OAE as Our AE
    participant BUY as Buyer
    US->>PM: Monthly overlap list (agreed fields only)
    PM->>PAE: Suggested intros with joint use case
    PAE->>PM: Accept or decline per account
    PAE->>BUY: Intro email citing the workflow problem
    BUY->>OAE: Reply or meeting
    OAE->>US: Opportunity created, partner tagged
    US->>PM: Monthly report: intros, meetings, opps
    Note over US,PM: Reciprocal intros reported in the same review
```

---

## 8. Hand-Raiser Path

- **Offer:** an integration walkthrough on the buyer's actual stack ("see how the two tools work together for your workflow").
- **Landing page:** joint use-case page, co-branded only where the agreement allows.
- **Routing:** declared intent per [SOP 05](../05-sops/05-lead-routing-and-speed-to-lead-sop.md); partner tag set at creation.

---

## 9. Exclusions & Fatigue Controls

- Share only the fields the agreement allows. No contact-level data sharing unless the agreement and privacy law permit it.
- One partner intro per account per quarter (planning default).
- Exclude accounts where the partner relationship is strained (open escalations with the partner).

---

## 10. Measurement & Attribution Caveats

1. **Double counting is the main risk.** Both companies may claim the same opportunity. Agree the convention in writing.
2. **Partner-sourced** (the partner made the intro that started the opportunity) and **partner-influenced** (the partner touched an existing opportunity) are reported separately.
3. **Marketplace traffic** often converts slowly; use a 90-day window.
4. Compare win rate and cycle time of partner-sourced opportunities with net-new. Do not assume they are better.

---

## 11. Test Plan

1. **Quarter 1:** One partner. Build the joint use case, listing, and one joint webinar. Run the first mapping.
2. **Quarter 2:** Co-sell intros on overlap Tier 1/2 accounts. Track intro acceptance, meetings, and opportunities.
3. **Quarter review:** Decide to add a second partner, deepen this one, or stop.

---

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Large platform partner (marketplace-driven) | Focus on listing quality, reviews, and category placement; co-sell may be limited. |
| Peer-sized partner | Deep co-marketing and reciprocal intros. |
| Services partners (agencies, consultancies) | Their consultants recommend you; supply enablement and a referral path ([PB-15](./15-customer-advocacy-referral-flywheel.md)). |

---

## 13. Failure Modes

1. **Logo-swap partnerships** with no real workflow.
2. **One-way asks.** The partner stops engaging.
3. **Naming the partner in outreach without permission.**
4. **Over-sharing data** beyond the agreement.
5. **Unagreed attribution** that becomes a dispute.

---

## 14. Next Decision

- **Deepen** partners with accepted intros and opportunities.
- **Pause** partners whose intro acceptance stays low after one quarter.
- **Escalate** data-sharing or attribution disputes to partner leadership and legal.

---

## 15. YAML Spec

```yaml
playbook_id: "PB-18"
name: "Integration Partner and Marketplace Co-Marketing"
status: "ESTABLISHED"
version: "1.0.0"
autonomy_tier: "L2_DRAFT_ONLY"
prerequisites: ["working_integration", "partner_agreement", "data_sharing_terms", "attribution_convention"]
segments:
  their_customer_our_prospect: "partner_ae_intro"
  our_customer_their_prospect: "reciprocal_intro"
  both_prospects: "joint_account_ads_and_workshop"
  both_customers: "integration_adoption_and_advocacy"
rules:
  name_partner_only_with_permission: true
  agreed_fields_only: true
  max_intros_per_account_per_quarter: 1     # ASSUMPTION
measurement:
  report_separately: ["partner_sourced", "partner_influenced"]
  window_days: 90
```

---

## Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nJoint use-case content"]
    L2["Level 2: Advanced\nAccount mapping + co-sell"]
    L3["Level 3: Expert\nMulti-partner program"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Joint use-case guide and listing with one partner. | Working integration. | Partner traffic measurable. |
| **2. Advanced** | Account mapping and reciprocal co-sell intros. | Data-sharing agreement. | Intros produce opportunities. |
| **3. Expert** | Multi-partner program with attribution conventions and partner tiers. | Partner team. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

---

## Related Playbooks & Templates

- [PB-14: Customer Expansion](./14-customer-expansion-and-cross-sell-waterfall.md) · [PB-15: Advocacy & Referral](./15-customer-advocacy-referral-flywheel.md) · [PB-06: Live Workshop Waterfall](./06-webinar-and-live-workshop-conversion-waterfall.md)
- [Methodology 09: High-Traffic Acquisition Engines](../03-core-methodologies/09-high-traffic-b2b-acquisition-engines.md) · [Analytics 01: Hybrid Attribution](../04-measurement-and-analytics/01-hybrid-attribution-framework.md)
- [Playbook Map](../PLAYBOOK-MAP.md)
