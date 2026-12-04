# `[ESTABLISHED]` PB-36: Meta & Instagram Retargeting for SMB and Owner-Operator Buyers

> **Playbook ID:** `PB-36` | **Lifecycle Status:** `ESTABLISHED`: the mechanics are documented by platforms or are standard practice. Every threshold is a planning default until your own data replaces it (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)) | **Category:** Video & Paid Social | **Entry Level:** Basic | **Funnel Stage:** Consideration → capture | **Best Fit Motions:** High-Velocity SMB, PLG, Services | **Autonomy Tier:** `L3`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| Meta custom audiences, lookalikes, and Conversions API | **Established (platform-documented)** | Meta business documentation. |
| Meta's B2B job-title targeting is limited compared with LinkedIn | **Established in practice** | Use first-party audiences instead. |
| Lead quality from Meta lead forms | **Known risk** | Instant forms are low-friction; quality varies; measure SQO rate. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Thesis

Small-business owners and operators often spend more time on Facebook and Instagram than on LinkedIn, and Meta impressions are usually cheaper. Meta cannot target B2B roles precisely, so PB-36 uses it where its data is strong: **retargeting** your own visitors and **lookalikes of qualified customers**, with Conversions API sending qualified outcomes back.

## 2. When to Choose PB-36

**Choose it when:**
- Buyers are owners, operators, or small teams.
- Site traffic or customer list is large enough for audiences.
- Conversions API can send qualified events.

**Do not choose it when:**
- Enterprise buying committees (low fit).
- No qualified-event feedback (Meta will optimize to junk).

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Pixel + Conversions API with qualified events.
- [ ] Customer list (consented) for lookalikes.
- [ ] Short vertical creative (15–30s).
- [ ] Audience Network off unless tested.

## 4. Architecture

```mermaid
flowchart LR
    S0["Site visitors and
qualified-customer lookalikes"]
    S1["Short vertical proof
creative"]
    S2["Offer: trial, tool,
or short demo"]
    S3["CAPI sends qualified
events back"]
    S4["Judge on SQOs or paid
conversions"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Visitor 0–14 days | Any product page | Proof + offer creative |
| Lookalike of paying customers | Small percentage lookalike | Cold proof creative |
| Lead form submit | Instant form | Qualification step before sales |

## 6. Branch Logic

```mermaid
flowchart TD
    U["Meta user reached"] --> Q1{"Source?"}
    Q1 -- "Site visitor" --> R["Retarget: proof + offer"]
    Q1 -- "Lookalike" --> L["Cold proof creative"]
    R --> Q2{"Converted?"}
    L --> Q2
    Q2 -- "Yes, qualified" --> CAPI["CAPI qualified event\nto improve bidding"]
    Q2 -- "Yes, not qualified" --> ZERO["Send no value event"]
    Q2 -- "No" --> CAP["Frequency cap"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nVisitor retargeting"]
    L2["Level 2: Advanced\nLookalikes + CAPI"]
    L3["Level 3: Expert\nValue bidding + holdout"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Retargeting site visitors with proof video; Audience Network off. | Pixel; customer exclusion. | Retargeting produces measurable qualified conversions. |
| **2. Advanced** | Lookalikes from paying customers; Conversions API sending qualified events; instant-form qualification questions. | CAPI; consented customer list. | Qualified-event bidding holds lead quality. |
| **3. Expert** | Value-based bidding on customer value; geo holdout for incrementality. | Value data; geo split. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

Trial start, tool use, or a short demo booking; instant forms include a qualifying question so sales only sees fits.

## 9. Exclusions & Fatigue Controls

- Customers.
- Audience Network unless tested.
- Non-target countries.

## 10. Measurement & Attribution Caveats

1. Judge on SQOs or paid conversions, not leads.
2. Holdout region for incrementality at Level 3.
3. Instant form leads tracked separately.

## 11. Test Plan

1. Two-cell test: retargeting only vs retargeting + lookalikes, 6 weeks, SQO primary.

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Services firms | Offer = audit or consultation. |
| PLG | Offer = free trial with onboarding. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Optimizing to raw leads.
2. Leaving Audience Network on by default.
3. Running for enterprise committees.

## 14. Next Decision

- Keep, limit to retargeting, or stop.

## 15. YAML Spec

```yaml
playbook_id: PB-36
name: Meta & Instagram Retargeting for SMB and Owner-Operator Buyers
status: ESTABLISHED
version: 1.0.0
category: Video & Paid Social
entry_level: Basic
autonomy_tier: L3_SUPERVISED_CLOSED_LOOP
funnel_stage: Consideration → capture
triggers:
- signal: Visitor 0–14 days
  rule: Any product page
  action: Proof + offer creative
- signal: Lookalike of paying customers
  rule: Small percentage lookalike
  action: Cold proof creative
- signal: Lead form submit
  rule: Instant form
  action: Qualification step before sales
levels:
  basic: Retargeting site visitors with proof video; Audience Network off.
  advanced: Lookalikes from paying customers; Conversions API sending qualified events; instant-form qualification questions.
  expert: Value-based bidding on customer value; geo holdout for incrementality.
exclusions:
- Customers.
- Audience Network unless tested.
- Non-target countries.
measurement:
  primary: Judge on SQOs or paid conversions, not leads.
```

---

## Related Playbooks & Templates

- [PB-33](./33-cross-channel-retargeting-recency-ladder.md) · [PB-17](./17-free-trial-activation-to-pql-handraiser.md) · [PB-02](./02-interactive-tool-magnet-to-retargeting-blitz.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
