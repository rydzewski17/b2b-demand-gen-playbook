# `[ESTABLISHED]` PB-40: Podcast Host-Read Ads with Vanity URLs & Self-Reported Attribution

> **Playbook ID:** `PB-40` | **Lifecycle Status:** `ESTABLISHED`: the mechanics are documented by platforms or are standard practice. Every threshold is a planning default until your own data replaces it (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)) | **Category:** Video & Paid Social | **Entry Level:** Basic | **Funnel Stage:** Creation | **Best Fit Motions:** All, especially SMB, Mid-Market, Advisory | **Autonomy Tier:** `L2`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| Host-read podcast ads are a standard media buy | **Established in practice** | Rates and formats vary by show. |
| Listeners rarely click; response is delayed and untracked | **Established in practice** | Use vanity URLs, codes, and SRA. |
| Pipeline per dollar | **Unknown until measured** | Per show. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Thesis

A trusted host describing your product to a niche audience is close to a peer recommendation. It is also nearly invisible to click tracking. PB-40 buys small tests on shows the ICP actually listens to, gives each show its own offer page and code, and reads results from SRA and branded search, not last-click reports.

## 2. When to Choose PB-40

**Choose it when:**
- Niche shows exist for your ICP.
- SRA field is live.
- A useful offer exists (guide, tool, trial extension).

**Do not choose it when:**
- You need fast, trackable results.
- No SRA.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Show shortlist with audience evidence (ask hosts for listener data).
- [ ] Vanity URL and code per show.
- [ ] Host brief with approved claims.
- [ ] SRA field.

## 4. Architecture

```mermaid
flowchart LR
    S0["Shortlist niche shows"]
    S1["Host-read brief with
approved claims"]
    S2["Vanity URL + code
per show"]
    S3["SRA and branded search
tracking"]
    S4["Renew shows with
SRA-backed pipeline"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Vanity URL visit | Any | Show-specific landing page |
| SRA mentions show or host | Any | Credit show |
| No SRA mentions after flight + 60 days | Per show | Do not renew |

## 6. Branch Logic

```mermaid
flowchart TD
    S["Show flight ends"] --> Q1{"SRA mentions or\ncode usage?"}
    Q1 -- "Yes" --> Q2{"Any SQOs?"}
    Q2 -- "Yes" --> R["Renew, longer flight"]
    Q2 -- "No" --> T["Test one more flight\nwith new offer"]
    Q1 -- "No" --> X["Do not renew"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nOne show test"]
    L2["Level 2: Advanced\nShow portfolio"]
    L3["Level 3: Expert\nHost partnerships"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | One niche show, 3–4 episodes, vanity URL and SRA. | SRA field; offer page. | At least one show produces SRA mentions. |
| **2. Advanced** | Portfolio of 3–5 shows; branded search monitored during flights; host-read creative tested. | Budget for multiple shows. | Clear winners by SRA-backed SQOs. |
| **3. Expert** | Long-term host partnerships, host-led content (PB-57 guesting, co-created episodes); geo or time-based branded search lift analysis. | Partnership agreements. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

Show-specific page with one offer; the hand-raise is the offer's normal path.

## 9. Exclusions & Fatigue Controls

- Shows without audience evidence.
- Unapproved claims in host reads.

## 10. Measurement & Attribution Caveats

1. SRA mentions and code usage per show.
2. Branded search during flights versus before.
3. Expect delayed effect; 60–90 day window.

## 11. Test Plan

1. Flight per show; renew only with SRA-backed SQOs.

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Enterprise | Executive-audience shows; offer = briefing. |
| SMB | Owner-operator shows; offer = trial. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Buying on download numbers alone.
2. No vanity URL or SRA.
3. Judging on clicks.

## 14. Next Decision

- Renew, test again, or drop each show.

## 15. YAML Spec

```yaml
playbook_id: PB-40
name: Podcast Host-Read Ads with Vanity URLs & Self-Reported Attribution
status: ESTABLISHED
version: 1.0.0
category: Video & Paid Social
entry_level: Basic
autonomy_tier: L2_DRAFT_ONLY
funnel_stage: Creation
triggers:
- signal: Vanity URL visit
  rule: Any
  action: Show-specific landing page
- signal: SRA mentions show or host
  rule: Any
  action: Credit show
- signal: No SRA mentions after flight + 60 days
  rule: Per show
  action: Do not renew
levels:
  basic: One niche show, 3–4 episodes, vanity URL and SRA.
  advanced: Portfolio of 3–5 shows; branded search monitored during flights; host-read creative tested.
  expert: Long-term host partnerships, host-led content (PB-57 guesting, co-created episodes); geo or time-based branded search
    lift analysis.
exclusions:
- Shows without audience evidence.
- Unapproved claims in host reads.
measurement:
  primary: SRA mentions and code usage per show.
```

---

## Related Playbooks & Templates

- [PB-57](./57-podcast-guest-tour.md) · [PB-101](./101-self-reported-attribution-rollout.md) · [PB-41](./41-newsletter-sponsorship-to-owned-list.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
