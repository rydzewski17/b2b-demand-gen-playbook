# `[ESTABLISHED]` PB-17: Free Trial / Freemium Activation → PQL Hand-Raiser

> **Playbook ID:** `PB-17` | **Lifecycle Status:** `ESTABLISHED`: activation milestones, product-qualified leads (PQLs), and sales-assist on qualified usage are standard PLG/PLS practice. All thresholds are planning defaults (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)). | **Funnel Stage:** Conversion inside the product | **Best Fit Motions:** PLG, PLS, High-Velocity SMB with a trial | **Autonomy Tier:** `L3` for in-app and lifecycle email within approved templates; `L2` for sales outreach copy | **Category:** Product-Led & Conversion | **Entry Level:** Basic

---

## 0. Evidence Basis

| Layer | Status | Basis |
| :--- | :--- | :--- |
| Defining an activation milestone ("aha" action) and guiding users to it | **Established in practice** | PLG practice; see [Motion 02](../02-gtm-motions/02-plg-and-product-led-sales.md). |
| PQL = usage signal + fit signal, routed to sales-assist | **Established in practice** | PLS practice. |
| Which milestone predicts conversion in *your* product | **Unknown until measured** | Must be found from your own data (§11, step 1). |
| Trial lengths, nudge timing, PQL score cut-offs | **Unvalidated assumptions** | Planning defaults. |

---

## 1. Thesis

In a product-led motion, the strongest hand-raise signal is not a form: it is **what the user does in the product**. A user who reached the activation milestone, invited teammates, and fits the ICP is a better sales conversation than most demo requests.

PB-17 sequences three jobs: get signups to the activation milestone, identify users who are both active and a good fit (PQLs), and offer those users a human at the moment help is most useful. Everyone else keeps self-serving. Sales time goes only where it changes the outcome.

---

## 2. When to Choose PB-17

**Choose it when:**
- There is a free trial or free tier with product analytics instrumented at the event level.
- A paid plan or sales-assisted tier exists above self-serve.
- Signups can be enriched with company data to judge fit.

**Do not choose it when:**
- Time-to-value takes weeks of implementation. Use a guided pilot instead of a self-serve trial.
- The product cannot be tried meaningfully without integration work the user cannot do alone.
- No one can staff sales-assist for PQLs. Then run the activation half only.

---

## 3. Required Inputs

- [ ] Event-level product analytics with user and workspace IDs.
- [ ] A candidate activation milestone, chosen from data (users who did X in the first N days converted more often; see §11).
- [ ] Enrichment for company size, industry, and role; a fit score with Tier 1/2/other.
- [ ] PQL definition = activation milestone reached + fit Tier 1/2 + at least one team signal (invite, second user, integration).
- [ ] In-app messaging tool and lifecycle email, with approved templates.
- [ ] Sales-assist owner with a response SLA for PQLs.

---

## 4. Architecture

```mermaid
flowchart LR
    subgraph ACQ["Signup Sources"]
        S1["Paid and organic\nsignup pages"]
        S2["PB-01, PB-02, PB-12\nmid-step traffic"]
    end

    SU["Signup\n(work email preferred)"]
    EN["Enrich: company,\nrole, fit tier"]

    subgraph ACT["Activation Track (Days 0-7)"]
        A1["Onboarding checklist\nto the milestone"]
        A2["Contextual in-app tips\nwhen stuck"]
        A3["Lifecycle emails\ntied to progress"]
    end

    G{"Milestone reached?"}

    subgraph PQ["PQL Track"]
        P1["Fit Tier 1-2\n+ team signal = PQL"]
        P2["Fit other = self-serve\nupgrade path"]
    end

    HR["Hand-raiser:\nIn-app talk to an expert\nor plan review"]
    PAY["Self-serve purchase"]

    S1 --> SU
    S2 --> SU
    SU --> EN
    EN --> A1
    A1 --> A2
    A2 --> A3
    A3 --> G
    G -- "Yes" --> P1
    G -- "Yes" --> P2
    P1 --> HR
    P2 --> PAY
```

---

## 5. Triggers & Thresholds (Planning Defaults)

| Signal | Definition | Action |
| :--- | :--- | :--- |
| `SIGNUP` | Account created | Start onboarding checklist; enrich |
| `STALLED_D2` | No milestone progress after 2 days | Contextual email showing the next single step |
| `MILESTONE` | Activation milestone reached | Congratulate; show the next value step |
| `TEAM_SIGNAL` | Second user invited, or integration connected | Add to PQL scoring |
| `PQL` | Milestone + fit Tier 1/2 + team signal | In-app expert offer + sales-assist alert |
| `LIMIT_HIT` | User hits a plan limit | Upgrade prompt with plan comparison |
| `TRIAL_END_D3` | 3 days before trial ends | Plan recommendation based on usage |

---

## 6. Branch Logic

```mermaid
flowchart TD
    U["New signup"] --> Q1{"Milestone within\nfirst 7 days?"}
    Q1 -- "No" --> B0["Branch 0: Not activated\nOne-step nudges, then\nbest-practice nurture"]
    Q1 -- "Yes" --> Q2{"Fit Tier 1 or 2?"}
    Q2 -- "No" --> B1["Branch 1: Activated, other fit\nSelf-serve upgrade path,\nno sales touch"]
    Q2 -- "Yes" --> Q3{"Team signal?"}
    Q3 -- "No" --> B2["Branch 2: Activated, good fit,\nsolo user. Prompt invite\nor integration"]
    Q3 -- "Yes" --> B3["Branch 3: PQL\nIn-app expert offer\n+ sales-assist alert"]
    B2 -. "Invite or integration" .-> B3
    B3 --> Q4{"Accepted help or\nupgraded?"}
    Q4 -- "Accepted help" --> OPP["Sales-assisted opp"]
    Q4 -- "Upgraded alone" --> PAY["Self-serve customer\nhand to PB-14"]
    Q4 -- "Neither by trial end" --> END["Trial-end plan recommendation\nthen 30-day nurture"]
```

- **Branch 0 (not activated):** The problem is the product experience or the onboarding. One clear next step per nudge, never a list. After 7 days without progress, switch to low-frequency best-practice content.
- **Branch 1 (activated, other fit):** Self-serve upgrade. Do not spend sales time.
- **Branch 2 (activated, good fit, solo):** The product is working for one person; the next value step is usually shared use. Prompt an invite or an integration.
- **Branch 3 (PQL):** Offer help inside the product first ("Want a 20-minute plan review with an expert?"). The sales-assist alert gives the rep the usage context. The rep's first message offers help with the user's actual setup.

---

## 7. Sales-Assist Sequence

```mermaid
sequenceDiagram
    participant USR as User
    participant APP as Product
    participant AG as Agent
    participant REP as Sales-Assist Rep
    participant CRM as CRM
    USR->>APP: Reaches milestone and invites a teammate
    APP->>AG: Events: milestone, team_signal
    AG->>AG: Check fit tier and exclusions
    AG->>APP: Show in-app expert offer
    AG->>REP: PQL alert with usage summary
    alt User accepts in-app offer
        USR->>APP: Books plan review
        APP->>CRM: Opportunity, source = PQL
    else No response in 2 days
        REP->>USR: Email offering help with their setup
    end
    USR->>APP: Upgrades or books
    AG->>APP: Stop PQL prompts
```

---

## 8. Hand-Raiser Path

- **Primary CTA:** in-app "talk to an expert" or "plan review", shown at a natural moment (after a milestone, at a limit).
- **Secondary:** sales-assist email after 2 days if the in-app offer was ignored (Tier 1/2 only).
- **Never** gate core trial value behind a sales call.

---

## 9. Exclusions & Fatigue Controls

- No sales-assist for freemail signups unless the workspace shows a company domain from teammates.
- In-app prompts: one offer at a time, never during the user's first session.
- Exclude existing customers' new workspaces from net-new PQL routing (route to the account owner instead).

---

## 10. Measurement & Attribution Caveats

1. **Activation milestone validity:** compare conversion of users who reached the milestone versus those who did not, **but** remember correlation is not causation: motivated users do everything more. Test nudges with a randomized split.
2. **Sales-assist value:** randomly hold out a share of PQLs from sales-assist (in-app offer only) and compare paid conversion and revenue per PQL.
3. **Primary metrics:** activation rate, PQL rate, PQL-to-paid, revenue per PQL by assignment.
4. **Guardrail:** self-serve conversion of non-PQLs must not drop when sales-assist is added.

---

## 11. Test Plan

1. **Step 1 (data):** From the last 90 days, list the actions taken in the first 7 days by users who later paid versus those who did not. Pick the candidate milestone with the clearest difference and a reasonable reach.
2. **Step 2 (onboarding):** Randomize a new checklist pointing at that milestone against the current onboarding. Primary: milestone rate within 7 days.
3. **Step 3 (sales-assist):** With PQLs defined, hold out 20–30% from sales outreach for one cycle. Compare revenue per PQL.

---

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Freemium (no end date) | Replace trial-end triggers with limit-hit triggers. |
| Higher ACV PLS | Add account-level aggregation: several users from one company = product-qualified account (PQA). |
| Developer tools | Milestones are technical (first API call, first deploy); sales-assist is a solutions engineer. |

---

## 13. Failure Modes

1. **Picking a vanity milestone** (logged in twice) that does not predict payment.
2. **Sending every signup to sales.** Burns reps and annoys self-serve buyers.
3. **Interrupting the first session** with an upsell prompt.
4. **Treating correlation as proof** that the milestone causes conversion. Randomize the nudges.
5. **No guardrail** on self-serve conversion when sales-assist is added.

---

## 14. Next Decision

- **Keep** the milestone if randomized nudges raise both milestone rate and paid conversion.
- **Replace** it if milestone rate rises but paid conversion does not.
- **Expand sales-assist** only if the holdout shows higher revenue per PQL.

---

## 15. YAML Spec

```yaml
playbook_id: "PB-17"
name: "Free Trial Activation to PQL Hand-Raiser"
status: "ESTABLISHED"
version: "1.0.0"
autonomy_tier: "L3_SUPERVISED_CLOSED_LOOP"
sales_copy_tier: "L2_DRAFT_ONLY"
activation:
  milestone: null                          # REQUIRED: chosen from data (step 1)
  window_days: 7
  stalled_nudge_after_days: 2              # ASSUMPTION
pql:
  definition: "milestone AND fit_tier IN [1,2] AND team_signal"
  team_signals: ["second_user_invited", "integration_connected"]
  sales_followup_after_days: 2
rules:
  no_prompt_first_session: true
  one_offer_at_a_time: true
  never_gate_core_trial_value: true
exclusions: ["freemail_without_company_teammates", "existing_customer_workspaces"]
measurement:
  primary: ["activation_rate", "pql_rate", "revenue_per_pql_by_assignment"]
  holdout_sales_assist_pct: [20, 30]
  guardrail: "non_pql_self_serve_conversion"
```

---

## Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nOnboarding to a milestone"]
    L2["Level 2: Advanced\nPQL + sales-assist"]
    L3["Level 3: Expert\nPQA + holdout"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Onboarding checklist to a data-chosen milestone. | Event analytics. | Milestone rate improves. |
| **2. Advanced** | PQL definition with in-app expert offer and sales-assist. | Enrichment; sales-assist staff. | PQLs convert. |
| **3. Expert** | Product-qualified accounts and sales-assist holdout. | Account aggregation. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

---

## Related Playbooks & Templates

- [PB-02: Interactive Tool Magnet](./02-interactive-tool-magnet-to-retargeting-blitz.md) · [PB-12: High-Intent Page Recovery](./12-high-intent-page-abandonment-recovery.md) · [PB-14: Customer Expansion](./14-customer-expansion-and-cross-sell-waterfall.md) · [PB-21: AI Chat Concierge](./21-exp-ai-chat-concierge-inbound-qualification.md)
- [Motion 02: PLG & PLS](../02-gtm-motions/02-plg-and-product-led-sales.md) · [Analytics 04: Experimentation](../04-measurement-and-analytics/04-experimentation-and-growth-loops.md)
- [Playbook Map](../PLAYBOOK-MAP.md)
