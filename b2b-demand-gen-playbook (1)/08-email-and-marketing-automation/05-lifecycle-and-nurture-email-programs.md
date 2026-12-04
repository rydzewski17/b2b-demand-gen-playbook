# Lifecycle & Nurture Email Programs

> **Applies to:** All motions with opted-in leads or customers | **Primary Owner:** Lifecycle Marketing | **Co-Owners:** Product Growth, Customer Success, Sales Ops | **Review Cadence:** Monthly (flow metrics) / Quarterly (program map)

---

## 1. Principle: Every Email Moves Someone One Step

A nurture program is not a content calendar. Each flow exists to move a specific group of people **one step**: from subscriber to engaged, from engaged to hand-raiser, from new customer to activated, from activated to expanded. Each flow therefore has an entry rule, a goal, exit rules, and a metric that measures the step.

```mermaid
flowchart LR
    W["Welcome\n(new subscriber)"] --> N["Problem-aware nurture\n(by role)"]
    N --> HR["Hand-raiser path\n(sales)"]
    T["Trial or signup"] --> ON["Onboarding to\nactivation milestone"]
    ON --> PQL["PQL / upgrade\n(PB-17)"]
    C["New customer"] --> AD["Adoption"]
    AD --> EX["Expansion\n(PB-14)"]
    AD --> ADV["Advocacy\n(PB-15)"]
    R["Renewal window"] --> RN["Renewal\nprogram"]
    I["Inactive subscriber"] --> RE["Re-engagement,\nthen sunset"]
```

---

## 2. Program Catalog

| Program | Entry trigger | Goal (the one step) | Cadence (planning default) | Exit when | Primary metric |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Welcome** | New subscriber or content download | Set expectations; first useful content | 3 emails over ~10 days | Completed, unsubscribe, hand-raise | Clicks on content; unsubscribes |
| **Problem-aware nurture** | Engaged lead by role/segment | Lead takes a high-intent action | 1 email every 1–2 weeks for ~8 weeks | Hand-raise, opportunity, unsubscribe, no engagement | Hand-raisers per 100 enrolled |
| **Post-content (offer-specific)** | Download of a specific asset | Use of the related tool or session | 3–4 emails over 3 weeks | Same as above | Tool use / session bookings |
| **Event: pre** | Registration | Attendance | Confirmation + 2 reminders | Event starts | Attendance rate |
| **Event: post** | Attendance status | Next step by cohort ([PB-06](../07-agent-playbooks/06-webinar-and-live-workshop-conversion-waterfall.md)) | 2–3 emails over 10 days | Hand-raise, done | Hand-raisers by cohort |
| **Post-demo (no decision)** | Demo held, no next step in 7 days | Next meeting or clear "not now" | AE-led; marketing supplies assets | Meeting booked or closed-lost | Next-step rate |
| **Trial onboarding** | Signup | Activation milestone ([PB-17](../07-agent-playbooks/17-free-trial-activation-to-pql-handraiser.md)) | Progress-triggered, not time-only | Milestone, upgrade, trial end | Milestone rate |
| **Customer onboarding** | Contract signed | First value achieved | Tied to implementation steps | Value milestone | Time to first value |
| **Adoption** | Under-used features (health data) | Feature adoption | Monthly, trigger-based | Adopted, at risk (route to CS) | Feature adoption |
| **Expansion** | Expansion signal + healthy account | Expansion conversation ([PB-14](../07-agent-playbooks/14-customer-expansion-and-cross-sell-waterfall.md)) | CSM-approved, 2–3 touches | Opportunity or not now | Expansion pipeline |
| **Renewal** | 90–120 days before renewal | Smooth renewal with value review | CSM-led; 2–3 touches | Renewed | Gross retention |
| **Win-back** | Closed-lost trigger fires ([PB-13](../07-agent-playbooks/13-closed-lost-and-stalled-opportunity-reengagement.md)) | Re-opened conversation | One attempt per trigger | Reply or no reply | Re-opens |
| **Re-engagement / sunset** | No clicks or replies for a long period (e.g., 6 months) | Confirm interest or remove | 2 emails over 2 weeks | Clicks (stay) or removal | List health |

---

## 3. Writing Nurture That People Read

1. **Write for one role.** "IT directors at 200–1,000 person companies" beats "IT".
2. **One idea per email.** One insight, one link, one action.
3. **Teach before you sell.** At least most emails in a nurture should be useful even if the reader never buys (planning default: three helpful emails for every one offer).
4. **Send from a person** (a named expert or editor) where the program allows.
5. **Progress the argument.** Each email builds on the last: problem → consequence → approach → proof → offer.
6. **Use plain, scannable formatting.** Short paragraphs, descriptive links, one call to action.
7. **Respect the exit.** The moment someone hand-raises, the nurture stops and sales takes over.

### Example 6-email problem-aware nurture (role: RevOps lead, mid-market)

| # | Week | Job | Example subject | CTA |
| :--- | :--- | :--- | :--- | :--- |
| 1 | 0 | Name the problem | "Why territory plans drift by Q2" | Read the 4-minute explainer |
| 2 | 2 | Show the cost | "The hidden cost of quota rebuilds" | Use the cost calculator |
| 3 | 3 | Share an approach | "A simpler planning cadence" | Download the template |
| 4 | 5 | Peer proof | "How [approved customer] cut rebuild time" | Read the story |
| 5 | 6 | Answer an objection | "Do we need a new tool for this?" | Read the honest comparison |
| 6 | 8 | Offer | "Want a 20-minute planning review?" | Book a session |

---

## 4. Branching by Behavior

```mermaid
flowchart TD
    E["Nurture email sent"] --> Q1{"Clicked?"}
    Q1 -- "No" --> NX["Continue to next email"]
    Q1 -- "Yes" --> Q2{"Clicked a high-intent link?\n(pricing, demo, calculator)"}
    Q2 -- "Yes" --> HR["Exit nurture.\nRoute per SOP 05"]
    Q2 -- "No" --> TOP["Tag topic interest.\nNext email from that track"]
    NX --> Q3{"No clicks across\nthe whole program?"}
    Q3 -- "Yes" --> SL["Slow cadence or\nre-engagement later"]
    Q3 -- "No" --> CONT["Next program"]
```

**Branch on clicks, replies, form fills, and product events, not on opens** (opens are unreliable; see [doc 07](./07-email-testing-and-measurement.md)).

---

## 5. Exclusions & Fatigue Controls

- Global frequency cap across streams ([doc 01 §5](./01-email-program-architecture-and-marketing-automation.md)).
- Pause nurture for anyone in an active sales sequence or open opportunity.
- Customers never receive acquisition nurture.
- Sunset unengaged contacts; they harm deliverability and add nothing.

---

## 6. Maturity Levels: Basic → Advanced → Expert

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Welcome, newsletter, event, and one role-based nurture with exit on hand-raise. | MAP; forms; CRM sync. | Hand-raisers from nurture are measurable. |
| **2. Advanced** | Full program catalog by stage; behavior branches; product-event triggers for trials and customers; holdouts on main nurtures. | Product event feed; CS integration. | Holdouts show which programs add hand-raisers. |
| **3. Expert** | Next-best-message orchestration across programs; account-level coordination with ABM; content chosen by role and stage automatically within approved libraries. | Orchestration layer; content tagging. | Top level. |

---

## Related

- [01. Email Program Architecture](./01-email-program-architecture-and-marketing-automation.md) · [06. Email Copywriting Standards](./06-email-copywriting-standards.md) · [07. Email Testing & Measurement](./07-email-testing-and-measurement.md)
- [PB-17](../07-agent-playbooks/17-free-trial-activation-to-pql-handraiser.md) · [PB-14](../07-agent-playbooks/14-customer-expansion-and-cross-sell-waterfall.md) · [PB-60: Owned Newsletter](../07-agent-playbooks/60-owned-newsletter-as-media-asset.md) · [PB-97: Renewal-Risk Save](../07-agent-playbooks/97-renewal-risk-save-play.md)
