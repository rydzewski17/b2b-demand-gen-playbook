# AI-Assisted Email & Agent Guardrails

> **Applies to:** Any AI agent or assistant that researches, drafts, schedules, or sends email | **Primary Owner:** RevOps / GTM Engineering | **Co-Owners:** Head of Outbound, Legal or Privacy | **Review Cadence:** Monthly (error audit) / Quarterly (permissions)

---

## 1. Why Email Needs Strict Agent Rules

Email is personal, permanent, and fast. A wrong fact, a revealed tracking signal, or a sequence that ignores an opt-out reaches a real person and can create legal exposure. Agents make email work faster and more consistent, but only inside clear limits. This page defines what agents may do at each autonomy tier (see [PB-00](../07-agent-playbooks/00-agent-playbook-schema-and-lifecycle.md)).

---

## 2. Permissions by Task

| Task | Agent may | Human must |
| :--- | :--- | :--- |
| Account and contact research | Gather facts from approved public sources with links | Spot-check samples |
| Trigger detection | Flag triggers and propose the template ([doc 04](./04-cold-email-copy-library-and-teardowns.md)) | Approve new trigger types |
| Drafting cold email | Draft with cited facts and approved claims | **Review and send** every cold email unless a graduated experiment allows sampled review ([PB-70](../07-agent-playbooks/70-exp-ai-researched-outbound-with-human-review.md)) |
| Drafting nurture and lifecycle | Draft within approved templates | Approve before activation |
| Scheduling and pacing | Pace sends within volume plans | Change volume plans |
| Reply triage | Classify replies and draft responses | Send responses to interested, objection, and complaint replies |
| Opt-outs and suppression | **Apply immediately, automatically** | Audit monthly |
| Deliverability pause | **Pause automatically** when thresholds breach | Decide when to resume |
| New segment or new country | Prepare analysis | Approve (with legal for new countries) |

---

## 3. Draft-Review-Send Workflow

```mermaid
sequenceDiagram
    participant AG as Agent
    participant SRC as Approved Sources
    participant LIB as Claim Library
    participant REV as Human Reviewer
    participant SEQ as Sending Tool
    AG->>AG: Run pre-send gate (doc 02 section 7)
    AG->>SRC: Research account (cite each fact)
    AG->>LIB: Fetch approved proof (claim_id)
    AG->>REV: Draft + source links + template used
    REV->>REV: Check facts, tone, relevance, compliance
    alt Approved
        REV->>SEQ: Send from reviewer's mailbox
    else Rejected
        REV->>AG: Reason code for learning
    end
    SEQ->>AG: Replies, opt-outs, bounces
    AG->>SEQ: Stop sequence on any reply or opt-out
```

---

## 4. Hard Rules (Never)

1. **Never invent** facts, numbers, customer names, quotes, referrals, or prior conversations.
2. **Never use tracking-derived information** in the text (site visits, intent data, opens, clicks).
3. **Never use sensitive personal information** (health, family, religion, politics, personal social media) or guess it.
4. **Never send** to anyone on a suppression list, a customer (for cold outreach), or a contact with an open opportunity without the AE.
5. **Never disguise** an email as a reply or forward, or misstate who is sending.
6. **Never impersonate** a real person without their approval, and never send under a person's name without their review (unless a graduated experiment allows sampled review for that person).
7. **Never bypass** a deliverability pause, a volume cap, or an opt-out.
8. **Never auto-generate** AI voice, video avatars, or images of real people for outreach without explicit approval and disclosure (see [PB-71](../07-agent-playbooks/71-personalized-video-prospecting.md), [PB-111](../07-agent-playbooks/111-exp-consented-voice-ai-inbound-callback.md)).

---

## 5. Quality Checks the Agent Runs on Every Draft

| Check | Rule |
| :--- | :--- |
| Source coverage | Every personalized fact has a source link the reviewer can open |
| Claim coverage | Every number or outcome has a `claim_id` |
| Template fit | Draft follows the template for the detected reason; length within the planning default |
| Banned phrases | None of the banned phrases list (e.g., "I hope this finds you well", "just bumping", "revolutionize", fake "Re:") |
| Token check | No visible placeholders |
| Compliance footer | Identity, postal address, opt-out present |
| Tone | Peer-to-peer; no pressure, guilt, or flattery |
| Single ask | Exactly one call to action |

---

## 6. Prompt Skeleton for Drafting Agents

```text
ROLE: You draft a first-touch cold email for a human reviewer. You do not send.
INPUTS:
- Recipient: {name}, {role}, {company}
- Reason to write (trigger): {trigger_type} — {verified_fact} (source: {url})
- Template: {template_id from doc 04}
- Approved proof: {claim_id}: {claim_text}
RULES:
- Use only the facts above. If a fact is missing, write the segment version and say so in notes.
- 50-125 words. One idea. One ask that can be answered in one line.
- First sentence is about the recipient's situation.
- No tracking-derived facts. No invented numbers, names, or referrals.
- Subject: 2-5 words, lowercase, specific, not deceptive.
OUTPUT:
- subject, body, notes (sources used, anything uncertain)
```

---

## 7. Monitoring and Audit

- **Weekly:** reviewer rejection rate and reasons; factual errors caught; complaints and opt-outs per 1,000 sends.
- **Monthly:** random audit of sent emails for rule violations; prompt and template updates from rejection reasons.
- **Immediately:** any complaint that mentions privacy, legal action, or impersonation goes to a human owner and pauses the affected sequence.

---

## 8. Maturity Levels: Basic → Advanced → Expert

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Agents research and summarize; humans write and send. Opt-outs applied automatically. | Approved source list; suppression sync. | Research summaries pass spot checks. |
| **2. Advanced** | Agents draft from templates with cited facts; humans review every email; reply triage drafts. | Review workflow; claim library; banned-phrase list. | Rejection and error rates fall and stay low; PB-70 test passes. |
| **3. Expert** | Sampled review for high-confidence, segment-level drafts (only after PB-70 graduates); full review for Tier 1 and executives; automated pre-send gate and pause. | Graduated experiment; monitoring; audit trail. | Top level. |

---

## Related

- [03. Cold Outreach Email Strategy §14](./03-cold-outreach-email-strategy.md) · [06. Email Copywriting Standards](./06-email-copywriting-standards.md) · [02. Deliverability & Compliance](./02-deliverability-authentication-and-compliance.md)
- [PB-70: AI-Researched Outbound](../07-agent-playbooks/70-exp-ai-researched-outbound-with-human-review.md) · [PB-112: AI Claim Checker](../07-agent-playbooks/112-exp-ai-claim-compliance-checker.md) · [Methodology 05: AI-Native Outbound](../03-core-methodologies/05-ai-native-outbound-and-revops.md)
