# `[ESTABLISHED]` PB-53: Category Point-of-View Launch (Name the Problem)

> **Playbook ID:** `PB-53` | **Lifecycle Status:** `ESTABLISHED`: the mechanics are documented by platforms or are standard practice. Every threshold is a planning default until your own data replaces it (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)) | **Category:** Content, SEO & AI Search | **Entry Level:** Expert | **Funnel Stage:** Creation | **Best Fit Motions:** Mid-Market, Enterprise, category challengers | **Autonomy Tier:** `L2`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| A strong point of view (strategic narrative) aligns marketing and sales messaging | **Established in practice** | See [Foundations 03](../01-foundations/03-messaging-category-design.md). |
| Naming a new category is risky and slow | **Known risk** | Many category launches fail to stick. |
| Pipeline effect | **Unknown until measured** | Message tests and win rates. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Thesis

Buyers remember a sharp diagnosis of a problem they feel more than a list of features. A point-of-view (POV) launch names the shift in the market, the problem it creates, and the new approach, then repeats it everywhere: website, sales deck, ads, events, executive content. PB-53 tests the POV with buyers before launch and keeps it consistent long enough to register.

## 2. When to Choose PB-53

**Choose it when:**
- Positioning is clear (Foundations 03 done).
- Leadership will commit to one narrative for 2+ quarters.
- Sales will use the new deck.

**Do not choose it when:**
- Positioning is still unsettled.
- The POV would be invented rather than drawn from buyer reality.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Buyer interviews validating the problem framing.
- [ ] Narrative document: shift, problem, stakes, new approach, proof.
- [ ] Message test plan (PB-109 synthetic pre-test optional, real buyer tests required).
- [ ] Channel rollout plan.
- [ ] Sales enablement.

## 4. Architecture

```mermaid
flowchart LR
    S0["Buyer interviews:
validate the problem"]
    S1["Narrative doc:
shift, problem, new way"]
    S2["Message test with
real buyers"]
    S3["Launch across all
channels for 2 quarters"]
    S4["Track message pull-through
and win rate"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Message test result | Pre-launch | Pick strongest framing |
| Sales adoption | Monthly | Coach where the deck is not used |
| Buyers repeat the phrasing | Calls and SRA | Evidence of pull-through |

## 6. Branch Logic

```mermaid
flowchart TD
    N["Candidate narrative"] --> Q1{"Buyers recognize\nthe problem?"}
    Q1 -- "No" --> R["Rework from interviews"]
    Q1 -- "Yes" --> Q2{"Proof exists for\nthe new approach?"}
    Q2 -- "No" --> P["Gather proof first\n(PB-15)"]
    Q2 -- "Yes" --> L["Launch everywhere"]
    L --> Q3{"Pull-through after\n2 quarters?"}
    Q3 -- "Yes" --> K["Keep and deepen"]
    Q3 -- "No" --> RE["Revise framing"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nFix positioning"]
    L2["Level 2: Advanced\nPOV + deck + content"]
    L3["Level 3: Expert\nFull category launch"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Not applicable at Basic; fix positioning first. | n/a | Positioning work done. |
| **2. Advanced** | POV document, website and deck rewrite, executive content series. | Leadership sign-off; PMM. | Sales uses the narrative; buyers repeat phrases. |
| **3. Expert** | Full launch: research report (PB-44), event, analyst briefings (PB-62), ads; measured by message pull-through and win rate. | Cross-functional program. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

The POV drives a diagnostic offer: 'assess how exposed you are to [the problem]'.

## 9. Exclusions & Fatigue Controls

- Do not invent statistics to dramatize the problem.

## 10. Measurement & Attribution Caveats

1. Message pull-through in calls (transcripts) and SRA.
2. Win rate and deal size before vs after.
3. Branded and category-term search.

## 11. Test Plan

1. Pre-launch message tests with real buyers; post-launch quarterly review.

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Advisory | The POV is the firm's flagship. |
| PLG | POV expressed through product templates and content. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Changing narrative every quarter.
2. Category name nobody searches or says.
3. No proof.

## 14. Next Decision

- Keep, revise, or retire the narrative after two quarters.

## 15. YAML Spec

```yaml
playbook_id: PB-53
name: Category Point-of-View Launch (Name the Problem)
status: ESTABLISHED
version: 1.0.0
category: Content, SEO & AI Search
entry_level: Expert
autonomy_tier: L2_DRAFT_ONLY
funnel_stage: Creation
triggers:
- signal: Message test result
  rule: Pre-launch
  action: Pick strongest framing
- signal: Sales adoption
  rule: Monthly
  action: Coach where the deck is not used
- signal: Buyers repeat the phrasing
  rule: Calls and SRA
  action: Evidence of pull-through
levels:
  basic: Not applicable at Basic; fix positioning first.
  advanced: POV document, website and deck rewrite, executive content series.
  expert: 'Full launch: research report (PB-44), event, analyst briefings (PB-62), ads; measured by message pull-through and
    win rate.'
exclusions:
- Do not invent statistics to dramatize the problem.
measurement:
  primary: Message pull-through in calls (transcripts) and SRA.
```

---

## Related Playbooks & Templates

- [PB-44](./44-original-research-report-tentpole.md) · [PB-62](./62-analyst-relations-to-shortlist.md) · [PB-54](./54-founder-and-executive-linkedin-content-system.md) · [Foundations 03](../01-foundations/03-messaging-category-design.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
