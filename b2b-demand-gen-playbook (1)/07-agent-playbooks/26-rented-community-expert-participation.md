# `[ESTABLISHED]` PB-26: Rented Community Expert Participation → Self-Reported Demand

> **Playbook ID:** `PB-26` | **Lifecycle Status:** `ESTABLISHED`: named experts participating helpfully in existing practitioner communities is a standard community-led practice (operating rules in [Methodology 01 §4](../03-core-methodologies/01-dark-social-and-zero-click.md)). Cadences and ratios are planning defaults (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)). | **Funnel Stage:** Creation (trust with buyers not yet in market) | **Best Fit Motions:** All, especially DevTools, RevOps/Marketing tools, Advisory | **Autonomy Tier:** `L2` maximum. **Agents draft and research; humans post.** Agents never post in communities under a person's name. | **Category:** Communities & Peer | **Entry Level:** Basic

---

## 0. Evidence Basis

| Layer | Status | Basis |
| :--- | :--- | :--- |
| Buyers ask peers for recommendations in communities (Slack groups, forums, subreddits, professional groups) | **Established in practice** | Dark-social behavior described in [Methodology 01](../03-core-methodologies/01-dark-social-and-zero-click.md). |
| Each community's own rules on self-promotion and vendor participation | **Community-specific fact** | Read and follow each community's rules; many ban vendor links or require disclosure. |
| Pipeline caused by participation | **Hard to measure directly** | Measured through self-reported attribution and leading indicators (§10). |
| Give-to-mention ratio, cadence, number of communities | **Unvalidated assumptions** | Planning defaults. |

---

## 1. Thesis

Buyers increasingly decide which vendors to shortlist inside conversations you cannot track: peer Slack groups, forums, and private channels. You cannot buy your way into those conversations, but **named experts who are consistently useful** become the people others recommend and tag.

PB-26 makes that participation systematic without making it spammy: pick a few communities where the ICP actually talks, put named experts in them with clear rules, use an agent to find questions worth answering and to mine recurring themes, and measure through what buyers say when they arrive.

---

## 2. When to Choose PB-26

**Choose it when:** your ICP gathers in identifiable communities; you have subject-matter experts with time (planning default: a few hours per week each); and leadership accepts slow, indirect measurement.

**Do not choose it when:** the only available participants would be brand accounts or junior staff without expertise; communities forbid vendor participation; or the team needs short-term lead volume.

---

## 3. Required Inputs

- [ ] Community shortlist with: where the ICP is, activity level, and **the community's rules on vendors and promotion** (recorded per community).
- [ ] 2–4 named experts who will post under their own names and disclose their employer.
- [ ] Engagement rules (below), signed off by the experts.
- [ ] Self-reported attribution field ("How did you hear about us?", open text) on hand-raiser forms.
- [ ] A shared backlog for recurring questions (feeds content and sales enablement).

**Engagement rules (from Methodology 01):** no unprompted links; named individuals, never brand accounts; disclose affiliation whenever your product comes up; many helpful answers for every mention of your product (planning default 10:1); mention alternatives honestly.

---

## 4. Architecture

```mermaid
flowchart LR
    subgraph FIND["Agent: Find (daily)"]
        F1["Monitor public threads\nin approved communities"]
        F2["Flag questions where an\nexpert can genuinely help"]
    end

    subgraph ANSWER["Expert: Answer (human)"]
        A1["Complete, vendor-neutral\nanswer under own name"]
        A2["Mention product only if\nrelevant, with disclosure"]
    end

    subgraph MINE["Agent: Mine (weekly)"]
        M1["Recurring questions\nand objections"]
        M2["Content backlog:\nBOFU articles, sales cards"]
    end

    subgraph EARN["Earned Signals"]
        E1["Expert tagged or\nrecommended by others"]
        E2["Profile visits and\ndirect messages"]
        E3["SRA mentions on\nhand-raiser forms"]
    end

    HR["Hand-raiser:\narrives via search, site,\nor direct message"]

    F1 --> F2
    F2 --> A1
    A1 --> A2
    A1 --> E1
    A2 --> E2
    F1 --> M1
    M1 --> M2
    E1 --> E3
    E2 --> HR
    E3 --> HR
```

---

## 5. Triggers & Actions

| Trigger | Action | Who |
| :--- | :--- | :--- |
| Question in the expert's area, unanswered or poorly answered | Draft research notes (not a post) for the expert | Agent → expert |
| Someone asks for vendor recommendations in your category | Expert answers with criteria for choosing and honest options, discloses affiliation if mentioning your product | Expert only |
| Your product is criticized | Expert acknowledges, clarifies facts, offers help in direct message; no argument | Expert, with PR/PMM awareness if serious |
| Question recurs 3+ times in a month | Add to content backlog; create an ungated answer on your site | Agent → content team |
| Member sends a direct message asking for help | Expert helps; offers a call only if the member asks for one | Expert |

---

## 6. Branch Logic: Should the Expert Respond?

```mermaid
flowchart TD
    Q["Flagged thread"] --> R1{"Community rules allow\nvendor-employee replies?"}
    R1 -- "No" --> SKIP["Do not reply.\nUse for research only"]
    R1 -- "Yes" --> R2{"Can the expert give a\ncomplete, useful answer?"}
    R2 -- "No" --> SKIP
    R2 -- "Yes" --> R3{"Is the product\ngenuinely relevant?"}
    R3 -- "No" --> HELP["Answer fully.\nNo product mention"]
    R3 -- "Yes" --> R4{"Give-to-mention ratio\nwithin limit this month?"}
    R4 -- "No" --> HELP
    R4 -- "Yes" --> DISC["Answer fully, mention product\nwith disclosure and alternatives"]
```

---

## 7. Weekly Operating Sequence

```mermaid
sequenceDiagram
    participant AG as Agent
    participant EXP as Expert
    participant PMM as Content / PMM
    participant CRM as CRM
    AG->>AG: Scan approved communities (public threads only)
    AG->>EXP: Daily digest: 3-5 threads worth answering, with research notes
    EXP->>EXP: Writes and posts own answers
    EXP->>AG: Logs posts and any product mentions
    AG->>PMM: Weekly themes: recurring questions and objections
    PMM->>PMM: Builds ungated answers and sales cards
    CRM->>AG: SRA text from hand-raiser forms
    AG->>PMM: Monthly report: community mentions in SRA by community
```

---

## 8. Hand-Raiser Path

Community participation rarely produces a direct click. Hand-raisers arrive through search, the website, or a direct message to the expert. The **self-reported attribution field** captures them: track mentions of community names, expert names, and "a peer recommended you".

---

## 9. Exclusions & Fatigue Controls

- Only communities on the approved list; only public threads; never scrape private or member-only content against the community's terms.
- No automated posting, no brand accounts, no undisclosed employees.
- Give-to-mention ratio enforced per expert per month.
- Never move a community conversation into a sales sequence without the member asking.

---

## 10. Measurement & Attribution Caveats

1. **Primary:** share of hand-raisers whose SRA mentions a community, an expert, or a peer recommendation, by community, tracked monthly.
2. **Leading indicators:** expert tags and recommendations by others, direct messages received, recurring questions captured.
3. **No click-path attribution** is expected. Do not judge PB-26 on last-touch reports.
4. SRA is imperfect (memory, form design), but it is the most direct evidence available for this channel. See [Analytics 01](../04-measurement-and-analytics/01-hybrid-attribution-framework.md).

---

## 11. Test Plan

1. **Quarter 1:** 2–3 communities, 2 experts. Baseline SRA mentions before starting.
2. **Quarter 2:** Continue; compare SRA mention share and leading indicators against baseline.
3. **Review:** keep communities where experts gain recommendations; drop the rest. Expect slow movement; judge after two quarters minimum.

---

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| DevTools | Communities are technical (forums, repos, Discord); experts are engineers; code examples matter more than opinions. |
| Enterprise exec buyers | Communities are private councils; participation is by invitation; consider [PB-22](./22-exp-private-peer-roundtable-series.md) instead. |
| Advisory firms | The founder or partners are the experts; community presence is often the main pipeline source. |

---

## 13. Failure Modes

1. **Link dropping and promotion** that gets experts banned.
2. **Brand accounts or ghostwritten posts** under an expert's name.
3. **Undisclosed affiliation** when mentioning the product.
4. **Pushing community members into sales sequences.**
5. **Quitting after one quarter** because last-touch reports show nothing.

---

## 14. Next Decision

After two quarters: expand to more communities or experts if SRA mention share is rising; change communities if experts are active but nobody engages; stop if experts cannot sustain the time.

---

## 15. YAML Spec

```yaml
playbook_id: "PB-26"
name: "Rented Community Expert Participation"
status: "ESTABLISHED"
version: "1.0.0"
autonomy_tier: "L2_DRAFT_ONLY"
agent_role: ["monitor_public_threads", "flag_questions", "research_notes", "theme_mining", "sra_reporting"]
agent_never: ["post", "dm_members", "scrape_private_content", "add_members_to_sequences"]
rules:
  named_experts_only: true
  disclose_affiliation_on_product_mention: true
  give_to_mention_ratio: 10                # ASSUMPTION
  follow_each_community_rules: true
measurement:
  primary: "sra_mention_share_by_community_monthly"
  leading: ["expert_tags_by_others", "dms_received", "recurring_questions_logged"]
  min_quarters_before_decision: 2
```

---

## Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\n2 communities, 2 experts"]
    L2["Level 2: Advanced\nAgent finds + mines"]
    L3["Level 3: Expert\nExpert network by topic"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Two communities, two named experts, weekly participation. | Expert time; rules. | Experts are recognized in communities. |
| **2. Advanced** | Agent-assisted thread finding and theme mining; SRA reporting. | Monitoring; SRA. | SRA mentions rise. |
| **3. Expert** | Expert network by topic aligned to account plans and content backlog. | Program owner. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

---

## Related Playbooks & Templates

- [PB-27: Owned Community → Account-Signal Pipeline](./27-exp-owned-community-to-account-signal-pipeline.md) · [PB-22: Peer Roundtable Series](./22-exp-private-peer-roundtable-series.md) · [PB-15: Advocacy & Referral](./15-customer-advocacy-referral-flywheel.md)
- [Methodology 01: Dark Social & Zero-Click](../03-core-methodologies/01-dark-social-and-zero-click.md) · [Analytics 01: Hybrid Attribution](../04-measurement-and-analytics/01-hybrid-attribution-framework.md)
- [Playbook Map](../PLAYBOOK-MAP.md)
