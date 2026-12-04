# `[ESTABLISHED]` PB-14: Customer Expansion & Cross-Sell Waterfall (Health-Gated)

> **Playbook ID:** `PB-14` | **Lifecycle Status:** `ESTABLISHED`: health-gated expansion programs run jointly by marketing and customer success are standard practice for recurring-revenue businesses. Thresholds are planning defaults (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)). | **Funnel Stage:** Expansion (post-sale) | **Best Fit Motions:** PLG/PLS, Mid-Market, Enterprise | **Autonomy Tier:** `L2` for anything a customer sees outside the product; `L3` for audience builds and in-app message scheduling within approved templates | **Category:** Customer & Expansion | **Entry Level:** Advanced

---

## 0. Evidence Basis

| Layer | Status | Basis |
| :--- | :--- | :--- |
| Gating expansion offers on account health | **Established in practice** | Customer success practice: do not upsell at-risk accounts. |
| Usage limits and adjacent-team signals as expansion triggers | **Established in practice** | PLG/PLS practice; see [Motion 02](../02-gtm-motions/02-plg-and-product-led-sales.md). |
| Customer-list targeting on paid channels | **Established (platform-documented)** | Customer Match / Matched Audiences / Custom Audiences, subject to platform minimums and consent. |
| Expansion lift caused by marketing (versus CSM-led motion alone) | **Unknown until measured** | Requires an account-level holdout (§10). |
| Health score cut-offs, usage thresholds, cadences | **Unvalidated assumptions** | Calibrate from your own retention data. |

---

## 1. Thesis

The cheapest pipeline most B2B companies have is inside their own customer base, and the most damaging thing marketing can do there is pitch an unhappy customer. PB-14 puts **account health first**: only healthy accounts with a specific expansion signal get an expansion offer. Healthy accounts without a signal get adoption help, which creates the signal later. At-risk accounts get no marketing offer at all; they go to customer success.

---

## 2. When to Choose PB-14

**Choose it when:**
- There is a second product, a higher tier, more seats, or an add-on that a share of customers would benefit from.
- Product usage data and a health score (even a simple one) are available per account.
- Customer success agrees on ownership: who talks to the customer about money.

**Do not choose it when:**
- Gross retention is weak. Fix retention first; expansion on a leaking base hides the problem.
- There is no usage data. Run adoption campaigns only until there is.
- The add-on needs a separate buyer the customer has never met and there is no CSM or AE capacity to sell to them.

---

## 3. Required Inputs

- [ ] Account health score with a documented definition (usage trend, support load, sentiment, renewal date).
- [ ] Expansion signal definitions: seat utilization, feature-limit hits, new teams or regions, adjacent-role hiring, integration requests.
- [ ] Product catalog of expansion paths (tier upgrade, seats, add-on, new product) with who buys each.
- [ ] Renewal calendar and the commercial rule for expansion near renewal (coordinate with the account owner).
- [ ] Approved proof (`claim_id`) from customers who already expanded.
- [ ] Consent basis for using customer contact data in paid audiences, per region.

---

## 4. Architecture

```mermaid
flowchart LR
    subgraph DATA["Account Data (nightly)"]
        H["Health score"]
        U["Usage and limits"]
        S["External signals:\nhiring, new teams, M and A"]
    end

    G{"Health gate"}

    subgraph HEALTHY["Healthy accounts"]
        E1["Expansion signal present:\nOffer matched to signal"]
        E2["No signal:\nAdoption program"]
    end

    RISK["At risk:\nNo marketing offer.\nRoute to CS retention"]

    subgraph CH["Channels (CSM-coordinated)"]
        C1["In-app message"]
        C2["Customer-only webinar\nor office hours"]
        C3["LinkedIn: adjacent\nbuying committee"]
        C4["CSM or AE note"]
    end

    HR["Hand-raiser:\nExpansion assessment\nor add-on trial"]

    H --> G
    U --> G
    S --> G
    G -- "At risk" --> RISK
    G -- "Healthy" --> E1
    G -- "Healthy" --> E2
    E2 -. "Adoption creates\nsignal later" .-> E1
    E1 --> C1
    E1 --> C2
    E1 --> C3
    E1 --> C4
    C1 --> HR
    C2 --> HR
    C3 --> HR
    C4 --> HR
```

---

## 5. Signals → Offers

| Expansion signal (planning thresholds) | What it means | Offer | Primary channel |
| :--- | :--- | :--- | :--- |
| Seat utilization at or near the purchased limit | Team growth or wider rollout | Seat true-up with a volume tier explanation | CSM note + in-app |
| Repeated hits on a tier-gated feature | The user wants the higher tier's capability | Time-boxed trial of the higher tier | In-app |
| New department or region shows usage | Organic spread to a new team | Rollout kit for the new team + intro session | CSM + customer webinar |
| Hiring for roles that use the add-on | A new buyer is forming | Add-on use-case brief | LinkedIn to the adjacent role + AE |
| Integration request for a partner product | Workflow extension | Integration walkthrough ([PB-18](./18-integration-partner-and-marketplace-co-marketing.md)) | In-app + email |

---

## 6. Branch Logic

```mermaid
flowchart TD
    A["Customer account"] --> Q1{"Health: at risk?"}
    Q1 -- "Yes" --> R["Branch R: Retention only\nSuppress all expansion messages.\nCS owns."]
    Q1 -- "No" --> Q2{"Renewal within\n90 days?"}
    Q2 -- "Yes" --> RN["Branch N: Renewal window\nAccount owner decides\nwhether to bundle expansion"]
    Q2 -- "No" --> Q3{"Expansion signal\npresent?"}
    Q3 -- "No" --> AD["Branch A: Adoption\nOnboarding nudges, office hours,\nbest-practice content"]
    Q3 -- "Yes" --> EX["Branch E: Expansion\nSignal-matched offer\nacross approved channels"]
    EX --> Q4{"Hand-raise within\n30 days?"}
    Q4 -- "Yes" --> OPP["Expansion opportunity\nowned by AE or CSM"]
    Q4 -- "No" --> AD
    AD -. "Signal appears" .-> RC["Re-checked at next\nnightly sync"]
```

- **Branch R (at risk):** No expansion messages in any channel, including paid. Paid audiences must exclude these accounts within one sync cycle.
- **Branch N (renewal window):** Marketing pauses automated expansion messaging. The account owner chooses the commercial approach.
- **Branch A (adoption):** Helps customers reach the value that makes expansion natural. This is where most accounts sit.
- **Branch E (expansion):** One offer per signal, coordinated so the CSM knows before the customer sees anything.

---

## 7. Coordination Sequence

```mermaid
sequenceDiagram
    participant DW as Data Warehouse
    participant AG as Agent
    participant CSM as CSM / AE
    participant APP as In-App Messaging
    participant LI as LinkedIn
    DW->>AG: Nightly health, usage, signals
    AG->>AG: Apply health gate and renewal window
    AG->>CSM: Expansion candidate list with signal and offer
    CSM->>AG: Approve, defer, or block per account
    alt Approved
        AG->>APP: Schedule signal-matched in-app message
        AG->>LI: Add adjacent-role contacts to account list
        CSM->>CSM: Personal note within 5 business days
    else Blocked
        AG->>DW: Log reason, suppress 60 days
    end
    APP->>AG: Trial started or assessment requested
    AG->>CSM: Hand-raiser alert with usage context
```

---

## 8. Hand-Raiser Path

- **CTA options:** expansion assessment (for seats and rollout), higher-tier trial (for tier-gated features), add-on use-case session (for a new buyer).
- **Owner:** the AE or CSM named on the account. Hand-raisers never go to the net-new SDR queue.
- **CRM:** expansion opportunities use a distinct type so they do not inflate net-new pipeline.

---

## 9. Exclusions & Fatigue Controls

- Exclude at-risk accounts, accounts with open support escalations, accounts in renewal negotiation, and accounts with a procurement freeze.
- Maximum of one expansion offer per account per 30 days across all channels (planning default).
- Never show net-new acquisition ads to customers. Customer exclusion lists in other playbooks must be current.

---

## 10. Measurement & Attribution Caveats

1. **Expansion often happens without marketing.** Use an account-level holdout: a random share of eligible healthy accounts gets no marketing expansion touches for one quarter (CSM motion unchanged).
2. **Primary metric:** expansion pipeline and closed expansion revenue per 100 eligible accounts, by assignment.
3. **Guardrail:** churn and downgrade rate in the treated group must not exceed the holdout. An expansion program that raises churn is net negative.
4. Report expansion separately from net-new in every dashboard.

---

## 11. Test Plan

1. **Month 1:** Agree health and signal definitions with CS. Backtest: did past expansions show these signals beforehand?
2. **Months 2–4:** Run Branch E with a 20% account-level holdout.
3. **Quarter review:** Compare expansion revenue and churn by assignment. Keep signals that predicted expansion; drop the rest.

---

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Pure PLG, no CSMs | In-app and email only; the "CSM approval" step becomes a weekly human review of the candidate list. |
| Enterprise with account teams | Account team plan per Tier 1 customer; marketing supplies assets and adjacent-role air cover. |
| Multi-product company | Map each product's buyer; cross-sell only where the existing champion can introduce the new buyer. |

---

## 13. Failure Modes

1. **Upselling an unhappy customer.** Accelerates churn. The health gate is mandatory.
2. **Marketing surprising the CSM.** The customer hears an offer before their CSM knows. CSM approval comes first.
3. **Counting organic expansion as campaign-driven.** Use the holdout.
4. **Showing acquisition ads to customers.** Signals stale exclusion lists and wastes budget.
5. **Pitching near renewal without the account owner.** Can derail the renewal.

---

## 14. Next Decision

- **Scale** signals with lift and no churn penalty.
- **Rework** offers where hand-raises occur but close rates are low.
- **Escalate** if the treated group churns more than the holdout.

---

## 15. YAML Spec

```yaml
playbook_id: "PB-14"
name: "Customer Expansion and Cross-Sell Waterfall"
status: "ESTABLISHED"
version: "1.0.0"
autonomy_tier: "L2_DRAFT_ONLY"
health_gate:
  at_risk: "suppress_all_expansion_route_to_cs"
  renewal_window_days: 90
signals:
  seat_utilization: "near_limit"            # ASSUMPTION: define threshold from data
  tier_feature_hits: "repeated"
  new_team_usage: true
  adjacent_role_hiring: true
  integration_request: true
branches: ["retention_only", "renewal_window", "adoption", "expansion"]
rules:
  csm_approval_before_customer_contact: true
  max_offers_per_account_30d: 1
  expansion_opp_type_separate: true
exclusions: ["at_risk", "open_escalation", "renewal_negotiation", "procurement_freeze"]
measurement:
  primary: "expansion_revenue_per_100_eligible_accounts_by_assignment"
  guardrail: "churn_and_downgrade_rate_vs_holdout"
  holdout_share_pct: 20
```

---

## Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nHealth-gated adoption"]
    L2["Level 2: Advanced\nSignal-matched expansion"]
    L3["Level 3: Expert\nAccount holdout + churn guardrail"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Health gate and adoption program only; no expansion offers yet. | Health score. | Expansion signals defined and backtested. |
| **2. Advanced** | Signal-matched expansion offers with CSM approval. | Signals; CSM workflow. | Expansion pipeline measurable. |
| **3. Expert** | Account-level holdout with churn guardrail; expansion in PB-23 scoring. | Holdout design. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

---

## Related Playbooks & Templates

- [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [PB-15: Advocacy & Referral Flywheel](./15-customer-advocacy-referral-flywheel.md) · [PB-17: Trial Activation to PQL](./17-free-trial-activation-to-pql-handraiser.md) · [PB-18: Partner Co-Marketing](./18-integration-partner-and-marketplace-co-marketing.md)
- [Motion 02: PLG & PLS](../02-gtm-motions/02-plg-and-product-led-sales.md) · [Foundations 04: Unit Economics](../01-foundations/04-unit-economics-funnel-math.md)
- [Playbook Map](../PLAYBOOK-MAP.md)
