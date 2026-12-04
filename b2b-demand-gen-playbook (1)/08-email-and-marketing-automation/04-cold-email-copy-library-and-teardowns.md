# Cold Email Copy Library & Teardowns

> **Applies to:** All outbound motions | **Primary Owner:** Head of Outbound / PMM | **Review Cadence:** Monthly (retire losers, add winners from tests)

---

## 0. How to Use This Library

These are **starting structures**, not send-ready emails. Each template shows the shape that works for one reason to write (see [03 §4](./03-cold-outreach-email-strategy.md)). Before sending:

1. Replace every bracketed field with a **verified** fact. If a fact cannot be verified, use the segment version or do not send.
2. Replace proof placeholders only with approved claims that have a `claim_id`.
3. Read it aloud. If it does not sound like something you would say to a peer, rewrite it.
4. Run the checklist in [06 §8](./06-email-copywriting-standards.md).

**Names used below (Northwind, Fabrikam, Contoso) are fictional.** All templates are written for this repository; adapt them to your voice.

```mermaid
flowchart LR
    T["Pick template by\nreason to write"] --> F["Fill with verified facts\nand approved proof"]
    F --> C["Cut to under ~125 words"]
    C --> Q["QA checklist\n(doc 06)"]
    Q --> S["Send from a real mailbox"]
    S --> M["Log angle and result\nfor testing"]
```

---

## 1. First-Touch Templates by Reason

### T1. Hiring signal
**Subject:** regional build-out

> Hi [First name],
>
> Noticed [Company] is hiring [three regional sales managers] across [the Midwest].
>
> When teams add a second management layer, territory and quota plans usually drift within a quarter, because they still live in spreadsheets owned by one ops person.
>
> [Approved customer] hit the same wall at [similar stage] and moved planning into [category] before the new managers started. [Approved outcome].
>
> Is territory planning on your list for this build-out, or already handled?
>
> [Name]

**Why it works:** opens with their situation; names a consequence they will recognize; one proof; a yes/no ask.

---

### T2. New leader (30–60 days into the role)
**Subject:** first 90 days in [function]

> Hi [First name],
>
> Congrats on the new role at [Company].
>
> Most [role]s we work with spend their first quarter answering one question: [specific question, e.g., "which accounts are actually worth our reps' time?"]. We put together a short worksheet that [role]s use to answer it in a week instead of a quarter.
>
> Want me to send it over? No call needed.
>
> [Name]

**Why it works:** gives value before asking for time; respects that new leaders are flooded with vendor pitches.

---

### T3. Champion moved to a new company
**Subject:** congrats on [New company]

> Hi [First name],
>
> Saw you joined [New company]. Congratulations, that's a great team.
>
> No pitch here. Thanks again for everything you did with us at [Old company]; [specific thing they did, e.g., "the rollout to the EMEA team"] is still the example we point people to.
>
> [Name]

**Follow-up 30–60 days later:**

> Hi [First name], hope the first weeks at [New company] have gone well. If [problem you solved together] shows up there too, happy to share what we'd do differently the second time. Either way, good luck.

**Why it works:** relationship first; the offer comes after they have settled in ([PB-63](../07-agent-playbooks/63-champion-job-change-follow.md)).

---

### T4. Funding round
**Subject:** after the [Series B]

> Hi [First name],
>
> Congrats on the [Series B]. The announcement mentioned [growing the sales team / expanding into Europe].
>
> The part of that plan that usually breaks first is [specific operational problem]. We helped [approved customer] [approved outcome] in the six months after their round.
>
> Is [problem] something you're planning for now, or later in the year?
>
> [Name]

---

### T5. Technology change (complementary tool added)
**Subject:** [Tool] + [your category]

> Hi [First name],
>
> Looks like [Company] recently started using [complementary tool].
>
> Teams that pair [tool] with [your category] usually do it to [specific workflow outcome]. We built a native integration for exactly that; setup takes [approved time].
>
> Useful to see how it works, or not relevant yet?
>
> [Name]

**Caution:** technographic data can be wrong. Verify the tool change (job posts, public pages) before writing ([PB-66](../07-agent-playbooks/66-technographic-change-trigger.md)).

---

### T6. Public statement (earnings call, interview, post)
**Subject:** your point on [topic]

> Hi [First name],
>
> In [the Q3 call / your interview with X], you said [accurate short paraphrase of the priority].
>
> We see that priority stall most often at [specific step]. One thing that helps: [one concrete idea they can use without you].
>
> If it's useful, I can share how [approved customer] handled the same step.
>
> [Name]

**Rule:** quote or paraphrase accurately and link the source in your notes. Never stretch what they said.

---

### T7. Peer pattern (no trigger available)
**Subject:** [role] + [problem]

> Hi [First name],
>
> Most [industry] [role]s we talk to at [size range] companies [specific, true pattern].
>
> The usual cost is [consequence], and it tends to show up right before [recurring event, e.g., annual planning].
>
> Is that true at [Company], or have you already solved it?
>
> [Name]

**Rule:** the pattern must be genuinely observed in your customer base or research. Never invent a statistic.

---

### T8. Event invite (in person or virtual)
**Subject:** [role] breakfast, [city], [date]

> Hi [First name],
>
> We're hosting [eight] [role]s for breakfast in [city] on [date] to compare notes on [topic]. [Host, e.g., "Jordan Lee, VP Ops at an approved customer"] is leading the conversation; we'll mostly listen.
>
> Would you like a seat?
>
> [Name]

---

### T9. Content engagement (opted-in contact)
**Subject:** the [report] finding on [topic]

> Hi [First name],
>
> Thanks for grabbing [the report]. One finding that tends to matter most for [role]s: [one specific finding].
>
> Happy to walk through how your numbers compare. Interested, or was the report enough?
>
> [Name]

**Rule:** only for contacts who gave their email for that content under a valid basis. Do not reference web browsing.

---

### T10. Referral / right-person
**Subject:** [Referrer first name] suggested I reach out

> Hi [First name],
>
> [Referrer full name] mentioned you own [area] at [Company] and suggested I get in touch.
>
> [One-line reason and insight.]
>
> Worth a short conversation?
>
> [Name]

**Rule:** use the referrer's name only if they agreed. Never invent a referral.

---

## 2. Follow-Up Library (Same Thread)

| Touch | Template |
| :--- | :--- |
| **2: new angle** | "One more thought on [topic]: the second thing that usually breaks is [consequence 2]. [One sentence on how teams handle it.] Still worth a look?" |
| **3: proof** | "[Approved customer] was in a similar spot: [one-line situation]. They [approved outcome] by [what they changed]. Happy to share how, if useful." |
| **4: give value** | "Here's the [checklist/benchmark] we share with [role]s in your spot: [link]. Useful whether or not we ever talk." |
| **5: close the loop** | "I'll stop here so I'm not cluttering your inbox. If [topic] moves up the list, I'm easy to find. Good luck with [their initiative]." |

---

## 3. Subject Line Bank

| Pattern | Good examples | Why |
| :--- | :--- | :--- |
| Their initiative | "regional build-out", "EMEA expansion", "after the Series B" | Specific to them; sounds internal |
| Topic + role | "ops + territory planning" | Clear and short |
| Question about them | "question on [project]" | Only when there is a real question |
| Referral | "[Name] suggested I reach out" | Only with permission |
| Event | "[role] breakfast, Chicago, May 14" | Concrete and scannable |

**Avoid:** fake "Re:" or "Fwd:"; ALL CAPS; exclamation marks; percentages and income claims; "quick question" (overused); clickbait unrelated to the body. A subject line that misrepresents the content is prohibited under US commercial email law (see [doc 02](./02-deliverability-authentication-and-compliance.md)).

---

## 4. Teardowns: Before and After

### Teardown A: The feature dump

**Before**
> Subject: Revolutionize your sales operations with Northwind AI!!
>
> Hi there,
>
> I hope this email finds you well! My name is Sam and I'm an Account Executive at Northwind, the leading AI-powered revenue operations platform trusted by 500+ companies. Our platform offers territory planning, quota modeling, forecasting, commission management, and AI insights, all in one place. Companies using Northwind see up to 40% productivity gains.
>
> Do you have 30 minutes this week for a demo? Here are some times: Tuesday 2pm, Wednesday 10am, Thursday 4pm.

**Problems**
- Subject is hype with punctuation that triggers spam filters and distrust.
- "Hi there" and "I hope this finds you well" signal a mass email.
- The first three sentences are about the sender.
- Five features, no situation, no insight.
- "Up to 40%" is unsourced (and "up to" claims are rarely credible).
- A 30-minute demo ask from a stranger, with three time slots.

**After**
> Subject: regional build-out
>
> Hi Priya,
>
> Noticed Fabrikam is hiring three regional sales managers in the Midwest.
>
> When a second management layer arrives, territory and quota plans usually drift within a quarter because they live in one ops person's spreadsheets.
>
> [Approved customer] moved planning out of spreadsheets before their new managers started; [approved outcome with claim_id].
>
> Is territory planning on your list for this build-out?
>
> Sam

---

### Teardown B: Creepy personalization

**Before**
> Subject: Loved your vacation photos!
>
> Hi Marcus, saw your post from Lisbon, looks amazing! Also noticed someone from Contoso was on our pricing page three times this week, so I figured you might be evaluating options...

**Problems**
- Personal social content unrelated to work.
- Reveals web tracking, which feels like surveillance and may conflict with your privacy notice.
- No useful insight.

**After**
> Subject: pricing for multi-region teams
>
> Hi Marcus,
>
> Teams at Contoso's size often ask us the same pricing question: how cost scales when a second region comes online. Here's the plain answer: [one-paragraph explanation or link to the published pricing FAQ].
>
> If a walkthrough for your setup would help, happy to do 20 minutes. If not, the page above should cover it.
>
> [Name]

The page-visit signal can still inform **which** message you send (see [PB-12](../07-agent-playbooks/12-high-intent-page-abandonment-recovery.md)); it never appears in the text.

---

### Teardown C: The guilt-trip breakup

**Before**
> Subject: Should I close your file?
>
> Hi Dana, I've reached out five times and haven't heard back. I'm guessing one of these is true: 1) you're not interested, 2) you're too busy, 3) you've been eaten by a bear. Let me know which one so I can stop bothering you!

**Problems:** passive-aggressive, presumptuous, and the "bear" joke has been sent millions of times. Generates complaints and screenshots.

**After**
> Subject: (same thread)
>
> Hi Dana, I'll stop here so I'm not cluttering your inbox. If onboarding time for new hires becomes a priority, here's the guide we share with HR leads: [link]. Good luck with the Q3 hiring push.

---

## 5. Reply Templates

| Situation | Template |
| :--- | :--- |
| **Interested** | "Great, thanks [Name]. Short answer to your question: [answer]. Easier to show you in 20 minutes: does [time] or [time] work, or grab any slot here: [link]." |
| **Not now** | "Understood, thanks for letting me know. When does [topic] usually come up for you, [quarter] planning? I'll check back then and not before." |
| **Wrong person** | "Thanks [Name], appreciate it. Who would own [topic] at [Company]? Happy to leave you out of it from here." |
| **Using a competitor** | "Makes sense, a lot of teams do. The gap we hear about most is [specific]. If that's not a problem for you, no reason to change anything." |
| **Send info** | "Here's a two-page overview focused on [their situation]: [link]. One question so I can point you to the right part: [question]?" |
| **Remove me** | "Done, sorry for the interruption, [Name]." (Suppress the same day. Do not ask why.) |

---

## 6. Template Retirement Rules

- Retire a template after a month in which its positive reply rate is clearly below the segment's average across enough sends (see [doc 07](./07-email-testing-and-measurement.md)).
- Retire any template that draws a complaint pattern, regardless of replies.
- Refresh proof points when their `claim_id` expires ([PB-15](../07-agent-playbooks/15-customer-advocacy-referral-flywheel.md)).

---

## Related

- [03. Cold Outreach Email Strategy](./03-cold-outreach-email-strategy.md) · [06. Email Copywriting Standards](./06-email-copywriting-standards.md) · [08. AI-Assisted Email & Agent Guardrails](./08-ai-assisted-email-and-agent-guardrails.md)
- [PB-63](../07-agent-playbooks/63-champion-job-change-follow.md) · [PB-64](../07-agent-playbooks/64-hiring-signal-outbound.md) · [PB-65](../07-agent-playbooks/65-funding-leadership-and-mna-triggers.md) · [PB-66](../07-agent-playbooks/66-technographic-change-trigger.md) · [PB-68](../07-agent-playbooks/68-multichannel-sequence-with-deliverability-guardrails.md)
