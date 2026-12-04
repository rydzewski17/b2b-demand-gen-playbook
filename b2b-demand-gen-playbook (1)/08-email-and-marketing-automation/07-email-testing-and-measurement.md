# Email Testing & Measurement

> **Applies to:** All email streams | **Primary Owner:** Marketing Ops / Analytics | **Co-Owners:** Lifecycle Marketing, Head of Outbound | **Review Cadence:** Weekly (operating metrics) / Monthly (tests) / Quarterly (program value)

---

## 1. Measure What People Do, Not What Pixels Report

Opens used to be the default email metric. They are no longer reliable: with Apple Mail Privacy Protection enabled, messages in Apple Mail are reported as "opened" whatever the person did, which inflates open rates and distorts open-based segments, triggers, and subject-line tests. Some security filters also generate automated opens and clicks.

**Rule for this repository:** opens are never used for decisions, triggers, or test winners. Use replies, clicks (filtered for bots where your tool allows), conversions, and pipeline.

---

## 2. Metric Hierarchy

```mermaid
flowchart TD
    G["Guardrails:\ndelivery, bounces, complaints,\nunsubscribes"] --> E["Engagement:\nreplies, positive replies,\nfiltered clicks"]
    E --> A["Actions:\nhand-raisers, bookings,\ntool use, trials"]
    A --> P["Pipeline:\nSQOs, pipeline value,\nexpansion"]
    P --> R["Revenue and retention"]
```

| Stream | Primary metric | Secondary | Guardrails |
| :--- | :--- | :--- | :--- |
| Cold outreach | Positive replies and meetings per 100 contacted accounts | SQOs at 60–90 days | Complaint rate, bounce rate |
| Nurture | Hand-raisers per 100 enrolled (vs holdout) | Topic clicks | Unsubscribes, complaints |
| Newsletter | Engaged subscribers (clicks or replies in 90 days) | SQOs per subscriber cohort | Complaints, list decay |
| Trial onboarding | Activation milestone rate | Upgrades | Unsubscribes |
| Customer lifecycle | Feature adoption, expansion pipeline | Retention | Complaints from customers (must be near zero) |
| Event | Attendance rate, cohort hand-raisers | Pipeline from attendees | — |

---

## 3. A/B Testing Rules

1. **One variable per test** (subject, opening, angle, CTA, send time, or length).
2. **Primary metric chosen before the test** and never an open rate. For cold email: positive replies. For nurture: clicks on the CTA or hand-raisers.
3. **Sample size computed first.** Use the two-proportion formula in [PB-01 §10.2](../07-agent-playbooks/01-youtube-video-waterfall-to-handraiser.md#102-test-plan-bounded-staged). Reply-based tests need large sends; if you cannot reach the size, test a bigger change or aggregate across months.
4. **Randomize within one segment.** Do not compare different audiences.
5. **No peeking and stopping early** when a variant looks ahead.
6. **Log every test** in the [experiment log](../06-templates/04-experiment-brief-and-log.md): hypothesis, metric, sample, result, decision.

```mermaid
flowchart LR
    H["Hypothesis + one variable"] --> N["Compute sample size"]
    N --> Q{"Feasible within\nthe window?"}
    Q -- "No" --> BIG["Test a bigger change\nor aggregate"]
    Q -- "Yes" --> RUN["Randomize within segment\nand run to full sample"]
    RUN --> D["Decide on primary metric;\nconfirm with pipeline later"]
```

---

## 4. Holdouts for Programs

A/B tests compare two versions. They do not show whether a program is worth running at all. For nurture and lifecycle programs, hold out a random share of eligible contacts (planning default: 10–20%) who do not receive the program, and compare hand-raisers, activation, or expansion over the program window. Keep the holdout running long enough for B2B cycles.

---

## 5. Attribution Caveats

- **Email gets over-credited in last-touch models**: people click a nurture link right before a demo they had already decided to book. Use holdouts and SRA ([PB-101](../07-agent-playbooks/101-self-reported-attribution-rollout.md)).
- **Cold email gets under-credited** when the buyer later searches your brand. Ask in SRA and track meetings by account, not only by email click.
- **Bot clicks** inflate click rates on security-scanned corporate mail. Filter clicks that occur within seconds of delivery or on every link at once where your tool allows.

---

## 6. Weekly Email Health Dashboard

| Section | Metrics |
| :--- | :--- |
| Deliverability | Delivered rate, hard bounces, complaint rate by stream and domain, reputation (Postmaster) |
| Cold outreach | Contacted accounts, positive replies, meetings, opt-outs, by segment and template |
| Nurture and lifecycle | Enrollments, exits by reason, hand-raisers, unsubscribes, holdout comparison |
| Newsletter | Engaged subscribers, growth, unsubscribes |
| Tests | Live tests, readouts this week, decisions |

---

## 7. Maturity Levels: Basic → Advanced → Expert

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Opens removed from decisions; weekly dashboard of deliverability, replies, clicks, and hand-raisers. | Reporting from MAP and sequencer. | Dashboard reviewed weekly with actions. |
| **2. Advanced** | Pre-registered A/B tests with sample sizes; holdouts on the main nurture; bot-click filtering; SRA in reports. | Experiment log; analytics support. | Tests and holdouts drive program changes. |
| **3. Expert** | Program-level incrementality for all major flows; email included in budget decisions (PB-105) and mix modeling; automated alerts on guardrails. | Analytics team; data pipeline. | Top level. |

---

## Related

- [03. Cold Outreach Email Strategy §11](./03-cold-outreach-email-strategy.md) · [05. Lifecycle & Nurture Programs](./05-lifecycle-and-nurture-email-programs.md) · [Analytics 01: Hybrid Attribution](../04-measurement-and-analytics/01-hybrid-attribution-framework.md) · [Analytics 04: Experimentation](../04-measurement-and-analytics/04-experimentation-and-growth-loops.md)

**Sources:** Mailchimp, [Apple Mail Privacy Protection FAQ](https://mailchimp.com/help/apple-privacy-faq/) · Optimizely, [Apple Mail Privacy Protection](https://support.optimizely.com/hc/en-us/articles/4413205558541)
