# `[EXPERIMENTAL]` PB-11: YouTube 50% Viewer Holdout Validation

> **Playbook ID:** `PB-11` | **Lifecycle Status:** `EXPERIMENTAL` (Sandbox 20% Budget Pool) | **Purpose:** Test whether the Tier A (50%-viewer) pool produces more qualified pipeline per dollar than comparable viewers, so that [PB-01](./01-youtube-video-waterfall-to-handraiser.md) Stages 3–4 can be scaled or cut on evidence | **Autonomy Tier:** `L2` (drafts, pool sizing, and reporting are automated; launching the holdout, changing the split, and any graduation decision need human sign-off) | **Min Monthly Budget:** Set by the sample-size rule in §5, not by a fixed figure | **Category:** Measurement & RevOps | **Entry Level:** Expert

---

## 1. Why This Playbook Exists

PB-01 rests on one claim that this repository has not validated: **a viewer who watches at least half of Video 2 is worth paying premium channel rates to chase.** The sequence looks logical, and platform reporting will show healthy-looking numbers for it. Neither fact shows that the viewers reached by the expensive stages would not have generated the same pipeline anyway.

PB-11 answers that question with a **holdout**: a randomly chosen share of the Tier A pool is kept out of the expensive mid-step media, and the two groups are compared on the pipeline that matters (SQOs), not on platform clicks.

If PB-11 is skipped, PB-01 must be run as an **unvalidated** play, and its Stage 3–4 spend must not be scaled.

---

## 2. Hypothesis and What Is Uncertain

**Hypothesis (H1):** Among users who qualify for the Tier A pool, exposure to the Stage 3–4 mid-step and hand-raiser media produces a higher rate of Stage 2 SQOs than the same pool without that exposure, enough to justify its cost.

**Null (H0):** Stage 3–4 exposure does not change SQO rate, and the Tier A pool would generate similar pipeline through existing channels (organic, brand search, sales outreach, other campaigns).

**What is uncertain:**
- Whether the 50% gate selects a truly higher-intent group, or only a more engaged group that would have converted anyway.
- Whether platform-reported conversions overstate the effect (view-through attribution, cross-device overlap).
- Whether Stage 3–4 exposure changes behavior, or only changes which channel gets the credit.
- Whether the answer depends on the mid-step offer (tour vs. audit vs. workshop).

**What is not being tested here:** The CPV bands, view rates, and the Video 1 hook. Those are measured as operating metrics in PB-01 §10, not as causal claims.

---

## 3. Experimental Design

### 3.1 Unit and Arms

- **Unit:** Users in `A2_V2_50PCT` (Tier A) as defined in [PB-01 §4](./01-youtube-video-waterfall-to-handraiser.md#4-audience-definitions-canonical-single-source-of-truth).
- **Treatment arm:** Receives the full PB-01 Stage 3–4 paid media (LinkedIn, Meta, RLSA modifier, Shorts, and the hand-raiser sprint).
- **Holdout arm:** Excluded from Stage 3–4 paid media for the test window. Continues to receive everything else the account normally does (organic content, brand search, sales outreach, other campaigns). **The holdout is not "no marketing."** It is "no PB-01 mid-step paid media."
- **Assignment:** Random, at the user level where the platform supports it. Where it does not, use a hashed user identifier to assign users to a suppression list, and record the assignment in the CRM or the data warehouse so it can be joined to SQOs.

```mermaid
flowchart LR
    POOL["Tier A pool:\nplayed 50%+ of Video 2"] --> ASSIGN{"Random assignment\n(hashed user ID)"}
    ASSIGN -- "Treatment" --> T["Full PB-01 Stage 3-4:\nLinkedIn, Meta, RLSA,\nShorts, hand-raiser sprint"]
    ASSIGN -- "Holdout" --> H["No Stage 3-4 paid media.\nEverything else unchanged"]
    T --> CRM["CRM: SQOs by\nassigned arm"]
    H --> CRM
    CRM --> READ{"Day 60-90 readout\nvs pre-registered MDE"}
    READ -- "Pass" --> P["Graduate Stage 3-4"]
    READ -- "Fail" --> F["Cut or redesign Stage 3-4"]
    READ -- "Inconclusive" --> I["Fix sample or leakage,\nre-run once"]
```

### 3.2 Platform Constraints (Verify Before Launch)

| Channel | Can the holdout be enforced? | Leak risk | Mitigation |
| :--- | :--- | :--- | :--- |
| **Google (YouTube Shorts, RLSA)** | Yes, through a shared exclusion list applied to the Stage 3–4 campaigns. | Users can still be reached through other Google campaigns that the holdout does not cover. | Apply the same exclusion to all Google campaigns that target the pool. Log the exceptions. |
| **LinkedIn** | Usually yes, through a matched-audience exclusion. | Account-level targeting can reach holdout members through colleagues, unless the ICP overlay is consistent in both arms. | Keep the ICP overlay identical in both arms, and measure overlap. |
| **Meta** | Usually yes, through a custom-audience exclusion. | Cross-device reach and Advantage-style delivery can override exclusions for some users. | Record the leakage rate (share of holdout users who still saw a Stage 3–4 ad, if the platform reports it). |
| **Geo holdout (fallback)** | Yes. Use matched geographic regions if user-level holdouts are unreliable. | Lower precision; requires enough regions with comparable pools. | Use the methods in [incrementality testing](../04-measurement-and-analytics/02-incrementality-and-mmm.md). |

**Rule:** If the holdout cannot be enforced on at least the two largest Stage 3–4 channels, do not run PB-11. A holdout that leaks on most of the spend will show no lift and teach nothing.

### 3.3 Holdout Share

Start with the smallest holdout share that satisfies the sample-size rule in §5. Typical planning share is 20%–30% of the Tier A pool, but do not treat that as a default. The cost of the holdout is the Stage 3–4 spend the holdout does not receive. The larger the holdout, the more money goes unspent on the group under test.

---

## 4. Outcomes and Decision Metrics

| Role | Metric | Definition | Window |
| :--- | :--- | :--- | :--- |
| **Primary** | **SQOs per 1,000 assigned users** | Stage 2 SQOs from users assigned to each arm, divided by assigned users, then compared across arms (intent-to-treat). | 60–90 days from assignment |
| Secondary | Hand-raisers per 1,000 assigned users | `HR_DECLARED` users per 1,000 assigned. | 60 days |
| Secondary | Pipeline value per 1,000 assigned users | Value-weighted SQO pipeline, using the same CRM field as [SOP 04](../05-sops/04-paid-creative-testing-sop.md). | 90 days |
| Guardrail | Cost per assigned user (treatment arm) | Total Stage 3–4 spend ÷ treatment users. | Ongoing |
| Diagnostic | Mid-step completion by arm | Shows whether the treatment changed behavior at all. | Ongoing |

**Analyze by assignment, not by exposure.** Users who were assigned to treatment but never saw an ad still count in the treatment arm. Exposure-based analysis reintroduces selection bias. The exposure rate is reported as a diagnostic, not used to choose who counts.

---

## 5. Sample Size and Pre-Registration

Before launch, the owner records the following in the experiment log ([template 04](../06-templates/04-experiment-brief-and-log.md)). **Do not change them after launch.**

1. **Baseline SQO rate** in the holdout-equivalent population, from the account's last 90 days, or from the closest comparable pool. If there is no baseline, the test cannot be sized; run PB-01 Phase 0 first to collect one.
2. **Minimum effect worth acting on** (the minimum detectable effect, MDE), stated as a relative lift the business would pay for. Example: "we would scale if SQOs per 1,000 rise by at least X% over the holdout." The value X is a business decision, not a statistical one.
3. **Sample size per arm.** For two proportions at 80% power, two-sided 5% significance:

   > n per arm ≈ 7.84 × [p₁(1−p₁) + p₂(1−p₂)] ÷ (p₁ − p₂)²

   Here p₁ is the holdout SQO rate and p₂ is the treatment SQO rate you hope to see.
4. **Feasibility check:** Compare n with the Tier A pool size, and with the expected accrual rate per month. If the test needs more time than the 90-day window, either accept a larger MDE or do not run the test.

**Note on small pools:** SQO rates are low-count events. A pool of a few hundred users per arm will rarely detect a modest lift. Say so in the log. An underpowered test that shows "no difference" is **inconclusive**, not a failure of the hypothesis.

---

## 6. Pass, Fail, and Inconclusive

| Result (at pre-registered window) | Decision | Next action |
| :--- | :--- | :--- |
| **Pass:** Treatment SQO rate exceeds holdout by at least the pre-registered MDE, with the interval excluding zero, and leakage is below the agreed threshold | Graduate Stages 3–4 to PB-01's core budget, with scaling rules from [PB-01 §10.3](./01-youtube-video-waterfall-to-handraiser.md#103-kill--iterate--scale-rules) | Human sign-off; update PB-01 status from `ESTABLISHED` per [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md) |
| **Fail:** Treatment is at or below holdout, with a precise estimate that excludes the MDE | Keep Stage 1–2 for awareness value only. Cut or redesign Stage 3–4. Test a different mid-step offer in a new PB-11 run | Human sign-off; post-mortem in the experiment log |
| **Inconclusive:** Sample too small, leakage too high, or the interval includes both useful and useless effects | Do not scale and do not cut on this result. Fix the constraint (sample, leakage, or the window) and re-run once | Re-run with a corrected design, or stop and record why |

**Never call a result "passed" on platform-reported conversions alone.** Platform lift is a directional signal. The decision requires the CRM-matched SQO comparison.

---

## 7. Test Plan

1. **Week 0 (pre-flight):** Confirm the holdout can be enforced on the top two Stage 3–4 channels (§3.2). Confirm assignment is logged to the warehouse or CRM. Confirm the SQO definition has not changed in the last 90 days, or record the change.
2. **Week 1:** Launch assignment. Start Stage 1–2 for both arms (they are identical). Start Stage 3–4 for the treatment arm only. Run the synthetic QA check every 6 hours (PB-01 §9), including the holdout suppression.
3. **Weekly:** Report accrual, leakage, and diagnostic metrics. **Do not evaluate the primary metric before the pre-registered window ends.** Peeking inflates false positives.
4. **Day 60–90:** Pull SQOs by assigned arm. Apply the pass / fail / inconclusive rules in §6. Record the decision with the raw counts, not only the percentage.
5. **After the decision:** Archive the assignment table and the SQO extract with the experiment log, so the result can be audited later.

---

## 8. Common Failure Modes and Anti-Patterns

1. **Leaky holdout.** The holdout users are reached through another campaign, or through a platform's expansion, so both arms are effectively treated. *Fix:* Enforce the exclusion on every campaign that targets the pool, and report leakage. If leakage is high, the result is inconclusive.
2. **Analyzing by exposure.** Comparing users who saw an ad with users who did not reintroduces the selection effect that the holdout is supposed to remove. *Fix:* Analyze by assignment (§4).
3. **Peeking and stopping early.** Stopping when the result looks good inflates the apparent lift. *Fix:* Pre-register the window and do not evaluate before it ends.
4. **Sales capacity masking the effect.** If the SDR or AE queue is full, a real increase in hand-raisers shows up as slower follow-up and fewer SQOs in the treatment arm. *Fix:* Record the speed-to-lead SLA compliance for each arm, and treat SLA breaches as a guardrail, not a result.
5. **Changing the SQO definition mid-test.** A new SQO rule applied during the test makes the arms incomparable. *Fix:* Freeze the definition for the test window, or re-run the baseline.
6. **Treating an inconclusive result as a fail.** An underpowered test that shows no difference does not show the hypothesis is false. *Fix:* Use the inconclusive row in §6.
7. **Confusing branded lift with PB-01 lift.** If the Tier A users are also searching the brand more after Stage 1–2, that lift belongs to awareness, not Stage 3–4. *Fix:* Report brand search as a separate diagnostic, and do not credit it to the mid-step media.
8. **Running it on a pool that is too small.** Results will be inconclusive almost every time. *Fix:* Check the feasibility rule in §5 before launch. If it fails, run PB-01 Phase 1 longer, or use a geo holdout instead.

---

## 9. Failure and Success Signals for the Experiment Itself

- **Success signal:** Assignment, exclusion, and SQO logging all verified in the first two weeks, with leakage below the threshold recorded in §3.2. Even if the result is a fail, the experiment succeeded as a test.
- **Failure signal:** Leakage on the largest channel stays high after the fix, or SQOs cannot be joined to assignment. Stop, fix the instrumentation, and restart the clock.

---

## 10. Next Decision

After the decision in §6 is signed off, the owner records one of the following in the experiment log:

- **Graduate** Stages 3–4 into PB-01 core, and start its scaling rules.
- **Redesign** the mid-step offer and run a new PB-11 with one change.
- **Cut** Stages 3–4 and keep Stages 1–2 for awareness only, with a note that their pipeline value is not measured by this test.
- **Stop** the line of inquiry if the channel mix cannot support a holdout.

---

## 11. Canonical YAML Spec

```yaml
playbook_id: "PB-11"
name: "YouTube 50% Viewer Holdout Validation"
status: "EXPERIMENTAL"
version: "1.0.0"
owner_role: "Head of Demand Gen + RevOps"
autonomy_tier: "L2_DRAFT_ONLY"
budget_pool: "SANDBOX_20_PCT"

hypothesis:
  statement: "Stage 3-4 paid exposure raises Stage 2 SQO rate among Tier A users above the holdout rate by at least the pre-registered MDE"
  unit: "users in A2_V2_50PCT"
  arms: ["treatment", "holdout"]
  assignment: "random_user_level_or_hashed_suppression"
  holdout_share_pct: null             # set by sample-size rule, not default

preregistration:
  baseline_sqo_per_1000: null         # required before launch
  mde_relative_pct: null              # business decision, required before launch
  window_days: [60, 90]
  analysis: "intent_to_treat"
  significance: 0.05
  power: 0.80

feasibility_gate:
  holdout_enforced_on: ["google_shorts_and_rlsa", "linkedin"]
  leakage_threshold_pct: null         # set before launch
  assignment_logged_to: "crm_or_warehouse"
  sqo_definition_frozen: true

decision_rules:
  pass: "treatment - holdout >= MDE AND interval excludes 0 AND leakage <= threshold"
  fail: "treatment <= holdout AND precise estimate excludes MDE"
  inconclusive: "otherwise; fix constraint and re-run once"
  pass_action: "GRADUATE_STAGES_3_4_IN_PB01_WITH_HUMAN_SIGNOFF"
  fail_action: "CUT_OR_REDESIGN_STAGES_3_4"
  inconclusive_action: "NO_SCALE_NO_CUT; FIX_AND_RERUN_ONCE"

guardrails:
  sla_compliance_by_arm: "report"
  brand_search_lift: "report_separately_not_credited_to_stage_3_4"
```

---

## Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nNot applicable"]
    L2["Level 2: Advanced\nNot applicable"]
    L3["Level 3: Expert\nRandomized Tier A holdout"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Not applicable at Basic. | n/a | PB-01 Level 2 running. |
| **2. Advanced** | Not applicable without PB-01 Stage 3-4. | n/a | Stage 3-4 live with tracking. |
| **3. Expert** | Randomized holdout inside the Tier A pool with pre-registered analysis. | Holdout enforcement on main channels. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

---

## Related Playbooks & Templates

- **The play being validated:** [PB-01: YouTube Video Waterfall → 50% Viewer Segmentation](./01-youtube-video-waterfall-to-handraiser.md)
- **Schema & lifecycle rules:** [PB-00: Agent Playbook Schema, Autonomy Contracts & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md)
- **Measurement:** [02. Incrementality Testing & MMM](../04-measurement-and-analytics/02-incrementality-and-mmm.md) · [01. Hybrid Attribution Framework](../04-measurement-and-analytics/01-hybrid-attribution-framework.md) · [04. Growth Experimentation & Compounding Loops](../04-measurement-and-analytics/04-experimentation-and-growth-loops.md)
- **Templates & SOPs:** [Template 04: Experiment Brief & Log](../06-templates/04-experiment-brief-and-log.md) · [SOP 05: Lead Routing & Speed-to-Lead](../05-sops/05-lead-routing-and-speed-to-lead-sop.md)
