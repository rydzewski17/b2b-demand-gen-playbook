# `[ESTABLISHED]` PB-13: Closed-Lost & Stalled-Opportunity Re-Engagement by Loss Reason

> **Playbook ID:** `PB-13` | **Lifecycle Status:** `ESTABLISHED`: win-back programs keyed to loss reason and timing triggers are standard B2B practice. Windows and thresholds are planning defaults (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)). | **Funnel Stage:** Re-capture (accounts that already evaluated) | **Best Fit Motions:** Mid-Market and Enterprise Sales-Led, Advisory | **Autonomy Tier:** `L2` for outreach drafts (AE approves every message), `L3` for audience builds and paid air cover | **Category:** Customer & Expansion | **Entry Level:** Basic

---

## 0. Evidence Basis

| Layer | Status | Basis |
| :--- | :--- | :--- |
| Re-engaging lost deals at a trigger (renewal, budget cycle, champion move, product change) | **Established in practice** | Common win-back and sales-process practice. |
| Account and contact list retargeting from CRM | **Established (platform-documented)** | LinkedIn Matched Audiences, Google Customer Match, Meta Custom Audiences. LinkedIn requires at least 300 matched members before an ad set delivers. |
| Re-opened deals win at a higher or lower rate than new deals | **Unknown until measured** | Depends on loss reason and time elapsed. Measure in your CRM. |
| Wait periods, trigger windows, sequence lengths | **Unvalidated assumptions** | Planning defaults. |

---

## 1. Thesis

A closed-lost opportunity is the most informed prospect you have. The buyer already spent time evaluating, the team knows the stakeholders, and the CRM records **why the deal was lost**. Most companies waste that knowledge by either forgetting the account or dropping it into a generic newsletter.

PB-13 groups lost and stalled deals **by loss reason**, waits for the **trigger that removes that specific reason**, then re-opens the conversation with a message about what changed. The play only works if loss reasons are recorded honestly; the pre-flight gate checks that first.

---

## 2. When to Choose PB-13

**Choose it when:**
- There are enough closed-lost opportunities in the last 6–24 months to form segments (dozens, not a handful).
- Loss reasons are captured in a structured CRM field, not only in free-text notes.
- AEs agree to own re-opened conversations and to approve outreach on their former deals.

**Do not choose it when:**
- Loss reasons are missing or unreliable (most deals say "other" or "no decision" without detail). Fix the reason codes first and run a one-time AE interview pass.
- The product has not changed and the market has not changed since most losses. There is nothing new to say.
- Deals were lost for bad fit or disqualification. Those accounts belong on the anti-ICP list, not in a win-back.

---

## 3. Required Inputs

- [ ] Closed-lost export with: loss date, loss reason code, competitor chosen (if any), stage reached, ACV, contacts and roles.
- [ ] Stalled list: open opportunities at Stage 2+ with no logged activity for 30+ days (planning default).
- [ ] Estimated competitor contract renewal dates where the reason was "lost to competitor" (from AE notes or a typical 12-month term assumption, marked as an assumption).
- [ ] Product release notes for the last 12 months, mapped to the product gaps cited in losses.
- [ ] Do-not-contact list, legal disputes, and accounts lost within the cooling-off period.
- [ ] AE ownership map, including what to do when the original AE has left.

---

## 4. Architecture

```mermaid
flowchart LR
    subgraph SRC["CRM Sources"]
        CL["Closed-lost\n6-24 months ago"]
        ST["Stalled opps\nStage 2+, no activity 30d"]
    end

    subgraph SEG["Segment by Loss Reason"]
        S1["Timing or budget"]
        S2["Lost to competitor"]
        S3["No decision or status quo"]
        S4["Product gap"]
        S5["Champion left"]
    end

    subgraph TRIG["Wait for the Trigger That Removes the Reason"]
        T1["New fiscal year or\nbudget cycle"]
        T2["Competitor renewal\nwindow approaching"]
        T3["New pain signal:\nhiring, funding, incident"]
        T4["Gap shipped in\nproduct release"]
        T5["Champion moves company\nor new leader arrives"]
    end

    RE["Re-engagement:\nWhat changed + 20-min\nupdate briefing"]
    HR["Re-opened opportunity\n(new opp, linked to old)"]

    CL --> S1
    CL --> S2
    CL --> S3
    CL --> S4
    CL --> S5
    ST --> S3
    S1 --> T1
    S2 --> T2
    S3 --> T3
    S4 --> T4
    S5 --> T5
    T1 --> RE
    T2 --> RE
    T3 --> RE
    T4 --> RE
    T5 --> RE
    RE --> HR
```

---

## 5. Segments, Triggers & Message

| Loss reason | Trigger that re-opens | Earliest contact (planning default) | What changed message | Hand-raiser offer |
| :--- | :--- | :--- | :--- | :--- |
| **Timing / budget** | New fiscal year, planning season, funding round | 90 days after loss | "Planning for next year: here is what peers in your segment prioritized." | Planning session with a scoped proposal |
| **Lost to competitor** | 90–120 days before estimated competitor renewal | 6 months after loss | "Teams switching at renewal: what the migration actually takes." Honest, not disparaging. | Switch assessment |
| **No decision / status quo** | New pain signal (relevant hiring, incident, leadership change) | 60 days after loss | "The cost of the status quo, a year later" with a fill-in worksheet | Cost-of-inaction review |
| **Product gap** | Release that closes the cited gap | Immediately on release | "You told us X was missing. It shipped. Here is a 2-minute walkthrough." | Walkthrough of the new capability |
| **Champion left** | Champion joins a new company (new ICP account) OR new leader arrives at the old account | On signal | To the champion: congratulations, no pitch. To the new leader: a brief on what the team evaluated. | Intro meeting |

**Stalled opportunities** are not marketing's to re-open. Marketing supplies **air cover** (account-level ads with proof matched to the stall reason) and an asset the AE can send. The AE owns all outreach.

---

## 6. Branch Logic

```mermaid
flowchart TD
    L["Lost or stalled opportunity"] --> Q0{"Bad fit, DQ,\nor do-not-contact?"}
    Q0 -- "Yes" --> X["Add to anti-ICP\nor suppression list.\nNo win-back."]
    Q0 -- "No" --> Q1{"Inside cooling-off\nperiod?"}
    Q1 -- "Yes" --> W["Wait. Account-level\nbrand ads only, low frequency"]
    Q1 -- "No" --> Q2{"Trigger for this\nloss reason fired?"}
    Q2 -- "No" --> W
    Q2 -- "Yes" --> Q3{"Original AE\nstill here?"}
    Q3 -- "Yes" --> AE["AE sends what-changed\nnote (approved draft)\n+ paid air cover 21 days"]
    Q3 -- "No" --> NEW["Reassign by territory.\nNew AE gets loss brief\nbefore any outreach"]
    NEW --> AE
    AE --> Q4{"Reply or meeting\nwithin 21 days?"}
    Q4 -- "Yes" --> OPP["Create new opp,\nlinked to original"]
    Q4 -- "No" --> BACK["Back to waiting.\nOne attempt per trigger"]
```

**One attempt per trigger.** If the buyer does not respond, the account goes back to waiting until a different trigger fires. Repeated sequences after a loss damage the relationship the play depends on.

---

## 7. Coordination Sequence

```mermaid
sequenceDiagram
    participant CRM as CRM
    participant AG as Agent
    participant AE as AE (owner)
    participant ADS as LinkedIn / Google
    participant BUY as Buyer
    CRM->>AG: Nightly export of lost and stalled opps
    AG->>AG: Segment by loss reason, check exclusions
    Note over AG: Trigger watch: release notes, renewals, signals
    AG->>AE: Trigger fired. Loss brief + draft note for review
    AE->>AG: Approve, edit, or decline
    alt Approved
        AE->>BUY: What-changed note (from AE inbox)
        AG->>ADS: Add account to 21-day air-cover list
    else Declined
        AG->>CRM: Log decline reason, wait for next trigger
    end
    BUY->>AE: Reply or meeting request
    AE->>CRM: New opportunity linked to original
    AG->>ADS: Remove account from air cover
```

---

## 8. Hand-Raiser Path

- The CTA is specific to the loss reason (see §5). It is never "Let's reconnect."
- A re-opened deal is a **new opportunity linked to the original**, so the CRM can report re-open rate, cycle time, and win rate separately from net-new pipeline.

---

## 9. Exclusions & Fatigue Controls

- Exclude: disqualified, bad fit, do-not-contact, legal disputes, accounts that became customers through another route, and accounts inside the cooling-off period.
- One outreach attempt per trigger. A maximum of two triggers acted on per 12 months per account (planning default).
- Paid air cover: 21 days, frequency capped. LinkedIn account and contact lists must meet the 300-member minimum, so small segments should be combined by loss reason across regions.

---

## 10. Measurement & Attribution Caveats

1. **Re-open rate by loss reason** is the primary operating metric.
2. **Win rate and cycle time of re-opened deals versus net-new deals** decide whether the play earns its AE time. Report them separately.
3. **Selection effect:** AEs choose which drafts to approve. The accounts they approve may already be warmer. To measure the play rather than AE judgment, randomly hold out a share of eligible triggered accounts (for example 20%) where no outreach is sent for one trigger cycle.
4. Do not count re-opens that the AE was already working before the trigger fired.

---

## 11. Test Plan

1. **Month 1:** Clean loss reasons (AE interview pass for the last 12 months). Build segments. Map release notes to gaps.
2. **Months 2–4:** Run triggers with a 20% holdout of eligible accounts.
3. **Month 4 review:** Compare re-opens and SQOs per 100 eligible accounts by assignment and by loss reason. Keep the segments that show lift; stop the rest.

---

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| High-velocity SMB | Replace AE notes with an automated what-changed email; keep the one-attempt rule. |
| Enterprise | Add an executive-sponsor note for Tier 1 accounts lost to competitor. |
| Product-gap heavy losses | Tie the play to the release calendar so walkthroughs ship with the release. |
| No structured loss reasons | Run only the champion-move and product-gap triggers until reasons are cleaned. |

---

## 13. Failure Modes

1. **Generic "checking in" emails.** They say nothing changed. Every message must name what changed.
2. **Contacting too soon after a loss.** It reads as not accepting the decision. Respect the cooling-off period.
3. **Disparaging the competitor the buyer chose.** It insults the buyer's decision. Talk about the switch, not about the competitor.
4. **Marketing emailing an AE's live stalled deal.** It undermines the AE and confuses the buyer. Air cover only.
5. **Counting already-active deals as wins for the play.** Exclude accounts with activity before the trigger.

---

## 14. Next Decision

- **Scale** loss-reason segments that show lift over holdout.
- **Stop** segments without lift and record why (often a reason code that was wrong).
- **Escalate** to sales leadership if re-opened deals win materially worse than net-new: the original loss reasons may be masking a pricing or positioning problem.

---

## 15. YAML Spec

```yaml
playbook_id: "PB-13"
name: "Closed-Lost and Stalled Opportunity Re-Engagement"
status: "ESTABLISHED"
version: "1.0.0"
autonomy_tier: "L2_DRAFT_ONLY"          # outreach drafts need AE approval
paid_air_cover_tier: "L3_SUPERVISED_CLOSED_LOOP"
sources:
  closed_lost_months: [6, 24]
  stalled_definition: "stage>=2 AND no_activity_days>=30"   # ASSUMPTION
segments:
  timing_budget:     { trigger: "fiscal_year_or_funding", earliest_days_after_loss: 90 }
  lost_to_competitor:{ trigger: "competitor_renewal_minus_90_to_120d", earliest_days_after_loss: 180 }
  no_decision:       { trigger: "new_pain_signal", earliest_days_after_loss: 60 }
  product_gap:       { trigger: "release_closes_gap", earliest_days_after_loss: 0 }
  champion_left:     { trigger: "champion_job_change_or_new_leader" }
rules:
  attempts_per_trigger: 1
  max_triggers_per_12_months: 2
  stalled_opps_marketing_role: "air_cover_only"
  reopen_creates_new_opp_linked_to_original: true
exclusions: ["disqualified", "bad_fit", "do_not_contact", "legal_dispute", "became_customer", "cooling_off"]
measurement:
  primary: "reopens_and_sqos_per_100_eligible_by_assignment"
  holdout_share_pct: 20
```

---

## Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nProduct-gap and champion triggers"]
    L2["Level 2: Advanced\nAll loss-reason segments"]
    L3["Level 3: Expert\nHoldout + renewal timing"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Product-gap and champion-move triggers only, with AE-approved notes. | Release notes; champion list. | Re-opens measurable. |
| **2. Advanced** | All loss-reason segments with trigger windows and paid air cover. | Clean loss reasons. | Segments ranked by re-open rate. |
| **3. Expert** | Holdout per segment; competitor renewal timing from PB-66; win-loss loop (PB-98). | Holdout design. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

---

## Related Playbooks & Templates

- [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [PB-03: Competitor Displacement](./03-competitor-displacement-surround-sound.md) · [PB-10: Signal Spike Blitz](./10-exp-dark-funnel-trigger-to-instant-surround-sound.md) · [PB-14: Customer Expansion](./14-customer-expansion-and-cross-sell-waterfall.md)
- [Methodology 02: Signal-Based GTM](../03-core-methodologies/02-signal-based-gtm-and-abx.md) · [Analytics 03: Pipeline Analytics & SLAs](../04-measurement-and-analytics/03-pipeline-analytics-and-slas.md) · [SOP 03: Signal-to-Outbound](../05-sops/03-signal-to-outbound-workflow-sop.md)
- [Playbook Map](../PLAYBOOK-MAP.md)
