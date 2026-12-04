# `[ESTABLISHED]` PB-28: Branded Search Defense & Competitor Conquest Policy

> **Playbook ID:** `PB-28` | **Lifecycle Status:** `ESTABLISHED`: the mechanics are documented by platforms or are standard practice. Every threshold is a planning default until your own data replaces it (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)) | **Category:** Search & Paid Capture | **Entry Level:** Basic | **Funnel Stage:** Capture | **Best Fit Motions:** All | **Autonomy Tier:** `L3`

---

## 0. Evidence Basis
| Layer | Status | Basis |
| :--- | :--- | :--- |
| Competitors can bid on your brand terms and you on theirs (trademark rules limit ad text, not keywords, in many markets) | **Platform policy, region-dependent** | Check the trademark policy of each ad platform and market before writing ad copy. |
| Branded search captures demand created elsewhere | **Established in practice** | Brand queries reflect existing awareness; see [Analytics 02](../04-measurement-and-analytics/02-incrementality-and-mmm.md). |
| Incremental value of paying for your own brand clicks | **Unknown until measured** | Depends on competitor pressure; measured by a pause test (PB-103). |
| Thresholds, windows, caps, and cadences in this file | **Unvalidated assumptions** | Planning defaults. Replace with account data within 30–60 days. |

## 1. Thesis

Branded search usually looks like the best campaign in the account because it harvests demand other channels created. That makes two mistakes common: overspending on brand clicks that would arrive organically anyway, and ignoring competitors who quietly take position on your name. PB-28 sets a written policy: defend brand where rivals actually bid, measure what brand spend adds, and bid on competitor names only when you have an honest comparison page to send people to.

## 2. When to Choose PB-28

**Choose it when:**
- You have measurable brand search volume.
- Competitors are, or might be, bidding on your brand.
- You have or can build a fair comparison page per main competitor.

**Do not choose it when:**
- Brand volume is negligible (spend on creation first).
- Legal or partner agreements prohibit competitor bidding.
- You would only send competitor traffic to your homepage.

## 3. Required Inputs (Pre-Flight Gate)

The agent refuses to launch until every item is present; a missing item becomes a request to the human owner, not a guess.

- [ ] Brand term list (name, product names, common misspellings).
- [ ] Competitor auction data (auction insights) for brand terms.
- [ ] Comparison page per competitor, reviewed by legal for claims.
- [ ] Organic rank and site-link coverage for brand queries.
- [ ] Offline conversion import so brand campaigns are judged on SQOs, not form fills.

## 4. Architecture

```mermaid
flowchart LR
    S0["Brand and competitor
term inventory"]
    S1["Auction check:
who bids on our brand?"]
    S2["Brand policy:
defend, test, or reduce"]
    S3["Competitor terms ->
honest comparison pages"]
    S4["Judge on SQOs
and pause-test lift"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

## 5. Triggers, Audiences & Thresholds

| Signal or audience | Rule (planning default) | Action |
| :--- | :--- | :--- |
| Competitor appears in brand auction | Impression share for a rival above a small threshold for 2 weeks | Keep brand campaign live; defend with site links and pricing/comparison links |
| No rival in brand auction | Sustained absence for 4+ weeks | Schedule a brand pause or bid-down test (PB-103) |
| Competitor brand query | Exact and phrase match only | Send to the matching comparison page, never the homepage |
| Brand + 'pricing' / 'reviews' / 'alternatives' | Any volume | Own these with dedicated pages; they leak to review sites otherwise |

## 6. Branch Logic

```mermaid
flowchart TD
    A["Brand term in review"] --> Q1{"Rivals bidding\non this term?"}
    Q1 -- "Yes" --> D["Defend: keep live,\nfull site links,\npricing and compare links"]
    Q1 -- "No" --> Q2{"Organic rank 1\nwith site links?"}
    Q2 -- "Yes" --> T["Test: pause or bid down\nin half of regions"]
    Q2 -- "No" --> K["Keep live while\nfixing organic"]
    T --> Q3{"Brand SQOs dropped\nin test regions?"}
    Q3 -- "Yes" --> D2["Restore spend.\nRecord lift"]
    Q3 -- "No" --> R["Reduce spend.\nRe-check auctions monthly"]
```

## 7. Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nBrand campaign live"]
    L2["Level 2: Advanced\nPolicy + pause tests"]
    L3["Level 3: Expert\nAuto defend or reduce"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Brand campaign with exact terms, site links, and competitor exclusions; manual monthly auction review. | Search account, brand list, conversion tracking. | Brand spend is material or a rival appears in auctions. |
| **2. Advanced** | Written policy per term; comparison pages per competitor; offline SQO import; quarterly pause or bid-down test. | Comparison pages approved by legal; CRM offline conversions; geo split ability. | Test results show which terms need defense; competitor terms produce SQOs. |
| **3. Expert** | Automated auction monitoring that flips terms between defend and reduce; competitor conquest tied to PB-03 switch offers; brand lift tracked as a creation-channel health metric. | Daily auction data feed; rules engine with human approval for spend changes above cap. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

## 8. Hand-Raiser Path

Brand and competitor clicks land on pages with a direct demo or pricing path. Competitor visitors get the comparison page with a switch-assessment offer (see [PB-03](./03-competitor-displacement-surround-sound.md)).

## 9. Exclusions & Fatigue Controls

- Exclude existing-customer login and support queries (add 'login', 'support', 'status' as negatives).
- Exclude job-seeker queries ('careers', 'jobs', 'salary').
- Never use a competitor's trademark in ad text where the platform or market prohibits it.

## 10. Measurement & Attribution Caveats

1. Judge brand on incremental SQOs from pause or bid-down tests, not on brand ROAS.
2. Competitor terms are judged on SQOs and win rate of those deals, not click volume.
3. Branded search volume is also an outcome metric for creation playbooks; changing brand bids changes that reading.

## 11. Test Plan

1. Pick matched regions; pause or bid down brand terms in half for 4 weeks.
2. Compare brand-sourced SQOs, total SQOs, and organic brand clicks by region.
3. Restore and record the result in the experiment log.

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Strong competitor bidding on your brand | Defend permanently; test ad copy that names your unique strengths. |
| Category-defining brand with no rivals | Run pause tests early; move savings to creation plays. |
| Regulated markets | Legal review of every comparison claim. |

**Escalate to a human** for any new claim, offer, pricing language, competitor mention, or change to data handling.

## 13. Failure Modes

1. Treating brand ROAS as proof of marketing performance.
2. Sending competitor traffic to a generic homepage.
3. Disparaging competitors in ad text.
4. Pausing brand without a measurement design.

## 14. Next Decision

- Defend, test, or reduce each brand term; keep or stop each competitor term based on SQOs.

## 15. YAML Spec

```yaml
playbook_id: PB-28
name: Branded Search Defense & Competitor Conquest Policy
status: ESTABLISHED
version: 1.0.0
category: Search & Paid Capture
entry_level: Basic
autonomy_tier: L3_SUPERVISED_CLOSED_LOOP
funnel_stage: Capture
triggers:
- signal: Competitor appears in brand auction
  rule: Impression share for a rival above a small threshold for 2 weeks
  action: Keep brand campaign live; defend with site links and pricing/comparison links
- signal: No rival in brand auction
  rule: Sustained absence for 4+ weeks
  action: Schedule a brand pause or bid-down test (PB-103)
- signal: Competitor brand query
  rule: Exact and phrase match only
  action: Send to the matching comparison page, never the homepage
- signal: Brand + 'pricing' / 'reviews' / 'alternatives'
  rule: Any volume
  action: Own these with dedicated pages; they leak to review sites otherwise
levels:
  basic: Brand campaign with exact terms, site links, and competitor exclusions; manual monthly auction review.
  advanced: Written policy per term; comparison pages per competitor; offline SQO import; quarterly pause or bid-down test.
  expert: Automated auction monitoring that flips terms between defend and reduce; competitor conquest tied to PB-03 switch
    offers; brand lift tracked as a creation-channel health metric.
exclusions:
- Exclude existing-customer login and support queries (add 'login', 'support', 'status' as negatives).
- Exclude job-seeker queries ('careers', 'jobs', 'salary').
- Never use a competitor's trademark in ad text where the platform or market prohibits it.
measurement:
  primary: Judge brand on incremental SQOs from pause or bid-down tests, not on brand ROAS.
```

---

## Related Playbooks & Templates

- [PB-03](./03-competitor-displacement-surround-sound.md) · [PB-05](./05-google-search-intent-ladder-and-rlsa-loop.md) · [PB-103](./103-branded-search-pause-and-lift-test.md) · [Analytics 02: Incrementality](../04-measurement-and-analytics/02-incrementality-and-mmm.md) · [PB-00: Schema & Lifecycle](./00-agent-playbook-schema-and-lifecycle.md) · [Playbook Map](../PLAYBOOK-MAP.md)
