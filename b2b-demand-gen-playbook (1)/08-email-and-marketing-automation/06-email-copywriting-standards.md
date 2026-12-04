# Email Copywriting Standards (All Email Types)

> **Applies to:** Every email written by people or agents | **Primary Owner:** PMM / Content Lead | **Review Cadence:** Quarterly

---

## 1. The Five Tests Every Email Must Pass

| Test | Question | Fails when |
| :--- | :--- | :--- |
| **Relevance** | Would this specific reader recognize their situation in the first line? | The first line is about the sender |
| **Value** | Does the reader get something useful even if they never reply? | It only asks |
| **Clarity** | Can the reader say in one sentence what this email wants? | Two asks, jargon, or vague claims |
| **Honesty** | Is every claim true, sourced, and fairly framed? | Unsourced numbers, fake familiarity, misleading subject |
| **Ease** | Can they act in under a minute? | Long forms, many links, unclear next step |

---

## 2. Structure

```mermaid
flowchart TD
    S["Subject + preview text:\nwhat this is and why it matters"] --> O["Opening: the reader's\nsituation or question"]
    O --> B["Body: one idea,\nshort paragraphs"]
    B --> P["Proof: one specific,\napproved evidence point"]
    P --> C["One call to action"]
    C --> F["Footer: identity, address,\nopt-out (marketing and cold)"]
```

---

## 3. Subject Lines and Preview Text

- **Describe, do not trick.** The subject must match the content; deceptive subjects are illegal for commercial email in the US ([doc 02](./02-deliverability-authentication-and-compliance.md)).
- **Short:** usually 2–7 words. Front-load the important words; mobile clients cut long subjects.
- **Preview text** adds a second, different piece of information; never leave it to default to "View in browser."
- **Avoid:** ALL CAPS, multiple exclamation marks, "FREE," money amounts in subject lines of cold email, fake "Re:/Fwd:".
- **Cold email:** looks like a colleague wrote it (lowercase, specific topic). **Newsletter:** consistent, recognizable format.

---

## 4. Body Copy Rules

1. **Lead with them.** First sentence about the reader's situation, not "My name is" or "I hope this finds you well."
2. **One idea per email.** If you have three ideas, you have three emails.
3. **Short sentences and paragraphs.** One to three sentences per paragraph.
4. **Plain words.** Replace "leverage," "synergy," "best-in-class," "revolutionize," "seamless," "cutting-edge" with what you actually mean.
5. **Specific over general.** "Rebuild quotas in two days instead of two weeks" (with proof) beats "save time."
6. **Active voice, second person.** "You can see..." not "It can be seen..."
7. **No walls of features.** Choose the one capability that matters for this reader.
8. **Readable on a phone.** No wide tables or tiny text.

---

## 5. Proof and Claims

- Every number, customer name, logo, quote, or outcome carries an approved `claim_id` from the claim-evidence library ([PB-15](../07-agent-playbooks/15-customer-advocacy-referral-flywheel.md)).
- No "up to X%" claims without the conditions that make them true.
- Competitor statements must be factual, current, and approved by legal.
- If you are unsure a claim is approved, remove it.

---

## 6. Personalization Tokens and Fallbacks

| Rule | Detail |
| :--- | :--- |
| Every token has a fallback | `{{first_name}}` falls back to "Hi there" only for marketing; cold email with a missing first name is **not sent** |
| Render test before send | Preview with real records including edge cases (missing fields, long company names, special characters) |
| No raw tokens | A visible `{{company}}` or `[Company]` is a send-blocking error |
| Company name cleanup | Remove legal suffixes and odd capitalization ("Acme Holdings, LLC" → "Acme") |
| No sensitive data | Never personalize with health, family, personal social media, or exact location |

---

## 7. Design and Accessibility

- **Plain text or light HTML** for cold and sales emails; branded HTML for newsletters and announcements.
- **Alt text** on every meaningful image; emails must make sense with images off.
- **Contrast and size:** readable text size and contrast; avoid text in images.
- **Descriptive links:** "Read the territory planning guide" not "click here."
- **Plain-text version** included with HTML emails.
- **Dark mode** check for branded templates.

---

## 8. Pre-Send QA Checklist

- [ ] Passes the five tests in §1.
- [ ] Subject accurately describes the content; preview text set.
- [ ] One call to action.
- [ ] Every claim has a `claim_id`; no unsourced numbers.
- [ ] Tokens render; no visible placeholders; fallbacks tested.
- [ ] Links work and carry correct UTM tags ([Template 05](../06-templates/05-utm-and-campaign-taxonomy.md)).
- [ ] Footer has sender identity, postal address, and opt-out (marketing and cold).
- [ ] Audience filtered by suppression, stage, and country rules.
- [ ] Mobile and dark-mode preview checked (HTML emails).
- [ ] Read aloud once.

---

## 9. Maturity Levels: Basic → Advanced → Expert

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | This standard and the QA checklist applied manually to every send. | Owner for QA. | Checklist used consistently. |
| **2. Advanced** | Templates and snippets library; voice guide; render tests in the MAP; claim library linked to templates. | Template system; claim library. | Errors reaching send drop to near zero. |
| **3. Expert** | Automated pre-send checks (tokens, claims, links, compliance footer) as a gate, with the AI checker from [PB-112](../07-agent-playbooks/112-exp-ai-claim-compliance-checker.md) once it graduates. | Tooling; graduated experiment. | Top level. |

---

## Related

- [03. Cold Outreach Email Strategy](./03-cold-outreach-email-strategy.md) · [04. Cold Email Copy Library](./04-cold-email-copy-library-and-teardowns.md) · [05. Lifecycle & Nurture Programs](./05-lifecycle-and-nurture-email-programs.md) · [Foundations 03: Messaging & Positioning](../01-foundations/03-messaging-category-design.md)
