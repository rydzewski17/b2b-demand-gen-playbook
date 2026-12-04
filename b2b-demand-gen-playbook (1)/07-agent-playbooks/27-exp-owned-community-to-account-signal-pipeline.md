# `[EXPERIMENTAL]` PB-27: Owned Community → Consented Account Signals → Member-Initiated Hand-Raiser

> **Playbook ID:** `PB-27` | **Lifecycle Status:** `EXPERIMENTAL` (Sandbox 20% Pool) | **Funnel Stage:** Creation, adoption, and expansion through a community you run | **Best Fit Motions:** PLG/PLS, DevTools, Mid-Market with a practitioner audience; Enterprise via an executive council variant | **Autonomy Tier:** `L2` (agents summarize and score with consent; humans moderate and make any sales contact) | **Category:** Communities & Peer | **Entry Level:** Expert

---

## 0. Evidence Basis

| Layer | Status | Basis |
| :--- | :--- | :--- |
| Owned communities (Slack, Discord, forum, council) as a trust and adoption asset | **Established in practice as a channel** | Requires dedicated ownership; prerequisites in [Methodology 01 §4](../03-core-methodologies/01-dark-social-and-zero-click.md). |
| Using community activity as an account-level buying signal | **Hypothesis** | This playbook tests whether it predicts opportunities and whether members accept it. |
| Member trust when community data reaches sales | **Key risk** | Must be governed by explicit consent and clear community rules. |
| Activity thresholds, cadence, staffing | **Unvalidated assumptions** | Planning defaults. |

---

## 1. Hypothesis

**H1:** In an owned community where members have **opted in** to share their company and role, aggregated **account-level** community activity predicts opportunity creation, and offering help **only when members ask** produces more pipeline per account than the same accounts receive without the community, **without** lowering member retention or trust.

**What is uncertain:**
- Whether community activity predicts buying, or only reflects existing customers and fans.
- Whether members will opt in to company-level sharing.
- Whether any sales connection, however careful, drives members away.
- Time to effect: communities take many months to become active.

**Prerequisites (from Methodology 01):** a peer-to-peer problem bigger than your product; a dedicated community manager; a 12-month leadership commitment without short-term lead quotas. **If these are missing, do not run PB-27;** run [PB-26](./26-rented-community-expert-participation.md) instead.

---

## 2. Architecture

```mermaid
flowchart LR
    subgraph COMM["Owned Community"]
        J["Join: member chooses\nwhether to share company and role"]
        P["Participation:\nquestions, answers, events,\ntemplates used"]
    end

    subgraph GOV["Governance"]
        G1["Published rules:\nwhat data is used and how"]
        G2["Moderators, not sellers,\nrun the space"]
    end

    AGG["Agent: aggregate opted-in\nactivity to account level"]
    SCORE["Account community score\n(no message content used)"]
    TAL{"Account on TAL\nor ICP fit?"}
    PB23["Input to PB-23\naccount score"]
    ASK["Member-initiated paths:\nask an expert, office hours,\nrequest a review"]
    HR["Hand-raiser:\nmember asked for help"]
    NONE["Community value only.\nNo sales action"]

    J --> P
    G1 --> J
    G2 --> P
    P --> AGG
    AGG --> SCORE
    SCORE --> TAL
    TAL -- "Yes" --> PB23
    TAL -- "No" --> NONE
    P --> ASK
    ASK --> HR
```

**Two separate paths:** (1) account-level, consented, aggregate signals feed ABM scoring; (2) individual members reach sales **only by asking**. Message content is never used for sales targeting.

---

## 3. Required Inputs

- [ ] Community prerequisites met (above).
- [ ] Consent design: opt-in field for sharing company and role; published data-use rules; easy opt-out.
- [ ] Event schema: joins, posts, answers, event attendance, resource downloads (counts only).
- [ ] Member-initiated help paths (office hours, "ask an expert", "request a review").
- [ ] Member health metrics: active members, retention, and a periodic trust question in member surveys.
- [ ] Pre-registered test (§5).

---

## 4. Branch Logic

```mermaid
flowchart TD
    M["Community member"] --> Q1{"Opted in to share\ncompany and role?"}
    Q1 -- "No" --> ANON["Community value only.\nNever matched to an account"]
    Q1 -- "Yes" --> Q2{"Customer account?"}
    Q2 -- "Yes" --> CUS["Adoption and advocacy:\nPB-14, PB-15"]
    Q2 -- "No" --> Q3{"Member asked for help\nor a review?"}
    Q3 -- "Yes" --> HR["Route to expert,\nthen sales if member wants"]
    Q3 -- "No" --> Q4{"Account on TAL?"}
    Q4 -- "Yes" --> SIG["Aggregate activity feeds\nPB-23 account score only"]
    Q4 -- "No" --> COMM["Community value only"]
```

---

## 5. Bounded Test

```mermaid
sequenceDiagram
    participant OWN as Owner
    participant AG as Agent
    participant CM as Community Manager
    participant AE as AE
    participant CRM as CRM
    OWN->>AG: Pre-register: hypothesis, window, MDE, trust guardrail
    AG->>AG: Randomize opted-in TAL accounts: signal shared vs not shared with pod
    CM->>CM: Runs community the same for everyone
    AG->>AE: Account scores for treatment accounts only (aggregate, no content)
    AE->>AE: Uses score in pod prioritization, no outreach citing community
    CRM->>AG: Opportunities per account at day 180
    CM->>AG: Member retention and trust survey results by quarter
    AG->>OWN: Readout: predictive value, pipeline lift, trust guardrail
```

- **Question 1 (predictive value):** Among opted-in accounts, did higher community scores precede opportunities more often (180-day window)?
- **Question 2 (lift):** Randomize opted-in TAL accounts into "score shared with the sales pod" and "not shared". Compare opportunities per account.
- **Guardrail:** member retention and trust survey results must not fall below the pre-registered threshold. **A guardrail breach stops the test immediately.**

| Result | Decision |
| :--- | :--- |
| Predictive and lift with guardrail held | Graduate to `ESTABLISHED`; keep consent design unchanged |
| Predictive, no lift | Keep score as an input only; no sales prioritization |
| Not predictive | Stop using community data for sales; keep the community for its own value |
| Guardrail breach | Stop immediately; review consent and governance with members |

---

## 6. Exclusions & Fatigue Controls

- Never use message content for targeting; aggregate counts only.
- Never contact a member about their community activity.
- Members who opt out are removed from all scoring within one sync cycle.
- No sales staff as moderators.

---

## 7. Measurement & Attribution Caveats

1. Community members skew toward existing customers and enthusiasts; separate customers from prospects in every metric.
2. Opt-in members are self-selected; results apply to them, not to all members.
3. Long windows (180 days or more) are required.
4. Member health is a co-primary outcome, not an afterthought.

---

## 8. Failure Modes

1. **Launching an owned community without the prerequisites** (a ghost town).
2. **Treating community posts as leads.**
3. **Sales outreach that cites community activity.** Destroys trust.
4. **Hidden data use.** Rules must be published and consent explicit.

---

## 9. Next Decision

Graduate, keep as score input only, or stop using community data for sales. In every case the community continues if members value it.

---

## 10. YAML Spec

```yaml
playbook_id: "PB-27"
name: "Owned Community to Account-Signal Pipeline"
status: "EXPERIMENTAL"
version: "1.0.0"
autonomy_tier: "L2_DRAFT_ONLY"
budget_pool: "SANDBOX_20_PCT"
prerequisites: ["peer_problem_beyond_product", "dedicated_community_manager", "12_month_commitment_no_lead_quota"]
consent:
  opt_in_company_role_sharing: true
  published_data_use_rules: true
  opt_out_sync_cycles: 1
signals:
  use: ["post_count", "answer_count", "event_attendance", "resource_use"]
  never_use: ["message_content"]
  level: "account_aggregate"
routing:
  sales_contact_only_if_member_asks: true
  never_cite_community_activity: true
test:
  unit: "opted_in_tal_accounts"
  assignment: "random_score_shared_vs_not"
  window_days: 180
  guardrail: ["member_retention", "trust_survey"]
  mde: null                                # REQUIRED before launch
```

---

## Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nNot applicable"]
    L2["Level 2: Advanced\nNot applicable"]
    L3["Level 3: Expert\nConsented signal test"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Not applicable at Basic; run PB-26. | n/a | Owned community prerequisites met. |
| **2. Advanced** | Not applicable until the community is active. | n/a | Active opted-in members. |
| **3. Expert** | Randomized test of consented account signals with trust guardrail. | Consent design. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

---

## Related Playbooks & Templates

- [PB-26: Rented Community Participation](./26-rented-community-expert-participation.md) · [PB-23: Tiered ABM Orchestration](./23-tiered-abm-orchestration-1to1-1tofew-1tomany.md) · [PB-22: Peer Roundtable Series](./22-exp-private-peer-roundtable-series.md) · [PB-14: Customer Expansion](./14-customer-expansion-and-cross-sell-waterfall.md)
- [Methodology 01: Dark Social & Zero-Click](../03-core-methodologies/01-dark-social-and-zero-click.md) · [Template 04: Experiment Brief & Log](../06-templates/04-experiment-brief-and-log.md)
- [Playbook Map](../PLAYBOOK-MAP.md)
