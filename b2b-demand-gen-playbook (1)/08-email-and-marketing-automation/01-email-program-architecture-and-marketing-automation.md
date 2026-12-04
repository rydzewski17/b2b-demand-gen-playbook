# Email Program Architecture & Marketing Automation

> **Applies to:** All motions | **Primary Owner:** Marketing Operations / RevOps | **Co-Owners:** Lifecycle Marketing, Head of Outbound, Customer Success Ops | **Review Cadence:** Monthly (program health) / Quarterly (architecture and data model)

---

## 1. Purpose

Most email problems are architecture problems: the same person gets a newsletter, a nurture email, an SDR sequence, and a renewal reminder on the same day, from four tools that do not know about each other. This page defines **which email streams exist, which system owns each, how people move between them, and which rules apply everywhere**, so every playbook in the repo can rely on one consistent setup.

---

## 2. Email Streams

| Stream | Purpose | Sender | System | Legal basis (summary) | Owner |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Transactional** | Receipts, password resets, product notifications | Product/system | Product email service | Necessary for the service | Engineering |
| **Lifecycle (product)** | Onboarding, activation, usage nudges | Product team or named CSM | MAP or product messaging tool | Service relationship; opt-out for promotional parts | Lifecycle / Growth |
| **Marketing nurture** | Educating opted-in leads by stage | Brand or named expert | Marketing automation platform (MAP) | Opt-in or lawful basis per country | Lifecycle Marketing |
| **Newsletter** | Editorial content subscribers asked for | Editor | MAP or newsletter tool | Subscription | Content |
| **Event** | Invitations, reminders, follow-ups | Event owner | MAP / event platform | Registration or lawful basis | Field / Events |
| **Sales sequences (warm)** | Follow-up to hand-raisers and active opportunities | AE or SDR | Sales engagement tool | Existing interaction | Sales |
| **Cold outreach** | First contact with prospects who have not engaged | Named SDR/AE | Sales engagement tool, separate domain | Country-dependent (see [doc 02 §6](./02-deliverability-authentication-and-compliance.md)) | Head of Outbound |
| **Customer marketing** | Adoption, expansion, advocacy, renewal | CSM or customer marketing | MAP + CS platform | Customer relationship | Customer Marketing |

---

## 3. Reference Architecture

```mermaid
flowchart LR
    subgraph DATA["Data layer"]
        CRM["CRM:\naccounts, contacts,\nopportunities, owners"]
        PROD["Product events"]
        CONSENT["Consent and\nsuppression store"]
    end

    subgraph ENGINES["Sending engines"]
        MAP["Marketing automation\n(nurture, newsletter,\nevents, customer)"]
        SEQ["Sales engagement\n(warm and cold\nsequences)"]
        TX["Transactional and\nproduct email"]
    end

    ORCH["Orchestration rules:\npriority, frequency cap,\nstream conflicts"]
    OUT["Recipient inbox"]
    FB["Feedback: replies, clicks,\nunsubscribes, complaints,\nbounces"]

    CRM --> ORCH
    PROD --> ORCH
    CONSENT --> ORCH
    ORCH --> MAP
    ORCH --> SEQ
    ORCH --> TX
    MAP --> OUT
    SEQ --> OUT
    TX --> OUT
    OUT --> FB
    FB --> UPD["Writes back to consent store\nand CRM within one sync cycle"]
```

**Key design rules**
1. **One consent and suppression store** read by every sending engine. An unsubscribe in any tool applies to every marketing and cold stream within the providers' time limits (2 days for bulk senders at Gmail and Yahoo; see doc 02).
2. **One owner field per contact** in the CRM decides who may email them (marketing, SDR, AE, CSM).
3. **Orchestration rules** decide what happens when a person qualifies for two streams at once (§5).

---

## 4. Lifecycle Stages and Stream Ownership

```mermaid
flowchart TD
    A["Unknown / prospect"] --> B["Subscriber or\nengaged lead"]
    B --> C["Hand-raiser\n(declared intent)"]
    C --> D["Open opportunity"]
    D --> E["Customer"]
    D --> F["Closed-lost"]
    A -.-> SA["Cold outreach\n(sales engagement)"]
    B -.-> SB["Nurture + newsletter\n(MAP)"]
    C -.-> SC["Speed-to-lead +\nwarm sequence"]
    D -.-> SD["AE only, marketing\nair cover"]
    E -.-> SE["Lifecycle + customer\nmarketing"]
    F -.-> SF["Win-back by\nloss reason (PB-13)"]
```

| Stage | Who may email | What they may send |
| :--- | :--- | :--- |
| Unknown / prospect | SDR/AE (cold, within doc 02 rules) | Cold sequences ([doc 03](./03-cold-outreach-email-strategy.md)) |
| Subscriber / engaged lead | Marketing | Nurture, newsletter, events |
| Hand-raiser | SDR/AE + marketing (paused nurture) | Speed-to-lead response and warm sequence ([SOP 05](../05-sops/05-lead-routing-and-speed-to-lead-sop.md)) |
| Open opportunity | AE only | Deal communication; marketing pauses promotional email ([PB-24](../07-agent-playbooks/24-in-pipeline-deal-acceleration-and-multithreading.md)) |
| Customer | CSM + customer marketing + product | Onboarding, adoption, expansion ([PB-14](../07-agent-playbooks/14-customer-expansion-and-cross-sell-waterfall.md)), newsletter |
| Closed-lost | AE (approved) + marketing | Win-back by trigger ([PB-13](../07-agent-playbooks/13-closed-lost-and-stalled-opportunity-reengagement.md)), newsletter if subscribed |

---

## 5. Orchestration Rules (Apply Everywhere)

| Rule | Planning default |
| :--- | :--- |
| **Priority when streams collide** | Transactional > active deal (AE) > hand-raiser sequence > customer lifecycle > nurture > newsletter > cold |
| **Global frequency cap** | No more than one promotional email per person per business day across all streams; a weekly cap set per segment |
| **Pause on stage change** | Entering hand-raiser or opportunity pauses nurture and cold sequences within one sync cycle |
| **Customer exclusion** | Customers never enter cold outreach or acquisition nurture |
| **Quiet periods** | Respect the recipient's local time; avoid weekend sends for B2B unless tested |
| **Suppression first** | Every send checks the consent and suppression store at send time, not only at list build |

---

## 6. Marketing Automation Building Blocks

| Block | What it is | Rules |
| :--- | :--- | :--- |
| **Triggers** | Behavior or data changes that start a flow (form fill, stage change, product event) | Triggers use reliable signals (form, click, product event, CRM change). Do not trigger on opens (unreliable; see [doc 07](./07-email-testing-and-measurement.md)) |
| **Segments** | Rules that group people (role, industry, stage, behavior) | Defined once, named consistently, reused across programs |
| **Flows** | Ordered steps with waits and branches | Each flow has an entry rule, exit rules, and an owner |
| **Exit rules** | Conditions that stop a flow | Every flow exits on: unsubscribe, hand-raise, opportunity created, customer, complaint |
| **Scoring** | Lead or account score | Validated against outcomes before use ([PB-104](../07-agent-playbooks/104-lead-to-account-scoring-migration.md)) |
| **Preference center** | Lets subscribers choose topics and frequency | Must include "unsubscribe from all marketing" |
| **Naming convention** | `stream_program_segment_version` (e.g., `nurture_midmarket-ops_v3`) | Aligned with [UTM & Campaign Taxonomy](../06-templates/05-utm-and-campaign-taxonomy.md) |

```mermaid
flowchart LR
    T["Trigger:\nform, product event,\nCRM change"] --> EN["Entry checks:\nconsent, suppression,\nstage, cap"]
    EN --> F1["Step 1 email"]
    F1 --> W["Wait"]
    W --> BR{"Exit condition met?"}
    BR -- "Yes" --> X["Exit and hand off\n(sales, CS, other flow)"]
    BR -- "No" --> F2["Next step"]
```

---

## 7. Governance

- **Program register:** every live flow listed with owner, entry/exit rules, last review date, and metrics.
- **Approval:** new flows and any change to entry/exit rules reviewed by Marketing Ops; legal review for new countries or new data uses.
- **Quarterly audit:** retire flows with no sends or poor results; check for overlapping flows hitting the same people.
- **Change log:** every flow change recorded with date and reason.

---

## 8. Maturity Levels: Basic → Advanced → Expert

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Separate tools for marketing and sales email with a shared unsubscribe list; welcome, newsletter, and event flows; exit on hand-raise. | MAP, CRM, sales engagement tool, sync of unsubscribes. | Unsubscribes and stage changes sync reliably. |
| **2. Advanced** | Stream map with ownership by stage; global frequency cap; flows triggered by CRM stage and product events; program register; preference center. | CRM-MAP-sequencer integration; product event feed. | Collisions are rare and programs have owners and metrics. |
| **3. Expert** | Central orchestration layer deciding the next best message across streams; account-level coordination with ABM (PB-23); automated pre-send gate (doc 02 §7). | Orchestration logic, data team, rules engine. | Top level. |

---

## Related

- [02. Deliverability, Authentication & Compliance](./02-deliverability-authentication-and-compliance.md) · [05. Lifecycle & Nurture Email Programs](./05-lifecycle-and-nurture-email-programs.md) · [07. Email Testing & Measurement](./07-email-testing-and-measurement.md)
- [SOP 05: Lead Routing & Speed-to-Lead](../05-sops/05-lead-routing-and-speed-to-lead-sop.md) · [Template 06: Marketing-Sales SLA](../06-templates/06-marketing-sales-sla-agreement.md) · [PB-107: Data Hygiene](../07-agent-playbooks/107-waterfall-enrichment-and-crm-data-hygiene.md)
