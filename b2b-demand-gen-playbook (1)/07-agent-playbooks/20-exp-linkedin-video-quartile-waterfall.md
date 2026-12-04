# `[EXPERIMENTAL]` PB-20: LinkedIn Native Video Quartile Waterfall → Lead Gen Form Hand-Raiser

> **Playbook ID:** `PB-20` | **Lifecycle Status:** `EXPERIMENTAL` (Sandbox 20% Pool) | **Funnel Stage:** Creation → mid-funnel → hand-raiser, entirely inside LinkedIn | **Best Fit Motions:** Mid-Market and Enterprise with narrow, title-defined ICPs | **Autonomy Tier:** `L2` until the test reads out; `L3` for pacing and audience hygiene after graduation | **Category:** Video & Paid Social | **Entry Level:** Advanced

---

## 0. Evidence Basis

| Layer | Status | Basis |
| :--- | :--- | :--- |
| LinkedIn can build retargeting audiences from video ad viewers at 25%, 50%, 75%, and 97% completion, with lookbacks from 30 to 365 days | **Established (platform-documented)** | LinkedIn Marketing API engagement-retargeting documentation. |
| Quartile counts include viewers who **skipped** to that point | **Established (platform-documented)** | LinkedIn Campaign Manager video metrics help. A "50% viewer" may not have watched the first half. |
| Lead gen form open and submit audiences | **Established (platform-documented)** | Same documentation. |
| Ad sets need at least 300 matched members to deliver | **Established (platform-documented)** | LinkedIn Matched Audiences help. |
| A LinkedIn-native video waterfall produces SQOs at a lower cost than PB-01 (YouTube) or PB-04 (LinkedIn thought-leader) for narrow ICPs | **Hypothesis** | This playbook tests it. |

---

## 1. Hypothesis

**H1:** For ICPs defined mainly by job title and company size, a three-video LinkedIn sequence gated at 50% completion produces Stage 2 SQOs at a lower cost per SQO than the account's current best LinkedIn play, because LinkedIn's firmographic targeting removes the off-ICP viewers that YouTube's custom-intent targeting lets through.

**What is uncertain:**
- LinkedIn's cost per view is usually higher than YouTube's. The firmographic precision has to outweigh that.
- Quartile audiences include skippers, so the 50% gate may be weaker than on YouTube.
- Narrow ICPs may never fill a 50% audience above the 300-member minimum.
- Lead gen forms reduce friction but often lower lead quality. The SQO rate must be watched, not the form-fill rate.

---

## 2. Architecture

```mermaid
flowchart LR
    subgraph S1["Stage 1: Cold Video (LinkedIn)"]
        V1["Video A: 45-90s problem reframe\nTargeting: title + company size\n+ ICP account list"]
    end

    G1{"Viewed 50%+\nof Video A?"}

    subgraph S2["Stage 2: Mechanism Video"]
        V2["Video B: 60-120s mechanism\nwith approved proof"]
    end

    G2{"Viewed 75%+\nof Video B?"}

    subgraph S3["Stage 3: Hand-Raiser"]
        LGF["Lead gen form:\nworking session or assessment\n(2-3 fields)"]
        DOC["Document ad:\nfull checklist, ungated preview"]
    end

    G3{"Form opened,\nnot submitted?"}
    RT["Form-abandon retarget:\nproof clip + same offer"]
    HR["Hand-raiser routed\nper SOP 05"]

    V1 --> G1
    G1 -- "Yes" --> V2
    G1 -- "No" --> X1["Stay in Stage 1,\nrotate hook"]
    V2 --> G2
    G2 -- "Yes" --> LGF
    G2 -- "Yes" --> DOC
    G2 -- "No" --> X2["Stage 2 only,\n30-day expiry"]
    LGF --> G3
    G3 -- "Yes" --> RT
    G3 -- "Submitted" --> HR
    RT --> HR
    DOC --> LGF
```

**Why the Stage 2 gate is 75%, not 50%:** quartile audiences include viewers who skipped ahead. A higher gate on the second video partly compensates. This is part of what the test checks (§5).

---

## 3. Required Inputs

- [ ] ICP definition expressible in LinkedIn targeting (titles, seniority, company size, industry) plus an account list.
- [ ] Estimated audience sizes for each stage: Stage 2 and Stage 3 must be able to exceed 300 matched members within the test window. If not, do not launch.
- [ ] Two videos and one document asset with approved `claim_id` proof.
- [ ] Lead gen form with 2–3 fields and CRM sync.
- [ ] Baseline cost per SQO from the comparison play (PB-04 or the account's current LinkedIn program).
- [ ] Pre-registered test plan (§5).

---

## 4. Branch Logic

```mermaid
flowchart TD
    M["ICP member served Video A"] --> Q1{"50%+ of Video A?"}
    Q1 -- "No" --> B0["Branch 0: Stage 1 only\nmax 2 impressions per 7 days"]
    Q1 -- "Yes" --> Q2{"75%+ of Video B?"}
    Q2 -- "No" --> B1["Branch 1: Video B only\n30-day expiry"]
    Q2 -- "Yes" --> Q3{"Lead gen form\nsubmitted?"}
    Q3 -- "Yes" --> B3["Branch 3: Hand-raiser\nsuppress all stages, route"]
    Q3 -- "Opened only" --> B2a["Branch 2a: Form abandon\nproof clip + same offer, 14 days"]
    Q3 -- "Not opened" --> B2b["Branch 2b: High viewer, no action\ndocument ad, then nurture"]
    B2a --> Q4{"Submitted within\n14 days?"}
    B2b --> Q4
    Q4 -- "Yes" --> B3
    Q4 -- "No" --> N["Low-frequency nurture 45 days\nno further form ads"]
```

---

## 5. Bounded Test Design

```mermaid
sequenceDiagram
    participant OWN as Owner
    participant AG as Agent
    participant LI as LinkedIn
    participant CRM as CRM
    OWN->>AG: Pre-register: baseline CP-SQO, MDE, budget cap, window
    AG->>LI: Split ICP account list randomly: arm A (PB-20), arm B (current play)
    Note over AG,LI: Same budget per arm, same ICP filters, same window
    LI->>AG: Weekly quartile audiences, form opens, submits
    AG->>OWN: Weekly report: audience sizes vs 300 minimum, spend, leakage
    CRM->>AG: SQOs by account arm at day 60 and day 90
    AG->>OWN: Pass, fail, or inconclusive per pre-registered rule
```

- **Unit:** accounts on the ICP account list, randomly split into two arms. Arm A runs PB-20; arm B runs the comparison play. Equal budgets.
- **Primary metric:** Stage 2 SQOs per 100 accounts and cost per SQO, by arm, at 90 days.
- **Budget cap:** a fixed sandbox amount (set by the owner) for the whole test. Hard stop at the cap.
- **Sample:** compute required accounts per arm with the formula in [PB-01 §10.2](./01-youtube-video-waterfall-to-handraiser.md#102-test-plan-bounded-staged). If the list is too small, the test is not feasible; say so.

| Result | Meaning | Next step |
| :--- | :--- | :--- |
| **Pass** | Arm A cost per SQO below arm B by at least the MDE, SQO rate per account not lower | Graduate to `ESTABLISHED`; move to core budget with human sign-off |
| **Fail** | Arm A cost per SQO is equal or higher with a precise estimate | Stop; keep video assets for PB-04 thought-leader content |
| **Inconclusive** | Audiences never exceeded 300, or interval too wide | Do not scale; widen the ICP or extend the window once, then stop |

---

## 6. Exclusions & Fatigue Controls

- Exclude customers, open opportunities, employees, competitors.
- LinkedIn Audience Network **off** (quartile audiences can include Audience Network viewers if it is on; keep the test inside the LinkedIn feed).
- Audience Expansion **off**.
- Frequency planning defaults: Stage 1 at 2 per 7 days, Stage 2 at 3 per 7 days, Stage 3 at 4 per 7 days.

---

## 7. Measurement & Attribution Caveats

1. Quartile audiences include skippers. Report the drop-off curve to see whether "75%" viewers watched the whole video.
2. Lead gen form leads often qualify at a lower rate than website form leads. Judge on SQO, not on form fills.
3. Account-level randomization can leak if the same people are targeted by other campaigns. Exclude both arms' accounts from other LinkedIn prospecting during the test.
4. LinkedIn-reported conversions are platform-side. The decision uses CRM SQOs.

---

## 8. Failure Modes

1. **Launching into a narrow ICP** where Stage 2 and Stage 3 audiences never reach 300 members.
2. **Treating form fills as success.** Measure SQOs.
3. **Leaving Audience Network on**, which mixes off-feed views into quartile audiences.
4. **Unequal budgets between arms.** Makes the comparison meaningless.

---

## 9. Next Decision

After the readout, the owner records: graduate, stop, or re-run once with a wider ICP. If it graduates, write the `ESTABLISHED` version with the measured thresholds replacing the planning defaults.

---

## 10. YAML Spec

```yaml
playbook_id: "PB-20"
name: "LinkedIn Native Video Quartile Waterfall"
status: "EXPERIMENTAL"
version: "1.0.0"
autonomy_tier: "L2_DRAFT_ONLY"
budget_pool: "SANDBOX_20_PCT"
platform_facts:
  video_retargeting_quartiles: [25, 50, 75, 97]
  lookback_days_options: [30, 60, 90, 180, 365]
  min_matched_members: 300
  quartiles_include_skippers: true
gates:
  stage_1_to_2: "video_a_viewed_50pct"
  stage_2_to_3: "video_b_viewed_75pct"
  form_abandon: "lead_gen_form_opened_not_submitted"
platform_hygiene:
  audience_network: false
  audience_expansion: false
test:
  unit: "icp_accounts"
  arms: ["pb20", "current_linkedin_play"]
  equal_budget: true
  primary: "sqo_per_100_accounts_and_cost_per_sqo_90d"
  mde: null                                # REQUIRED before launch
  budget_cap_usd: null                     # REQUIRED before launch
```

---

## Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nSingle video + form"]
    L2["Level 2: Advanced\nRandomized quartile test"]
    L3["Level 3: Expert\nGraduated LinkedIn waterfall"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | One LinkedIn video with lead gen form retargeting. | Video; form sync. | Audiences exceed 300 members. |
| **2. Advanced** | Randomized account test vs current LinkedIn play. | Equal budgets; pre-registration. | Readout passes. |
| **3. Expert** | Graduated waterfall with measured thresholds. | Graduation. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

---

## Related Playbooks & Templates

- [PB-01: YouTube Waterfall](./01-youtube-video-waterfall-to-handraiser.md) · [PB-04: LinkedIn TL → ABX Harvest](./04-linkedin-thought-leader-to-search-and-abx-harvest.md) · [PB-11: Holdout Validation](./11-exp-youtube-50pct-viewer-holdout-validation.md)
- [Methodology 04: Paid Media Architecture](../03-core-methodologies/04-paid-media-architecture.md) · [Template 04: Experiment Brief & Log](../06-templates/04-experiment-brief-and-log.md)
- [Playbook Map](../PLAYBOOK-MAP.md)

**Sources (platform facts):** LinkedIn Marketing API, [Engagement retargeting](https://learn.microsoft.com/en-us/linkedin/marketing/integrations/ads/advertising-targeting/engagement-retargeting) · LinkedIn Help, [Video metrics in Campaign Manager](https://www.linkedin.com/help/linkedin/answer/85305) · LinkedIn Help, [Matched Audiences best practices](https://www.linkedin.com/help/lms/answer/106247)
