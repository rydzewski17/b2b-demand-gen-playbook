# `[ESTABLISHED]` PB-23: Tiered ABM Orchestration (1:1 / 1:Few / 1:Many) → Account-Stage Progression

> **Playbook ID:** `PB-23` | **Lifecycle Status:** `ESTABLISHED`: tiered account-based marketing with account-stage progression is standard enterprise practice (strategy in [Motion 01](../02-gtm-motions/01-enterprise-abm-sales-led.md)). Tier sizes, stage thresholds, and cadences are planning defaults (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)). | **Funnel Stage:** Whole funnel, measured at account level | **Best Fit Motions:** Enterprise ABM, Mid-Market Sales-Led with a target account list | **Autonomy Tier:** `L3` for 1:Many audience and ad operations; `L2` for anything 1:Few or 1:1 (named-account content and outreach) | **Category:** ABM & Enterprise | **Entry Level:** Advanced

---

## 0. Evidence Basis

| Layer | Status | Basis |
| :--- | :--- | :--- |
| Tiering accounts by value and fit, with deeper investment per account at higher tiers | **Established in practice** | ABM practice; see [Motion 01 §2](../02-gtm-motions/01-enterprise-abm-sales-led.md). |
| Account-list targeting on LinkedIn and other platforms | **Established (platform-documented)** | LinkedIn company lists must match at least 300 member accounts before an ad set delivers. |
| Account-stage progression (unaware → aware → engaged → MQA → opportunity) | **Established as a framework** | Stage definitions are yours to set; they are not platform facts. |
| Pipeline caused by the program | **Unknown until measured** | Requires matched or randomized control accounts (§10). |
| Tier sizes, engagement scores, cadences, budget split | **Unvalidated assumptions** | Planning defaults. |

---

## 1. Thesis

In a finite account universe, demand generation is an **account progression** problem. PB-23 is the orchestration layer: it does not invent new tactics, it decides **which existing playbook runs on which account, at which tier, at which stage**, and it keeps sales and marketing working the same list.

The rule is simple: **depth of investment follows account value, and the next play follows the account's current stage.** A 1:1 account at the "engaged" stage gets a different play from a 1:Many account at the same stage.

---

## 2. When to Choose PB-23

**Choose it when:**
- There is an agreed target account list (TAL) owned jointly by sales and marketing.
- ACV justifies account-level investment (roughly the bands in [Motion 05](../02-gtm-motions/05-motion-selection-matrix.md)).
- Account-level engagement data exists or can be assembled (web visits matched to accounts, ad engagement, CRM activity, intent where available).
- AEs agree to work the same accounts marketing invests in.

**Do not choose it when:**
- Sales and marketing cannot agree on one list. ABM without a shared list is just targeted advertising.
- The ICP is broad and the account universe very large. Use capture plays and [PB-01](./01-youtube-video-waterfall-to-handraiser.md) instead.
- Account matching is unreliable and cannot be improved. Stage measurement will be noise.

---

## 3. Required Inputs

- [ ] Target account list with tier assignment, owner AE, and reason for inclusion.
- [ ] Stage definitions and the engagement score that moves an account between stages (written, versioned).
- [ ] Buying-committee map per Tier 1 account (roles, known contacts) using [Template 01](../06-templates/01-icp-and-buying-committee-canvas.md).
- [ ] Account-match method for web visits and its known accuracy.
- [ ] Play library: which playbooks are available for each tier and stage (§5).
- [ ] Pod cadence (weekly) and decision log.
- [ ] Control accounts: matched accounts held out of the program, or a randomized split for 1:Many.

---

## 4. Architecture

```mermaid
flowchart TD
    TAL["Target account list\nowned by sales and marketing"] --> TIER{"Tier by value\nand fit"}
    TIER -- "Tier 1: 1:1" --> T1["Account plan per account\nCustom content, exec program,\nPB-16 dinners, PB-19 mail"]
    TIER -- "Tier 2: 1:Few" --> T2["Cluster plan per vertical\nor use case: PB-09 pods,\nPB-06 workshops"]
    TIER -- "Tier 3: 1:Many" --> T3["Programmatic plays:\nPB-04 LinkedIn, PB-01 video,\nPB-10 signal blitz"]
    T1 --> SCORE["Account engagement score\n(web, ads, email, events, intent)"]
    T2 --> SCORE
    T3 --> SCORE
    SCORE --> STAGE{"Account stage"}
    STAGE -- "Unaware or aware" --> AWARE["Awareness plays\nfor the tier"]
    STAGE -- "Engaged" --> ENG["Mid-funnel plays:\nworkshop, assessment, dinner"]
    STAGE -- "MQA" --> MQA["Sales action within\nagreed SLA"]
    MQA --> OPP["Opportunity:\nhand to PB-24 acceleration"]
```

---

## 5. Tier × Stage Play Matrix

Planning sizes: Tier 1 is a few dozen accounts per team, Tier 2 is clusters of 10–50, Tier 3 is hundreds to thousands.

| Stage (planning definition) | Tier 1 (1:1) | Tier 2 (1:Few) | Tier 3 (1:Many) |
| :--- | :--- | :--- | :--- |
| **Unaware** (no engagement in 90 days) | Exec POV content to named roles; account research | Vertical POV content to the cluster | [PB-01](./01-youtube-video-waterfall-to-handraiser.md) or [PB-04](./04-linkedin-thought-leader-to-search-and-abx-harvest.md) at account-list level |
| **Aware** (some ad or content engagement) | Custom account brief; AE warm intro attempt | Cluster workshop invite ([PB-06](./06-webinar-and-live-workshop-conversion-waterfall.md)) | Retargeting with proof |
| **Engaged** (multiple people, multiple touches) | [PB-16](./16-executive-dinner-and-field-event-waterfall.md) dinner, [PB-19](./19-tier1-direct-mail-and-digital-surround.md) mail | [PB-09](./09-exp-micro-vertical-programmatic-abx-pods.md) vertical assessment | [PB-10](./10-exp-dark-funnel-trigger-to-instant-surround-sound.md) on signal spike |
| **MQA** (score above threshold plus one high-intent action) | AE + exec sponsor outreach, same week | SDR + AE outreach within SLA | SDR outreach within SLA |
| **Opportunity** | [PB-24](./24-in-pipeline-deal-acceleration-and-multithreading.md) | PB-24 | PB-24 (lighter) |

**Account stage is set by the score, not by the play that ran.** Plays are inputs; stage is the measured result.

---

## 6. Branch Logic: Weekly Pod Decision

```mermaid
flowchart TD
    A["Account in weekly pod review"] --> Q1{"Open opportunity?"}
    Q1 -- "Yes" --> ACC["Move to PB-24\ndeal acceleration"]
    Q1 -- "No" --> Q2{"Stage moved up\nsince last review?"}
    Q2 -- "Yes" --> NEXT["Start next-stage play\nfor this tier"]
    Q2 -- "No" --> Q3{"Stuck in same stage\nfor 60+ days?"}
    Q3 -- "No" --> KEEP["Keep current play.\nNo change"]
    Q3 -- "Yes" --> Q4{"Any engagement\nfrom new roles?"}
    Q4 -- "Yes" --> MT["Multithread: target\nthe newly engaged roles"]
    Q4 -- "No" --> Q5{"Still a fit?\n(AE confirms)"}
    Q5 -- "Yes" --> SWAP["Change one play variable\n(offer, channel, or role)"]
    Q5 -- "No" --> DOWN["Move down a tier\nor off the list"]
```

**One change per account per review.** Changing everything at once makes it impossible to learn which play moved the account.

---

## 7. Pod Coordination Sequence

```mermaid
sequenceDiagram
    participant AG as Agent
    participant MKT as ABM Lead
    participant AE as AE
    participant SDR as SDR
    participant ADS as Ad Platforms
    AG->>AG: Nightly account scores and stage changes
    AG->>MKT: Weekly pod pack: stage moves, stuck accounts, new roles engaged
    MKT->>AE: Pod review (30 minutes)
    AE->>MKT: Confirm fit, add context, approve Tier 1 actions
    MKT->>AG: Approved play changes per account
    AG->>ADS: Update account lists and creative per tier and stage
    AG->>SDR: MQA tasks with account context, no surveillance language
    SDR->>AE: Meetings booked
    AG->>MKT: Log decisions and outcomes
```

---

## 8. Hand-Raiser Path

- **MQA** (marketing-qualified account) is the account-level hand-raise: engagement score above threshold **plus** at least one high-intent action (demo request, pricing visit by a known role, workshop attendance by a senior role). Score alone does not make an MQA.
- MQAs route to the owning AE with the engaged roles, the plays they touched, and the stated problems (from events or forms).

---

## 9. Exclusions & Fatigue Controls

- Customers move to [PB-14](./14-customer-expansion-and-cross-sell-waterfall.md); they are never on the acquisition TAL.
- Accounts with open opportunities leave acquisition plays and enter PB-24.
- Per-person frequency caps apply even when an account is Tier 1; a small buying committee sees every impression.
- Do not run two Tier 1 plays on the same person in the same week (for example a dinner invite and a mailer).

---

## 10. Measurement & Attribution Caveats

1. **Account level, not lead level.** Report stage progression, MQAs, opportunities, pipeline value, and win rate per account.
2. **Control accounts:** for Tier 3, randomize a share of the list into a no-program control. For Tiers 1–2, use matched accounts (same segment, size, prior engagement), recognizing that matching is weaker than randomization.
3. **Engagement scores are internal constructs.** Validate them: did higher-scored accounts open opportunities more often over the following 90–180 days?
4. **Long cycles.** Judge Tier 1 on 6–12 month windows; report leading indicators (stage progression, committee breadth) in between.
5. **Account-match error** inflates or deflates engagement. Report match confidence.

---

## 11. Test Plan

1. **Quarter 1:** Build TAL, tiers, stage definitions, and score. Backtest the score against past opportunities.
2. **Quarter 1–2:** Run Tier 3 with a randomized 20% control; run Tiers 1–2 with matched controls.
3. **Each quarter:** Compare opportunity rate and pipeline per account against controls. Re-tier accounts, adjust the score, and retire plays that do not move stages.

---

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Mid-market | Mostly Tier 3 with a small Tier 2; Tier 1 only for strategic logos. |
| Few accounts, very high ACV | Mostly Tier 1; buying-committee mapping and exec programs dominate. |
| PLG company moving upmarket | Feed product-qualified accounts (PB-17) into the TAL as a separate source. |

---

## 13. Failure Modes

1. **Different lists for sales and marketing.**
2. **Score without intent:** treating ad impressions as engagement.
3. **Changing several plays at once** on stuck accounts.
4. **No control accounts:** every opened opportunity gets credited to ABM.
5. **Ignoring per-person frequency** on small committees.

---

## 14. Next Decision

- **Re-tier** quarterly from progression data.
- **Retire** plays that do not move stage versus control.
- **Escalate** when Tier 1 accounts stay stuck for two quarters: the issue is likely offer, timing, or fit, not marketing activity.

---

## 15. YAML Spec

```yaml
playbook_id: "PB-23"
name: "Tiered ABM Orchestration"
status: "ESTABLISHED"
version: "1.0.0"
autonomy_tier: { tier_3: "L3_SUPERVISED_CLOSED_LOOP", tier_1_2: "L2_DRAFT_ONLY" }
tiers:
  tier_1_1to1:   { plays: ["account_plan", "PB-16", "PB-19", "exec_program"] }
  tier_2_1tofew: { plays: ["PB-09", "PB-06", "cluster_content"] }
  tier_3_1tomany:{ plays: ["PB-01", "PB-04", "PB-10"] }
stages: ["unaware", "aware", "engaged", "mqa", "opportunity"]
mqa_definition: "score >= threshold AND high_intent_action"   # threshold ASSUMPTION
rules:
  stage_set_by_score_not_play: true
  one_change_per_account_per_review: true
  stuck_review_days: 60                    # ASSUMPTION
  opportunity_handoff: "PB-24"
  customers_to: "PB-14"
measurement:
  unit: "account"
  tier_3_control: { method: "random", share_pct: 20 }
  tier_1_2_control: "matched_accounts"
```

---

## Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nOne tier, shared list"]
    L2["Level 2: Advanced\nThree tiers + stages"]
    L3["Level 3: Expert\nControls + auto plays"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Shared TAL with one tier and weekly pod review. | Sales-marketing agreement. | Account engagement tracked. |
| **2. Advanced** | Three tiers with stage definitions, play matrix, and MQA rules. | Scoring; plays. | Stage progression measurable. |
| **3. Expert** | Randomized and matched controls; automated play assignment for Tier 3. | Measurement design; rules engine. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

---

## Related Playbooks & Templates

- [PB-24: In-Pipeline Deal Acceleration](./24-in-pipeline-deal-acceleration-and-multithreading.md) · [PB-04](./04-linkedin-thought-leader-to-search-and-abx-harvest.md) · [PB-09](./09-exp-micro-vertical-programmatic-abx-pods.md) · [PB-10](./10-exp-dark-funnel-trigger-to-instant-surround-sound.md) · [PB-16](./16-executive-dinner-and-field-event-waterfall.md) · [PB-19](./19-tier1-direct-mail-and-digital-surround.md)
- [Motion 01: Enterprise ABM](../02-gtm-motions/01-enterprise-abm-sales-led.md) · [Methodology 02: Signal-Based GTM](../03-core-methodologies/02-signal-based-gtm-and-abx.md) · [Template 03: ABX Account Play Brief](../06-templates/03-abx-account-play-brief.md)
- [Playbook Map](../PLAYBOOK-MAP.md)
