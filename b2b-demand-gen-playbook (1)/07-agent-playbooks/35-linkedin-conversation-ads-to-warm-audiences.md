# `[ESTABLISHED]` PB-35: LinkedIn Message & Conversation Ads to Warm Audiences Only

> **Playbook ID:** `PB-35` | **Lifecycle Status:** `ESTABLISHED`: the mechanics are documented by platforms or are standard practice. Every threshold is a planning default until your own data replaces it (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)) | **Category:** Video & Paid Social | **Entry Level:** Advanced | **Funnel Stage:** Consideration → hand-raiser | **Best Fit Motions:** Mid-Market, Enterprise | **Autonomy Tier:** `L2`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| LinkedIn sponsored messaging (message and conversation ads) delivers to members' inboxes with frequency limits | **Established (platform-documented)** | LinkedIn ads documentation; delivery rules vary by region. |
| Cold sponsored messages are often perceived as spam | **Known risk** | Practitioner consensus; protect brand. |
| Effect on hand-raisers among warm audiences | **Unknown until measured** | Holdout within warm audience. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Thesis

An inbox message is the most intrusive paid format on LinkedIn. Sent cold, it reads as spam. Sent to someone who just registered for your event or read half your document, it is a timely, personal-feeling follow-up. PB-35 restricts sponsored messaging to warm audiences and uses conversation ads' button paths to let the buyer pick their next step.

## 2. When to Choose PB-35

**Choose it when:**
- Warm audiences exceed LinkedIn's minimum size.
- There is a clear next-step menu (e.g., get the recording, book a session, get the checklist).
- Sender is a real, recognizable person who agrees.

**Do not choose it when:**
- Only cold lists available.
- Region restrictions on sponsored messaging apply.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Warm audiences: event registrants, document readers, 50%+ video viewers, site visitors.
- [ ] Sender profile approval.
- [ ] Conversation tree with 2–3 paths.
- [ ] Lead Gen Form or landing page per path.

## 4. Architecture

```mermaid
flowchart LR
    S0["Warm audience only"]
    S1["Conversation ad from
a named person"]
    S2["Buyer picks a path:
resource, session, or not now"]
    S3["Path-specific follow-up"]
    S4["Hand-raisers routed,
'not now' suppressed 60 days"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Event registrant | Within 3 days after event | Recording + book-a-session path |
| Document reader | Preview read, no unlock | Checklist path |
| 'Not now' click | Any | Suppress from messaging 60 days |

## 6. Branch Logic

```mermaid
flowchart TD
    M["Warm member receives message"] --> Q1{"Clicked a path?"}
    Q1 -- "Book session" --> HR["Hand-raiser:\nroute per SOP 05"]
    Q1 -- "Get resource" --> NUR["Deliver resource,\nnurture"]
    Q1 -- "Not now" --> SUP["Suppress 60 days"]
    Q1 -- "No click" --> CAP["No second message\nfor 30 days"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nRegistrant follow-up"]
    L2["Level 2: Advanced\nTrees per warm source"]
    L3["Level 3: Expert\nStage-aware, AE sender"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | One conversation ad to event registrants with three paths. | Event audience above minimum; sender approval. | Path clicks and hand-raisers are measurable. |
| **2. Advanced** | Separate trees per warm source; Lead Gen Forms per path; 'not now' suppression synced. | Multiple warm audiences; CRM sync. | Holdout shows lift over standard retargeting. |
| **3. Expert** | Message trees chosen per account stage from PB-23; sender = account's AE where approved. | Account stage data; AE participation. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

The 'book a session' path is the hand-raise; it opens a calendar or a 2-field form.

## 9. Exclusions & Fatigue Controls

- Cold audiences.
- Customers (unless running an expansion variant).
- Anyone who clicked 'not now' in the last 60 days.

## 10. Measurement & Attribution Caveats

1. Hold out part of the warm audience; compare hand-raisers per 1,000 members.
2. Track negative feedback signals the platform reports.
3. Judge on SQOs.

## 11. Test Plan

1. Warm audience split 80/20 for 6 weeks; primary metric hand-raisers per 1,000.

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Enterprise | Sender is the AE or exec sponsor. |
| Mid-market | Sender is a subject-matter expert. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Messaging cold lists.
2. Generic sender page.
3. Re-messaging people who said not now.

## 14. Next Decision

- Keep for sources with lift; drop the others.

## 15. YAML Spec

```yaml
playbook_id: PB-35
name: LinkedIn Message & Conversation Ads to Warm Audiences Only
status: ESTABLISHED
version: 1.0.0
category: Video & Paid Social
entry_level: Advanced
autonomy_tier: L2_DRAFT_ONLY
funnel_stage: Consideration → hand-raiser
triggers:
- signal: Event registrant
  rule: Within 3 days after event
  action: Recording + book-a-session path
- signal: Document reader
  rule: Preview read, no unlock
  action: Checklist path
- signal: '''Not now'' click'
  rule: Any
  action: Suppress from messaging 60 days
levels:
  basic: One conversation ad to event registrants with three paths.
  advanced: Separate trees per warm source; Lead Gen Forms per path; 'not now' suppression synced.
  expert: Message trees chosen per account stage from PB-23; sender = account's AE where approved.
exclusions:
- Cold audiences.
- Customers (unless running an expansion variant).
- Anyone who clicked 'not now' in the last 60 days.
measurement:
  primary: Hold out part of the warm audience; compare hand-raisers per 1,000 members.
```

---

## Related Playbooks & Templates

- [PB-06](./06-webinar-and-live-workshop-conversion-waterfall.md) · [PB-20](./20-exp-linkedin-video-quartile-waterfall.md) · [PB-34](./34-linkedin-document-ads-preview-gated.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
