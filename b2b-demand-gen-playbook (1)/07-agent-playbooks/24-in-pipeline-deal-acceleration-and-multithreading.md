# `[ESTABLISHED]` PB-24: In-Pipeline Deal Acceleration & Buying-Committee Multithreading

> **Playbook ID:** `PB-24` | **Lifecycle Status:** `ESTABLISHED`: marketing support for open opportunities (multithreading air cover, stage-specific proof, objection assets) is standard enterprise ABM practice (see [Motion 01 §6](../02-gtm-motions/01-enterprise-abm-sales-led.md)). Thresholds are planning defaults (see [PB-00 §2](./00-agent-playbook-schema-and-lifecycle.md)). | **Funnel Stage:** Open pipeline (Stage 1 to close) | **Best Fit Motions:** Enterprise and Mid-Market Sales-Led | **Autonomy Tier:** `L2` (the AE approves every account-specific action); `L3` only for ad audience updates within approved creative | **Category:** ABM & Enterprise | **Entry Level:** Advanced

---

## 0. Evidence Basis

| Layer | Status | Basis |
| :--- | :--- | :--- |
| Multithreading (engaging several buying-committee roles) on larger deals | **Established in practice** | Enterprise sales practice. |
| Stage-specific marketing assets (business case, security pack, references) | **Established in practice** | Standard sales enablement. |
| Contact-list and company-list ad targeting of open-deal accounts | **Established (platform-documented)** | Subject to platform minimums (LinkedIn: 300 matched members per ad set), so small deals often need pooled audiences. |
| Effect on win rate or cycle time | **Unknown until measured** | Use a randomized or matched comparison of open deals (§10). |
| Stall thresholds, role coverage targets | **Unvalidated assumptions** | Planning defaults. |

---

## 1. Thesis

Most demand programs stop at opportunity creation, yet larger deals are usually lost or delayed **after** that point: a role that was never engaged blocks the deal, the business case does not survive finance, or security review stalls it. PB-24 gives the AE a marketing partner for each open deal: it finds the **gap** blocking the next stage and supplies the asset or air cover that closes that gap.

The AE owns the deal. Marketing never contacts buyers on an open deal without the AE's approval.

---

## 2. When to Choose PB-24

**Choose it when:** deals involve several stakeholders; ACV is large enough to justify per-deal effort; the CRM records stage, contacts, and roles; AEs will share deal context weekly.

**Do not choose it when:** deals are single-decision-maker and short-cycle (use speed-to-lead and [PB-12](./12-high-intent-page-abandonment-recovery.md)); or AEs will not share deal context (the play will guess and annoy buyers).

---

## 3. Required Inputs

- [ ] Open opportunities with stage, close date, amount, and last activity.
- [ ] Contact roles per opportunity (champion, economic buyer, technical evaluator, security, procurement, end users).
- [ ] Stage exit criteria (what must be true to move to the next stage).
- [ ] Asset library by gap: business case template, ROI worksheet, security pack, implementation plan, reference list ([PB-15](./15-customer-advocacy-referral-flywheel.md)).
- [ ] AE approval workflow for any account-specific action.

---

## 4. Architecture: Gap → Asset

```mermaid
flowchart LR
    OPP["Open opportunity\nStage 1+"] --> DIAG{"What blocks\nthe next stage?"}
    DIAG -- "Single-threaded" --> G1["Role gap:\nengage missing roles"]
    DIAG -- "No business case" --> G2["Value gap:\nbusiness case + ROI"]
    DIAG -- "Security or IT review" --> G3["Risk gap:\nsecurity pack + tech session"]
    DIAG -- "Champion unsure" --> G4["Proof gap:\nreference call + case study"]
    DIAG -- "Stalled, no activity" --> G5["Momentum gap:\nexec-to-exec note"]
    G1 --> A1["Role-targeted ads +\nrole-specific asset via champion"]
    G2 --> A2["Co-built business case\nwith finance-ready numbers"]
    G3 --> A3["Security pack +\narchitect session"]
    G4 --> A4["Peer reference\nmatched by industry and size"]
    G5 --> A5["Exec sponsor note\napproved by AE"]
```

---

## 5. Gaps, Triggers & Assets

| Gap | Trigger (planning default) | Asset or action | Delivered by |
| :--- | :--- | :--- | :--- |
| **Role gap** | Deal above the multithreading threshold with fewer than 3 engaged roles at Stage 2+ | Role-specific one-pager the champion can forward; role-targeted LinkedIn ads to the account | Champion forwards; marketing runs ads |
| **Value gap** | Stage 2+ without a documented business case | Business case template filled with the buyer's own numbers | AE + solutions team |
| **Risk gap** | Security, legal, or IT review opened | Security pack, compliance documents, architecture session | Solutions/security team |
| **Proof gap** | Champion asks "who else like us?" | Reference call matched by industry and size, plus a case study | CS via PB-15 |
| **Momentum gap** | No logged activity for 21 days at Stage 2+ | Exec sponsor note or a new, relevant insight (not "checking in") | Exec, approved by AE |

---

## 6. Branch Logic

```mermaid
flowchart TD
    D["Open deal in weekly review"] --> Q1{"Close date pushed\n2+ times?"}
    Q1 -- "Yes" --> RISK["Flag at-risk.\nAE + manager review\nbefore any marketing action"]
    Q1 -- "No" --> Q2{"Gap identified\nby AE?"}
    Q2 -- "No" --> NONE["No marketing action.\nAir cover ads only"]
    Q2 -- "Yes" --> Q3{"Asset exists\nfor this gap?"}
    Q3 -- "Yes" --> SEND["AE approves.\nDeliver asset via right person"]
    Q3 -- "No" --> BUILD["Log asset gap.\nBuild if 3+ deals need it"]
    SEND --> Q4{"Stage moved within\n30 days?"}
    Q4 -- "Yes" --> WIN["Log gap closed.\nNext stage review"]
    Q4 -- "No" --> ESC["Escalate to AE manager.\nOne more action maximum"]
```

---

## 7. Coordination Sequence

```mermaid
sequenceDiagram
    participant CRM as CRM
    participant AG as Agent
    participant AE as AE
    participant MKT as ABM / Enablement
    participant CH as Champion
    CRM->>AG: Open deals, stages, contact roles, last activity
    AG->>AE: Weekly gap suggestions per deal
    AE->>AG: Confirm gap or correct it
    AG->>MKT: Asset request matched to gap
    MKT->>AE: Asset ready, tailored to account
    AE->>CH: Shares role one-pager or business case
    CH->>CH: Forwards to missing role
    AG->>CRM: Log action, role engaged, stage change
```

---

## 8. Hand-Raiser Path

On an open deal, the "hand-raise" is **a new role engaging** or **a stage exit criterion being met**. Track: new roles engaged, business case accepted, security review cleared, reference completed.

---

## 9. Exclusions & Fatigue Controls

- Never contact a buyer on an open deal without AE approval.
- Pause acquisition ads to open-deal accounts; replace with stage-relevant air cover.
- Do not send the same asset twice to the same role.
- Deals flagged at-risk by the AE manager get no automated actions.

---

## 10. Measurement & Attribution Caveats

1. **Primary:** win rate and cycle time for deals that received PB-24 support versus comparable deals that did not.
2. **Comparison design:** randomize eligible deals into supported and standard groups for one or two quarters if sales leadership agrees; otherwise use matched deals (same stage, size, segment) and state that the comparison is weaker.
3. **Selection effect:** AEs request help for deals they believe in. Unrandomized comparisons overstate the effect.
4. Small samples: enterprise deals are few. Judge over several quarters.

---

## 11. Test Plan

1. **Month 1:** Define gaps and triggers; inventory assets; run weekly gap reviews with two AEs.
2. **Quarter 1–2:** Extend to all AEs above the deal-size threshold, with randomized or matched comparison.
3. **Quarter review:** Keep gap types where supported deals move faster or win more often; retire the rest.

---

## 12. Adapting the Play

| Situation | Adaptation |
| :--- | :--- |
| Mid-market | Focus on value and proof gaps; lighter role targeting. |
| Very large deals | Full mutual action plan with the buyer; marketing supplies assets per milestone. |
| Procurement-heavy sectors | Add a procurement gap: vendor forms, compliance documents, standard terms summary. |

---

## 13. Failure Modes

1. **Marketing contacting buyers behind the AE.**
2. **"Checking in" messages** presented as acceleration.
3. **Generic assets** that do not address the actual gap.
4. **Crediting PB-24 for deals that would have closed anyway.**

---

## 14. Next Decision

Keep, retire, or rebuild each gap type based on the comparison. Escalate patterns (for example, most deals stalling at security) to product or sales leadership as a systemic issue.

---

## 15. YAML Spec

```yaml
playbook_id: "PB-24"
name: "In-Pipeline Deal Acceleration and Multithreading"
status: "ESTABLISHED"
version: "1.0.0"
autonomy_tier: "L2_DRAFT_ONLY"
gaps:
  role:     { trigger: "engaged_roles < 3 AND stage >= 2", action: ["role_one_pager_via_champion", "role_targeted_ads"] }
  value:    { trigger: "stage >= 2 AND no_business_case", action: ["business_case_with_buyer_numbers"] }
  risk:     { trigger: "security_or_it_review_open", action: ["security_pack", "architect_session"] }
  proof:    { trigger: "champion_requests_peer", action: ["matched_reference", "case_study"] }
  momentum: { trigger: "no_activity_days >= 21 AND stage >= 2", action: ["exec_sponsor_note"] }
rules:
  ae_approval_required: true
  at_risk_no_automation: true
  build_asset_if_needed_by_deals: 3
measurement:
  primary: ["win_rate", "cycle_time"]
  comparison: "randomized_deals_preferred_else_matched"
```

---

## Maturity Levels: Basic → Advanced → Expert

```mermaid
flowchart LR
    L1["Level 1: Basic\nGap review with 2 AEs"]
    L2["Level 2: Advanced\nAll large deals + assets"]
    L3["Level 3: Expert\nRandomized support"]
    L1 -- "Move up" --> L2
    L2 -- "Move up" --> L3
```

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Weekly gap review with two AEs using existing assets. | AE buy-in. | Gaps identified consistently. |
| **2. Advanced** | All deals above threshold with full gap asset library. | Asset library. | Win rate and cycle time tracked. |
| **3. Expert** | Randomized support vs standard deals for measurement; gap patterns sent to leadership. | Leadership agreement. | Top level. |

**Rule for agents:** run the highest level whose requirements are fully met. Do not skip a level: each one produces the data and habits the next one depends on.

---

## Related Playbooks & Templates

- [PB-23: Tiered ABM Orchestration](./23-tiered-abm-orchestration-1to1-1tofew-1tomany.md) · [PB-15: Advocacy & Referral](./15-customer-advocacy-referral-flywheel.md) · [PB-13: Win-Back](./13-closed-lost-and-stalled-opportunity-reengagement.md)
- [Motion 01: Enterprise ABM](../02-gtm-motions/01-enterprise-abm-sales-led.md) · [Analytics 03: Pipeline Analytics & SLAs](../04-measurement-and-analytics/03-pipeline-analytics-and-slas.md)
- [Playbook Map](../PLAYBOOK-MAP.md)
