# `[ESTABLISHED]` PB-29: Microsoft Ads Search with LinkedIn Profile Targeting

> **Playbook ID:** `PB-29` | **Lifecycle Status:** `ESTABLISHED`: the mechanics are documented by platforms or are standard practice. Every threshold is a planning default until your own data replaces it (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)) | **Category:** Search & Paid Capture | **Entry Level:** Basic | **Funnel Stage:** Capture | **Best Fit Motions:** Mid-Market, Enterprise, SMB with defined ICP | **Autonomy Tier:** `L3`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| Microsoft Advertising can target search, dynamic search, shopping, and audience campaigns by LinkedIn company, industry, and job function | **Established (platform-documented)** | Microsoft Advertising help: LinkedIn profile targeting. |
| Profile targeting works as bid adjustments and does not narrow reach by default | **Established (platform-documented)** | Same source: profile targeting will not narrow the audience. |
| Company targeting is capped per ad group or campaign | **Established (platform-documented)** | Up to 1,000 companies in a single ad group or campaign. |
| Whether ICP bid adjustments improve SQO cost | **Unknown until measured** | Test against an unadjusted control. |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Thesis

Google captures most B2B search volume, but it cannot tell you who works where. Microsoft Ads can: it lets you raise or lower bids by the searcher's LinkedIn company, industry, and job function. On keywords that already convert, that turns the same query into a cheaper or more expensive click depending on whether the searcher fits your ICP. PB-29 runs Microsoft search as an ICP-weighted capture channel, imported from your Google structure but bid on fit.

## 2. When to Choose PB-29

**Choose it when:**
- Core keywords already convert on Google.
- ICP is definable by company list, industry, or job function.
- Your buyers use Windows/Edge/Bing in meaningful numbers (common in enterprise IT environments; verify with your analytics).

**Do not choose it when:**
- No proven keywords yet (fix PB-05 first).
- Your ICP is consumers or very small businesses with no LinkedIn presence.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Proven keyword set and ads from Google, imported.
- [ ] TAL as a company list (up to the platform cap per ad group).
- [ ] Target industries and job functions.
- [ ] Offline conversion import so bids learn from qualified outcomes.
- [ ] Negative keyword list carried over from Google.

## 4. Architecture

```mermaid
flowchart LR
    S0["Import proven Google
search campaigns"]
    S1["Add LinkedIn profile
layers: company, industry,
job function"]
    S2["Positive bid adjustments
for ICP, negative for
non-ICP functions"]
    S3["Route clicks to
message-matched pages"]
    S4["Judge on SQOs by
profile segment"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| TAL company searcher | Company on uploaded list | Positive bid adjustment |
| Target job function | e.g., IT, finance, operations as defined by ICP | Positive adjustment |
| Non-buyer functions | e.g., students, unrelated functions per ICP | Negative adjustment |
| Segment with SQOs above target cost | After sample-size minimum | Reduce adjustment one step |

## 6. Branch Logic

```mermaid
flowchart TD
    C["Click from Microsoft search"] --> Q1{"Matched to TAL\ncompany?"}
    Q1 -- "Yes" --> T1["Highest bid tier.\nRoute to tier-aware page"]
    Q1 -- "No" --> Q2{"Target industry and\njob function?"}
    Q2 -- "Yes" --> T2["Standard ICP tier"]
    Q2 -- "No" --> T3["Lowest tier or\nexcluded function"]
    T1 --> R["Review SQO cost\nby tier monthly"]
    T2 --> R
    T3 --> R
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nFunction bid layers"]
    L2["Level 2: Advanced\nTAL company tiers"]
    L3["Level 3: Expert\nSearch + audience by segment"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Import Google campaigns; add job-function and industry bid adjustments on top 20 keywords. | Proven keywords; conversion tracking. | One quarter of data shows cost differences by profile segment. |
| **2. Advanced** | Company-list targeting for TAL; offline SQO import; separate ad groups by tier with tier-aware landing pages. | TAL upload within the company cap; CRM offline conversions. | TAL tier converts reliably; enough volume to test audience campaigns. |
| **3. Expert** | Microsoft Audience ads to the same LinkedIn segments for TAL air cover; bid adjustments tuned automatically from SQO cost by segment within caps. | Automated reporting by segment; human approval for budget moves beyond cap. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

Same demo and pricing paths as Google search; TAL clicks can see a tier-aware page with industry proof.

## 9. Exclusions & Fatigue Controls

- Carry over all Google negatives.
- Exclude customer and job-seeker queries.
- Do not target more companies than the platform cap per ad group; split lists instead.

## 10. Measurement & Attribution Caveats

1. Compare SQO cost by profile segment, not CPC.
2. Run an unadjusted control ad group for one quarter to measure the effect of the adjustments.
3. Microsoft and Google audiences overlap; judge total SQOs, not channel-claimed conversions.

## 11. Test Plan

1. Duplicate the top campaign: one with profile adjustments, one without, equal budgets for 8 weeks.
2. Compare SQOs and SQO cost.
3. Keep the winner and record the adjustment levels.

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Enterprise IT buyers | Lean on company targeting with TAL tiers. |
| SMB | Use industry and job function only. |
| Non-US markets | Check availability of profile targeting by country before launch. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Assuming profile targeting narrows reach (it adjusts bids unless you exclude).
2. Uploading one oversized company list beyond the cap.
3. Judging on platform conversions.

## 14. Next Decision

- Keep, expand to audience campaigns, or limit to TAL only, based on SQO cost by segment.

## 15. YAML Spec

```yaml
playbook_id: PB-29
name: Microsoft Ads Search with LinkedIn Profile Targeting
status: ESTABLISHED
version: 1.0.0
category: Search & Paid Capture
entry_level: Basic
autonomy_tier: L3_SUPERVISED_CLOSED_LOOP
funnel_stage: Capture
triggers:
- signal: TAL company searcher
  rule: Company on uploaded list
  action: Positive bid adjustment
- signal: Target job function
  rule: e.g., IT, finance, operations as defined by ICP
  action: Positive adjustment
- signal: Non-buyer functions
  rule: e.g., students, unrelated functions per ICP
  action: Negative adjustment
- signal: Segment with SQOs above target cost
  rule: After sample-size minimum
  action: Reduce adjustment one step
levels:
  basic: Import Google campaigns; add job-function and industry bid adjustments on top 20 keywords.
  advanced: Company-list targeting for TAL; offline SQO import; separate ad groups by tier with tier-aware landing pages.
  expert: Microsoft Audience ads to the same LinkedIn segments for TAL air cover; bid adjustments tuned automatically from
    SQO cost by segment within caps.
exclusions:
- Carry over all Google negatives.
- Exclude customer and job-seeker queries.
- Do not target more companies than the platform cap per ad group; split lists instead.
measurement:
  primary: Compare SQO cost by profile segment, not CPC.
```

---

## Related Playbooks & Templates

- [PB-05](./05-google-search-intent-ladder-and-rlsa-loop.md) · [PB-28](./28-branded-search-defense-and-competitor-conquest.md) · [PB-23](./23-tiered-abm-orchestration-1to1-1tofew-1tomany.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)

**Sources (platform facts):** Microsoft Advertising, [LinkedIn profile targeting](https://help.ads.microsoft.com/apex/index/3/en/56905)
