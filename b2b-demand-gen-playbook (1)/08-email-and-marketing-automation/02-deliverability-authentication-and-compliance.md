# Deliverability, Authentication & Email Compliance

> **Applies to:** Every email program (marketing, lifecycle, newsletter, cold outreach) | **Primary Owner:** RevOps / Marketing Operations | **Co-Owners:** Legal or Privacy, Head of Outbound | **Review Cadence:** Weekly (complaints, bounces, reputation) / Quarterly (rules and legal basis by country)

> **Not legal advice.** This page summarizes public rules and official guidance as of its last review so that teams and agents know what to check. Laws differ by country and change. Confirm your program with counsel, especially before emailing a new country.

---

## 1. Why This Comes First

Every email strategy in this section fails if messages land in spam or break the law. Deliverability depends on three things you control: **authentication** (proving you are who you say you are), **reputation** (recipients not marking you as spam), and **list quality** (sending to real people who expect or can reasonably accept your email).

```mermaid
flowchart LR
    A["Authentication:\nSPF, DKIM, DMARC\naligned"] --> R["Reputation:\nlow complaints,\nlow bounces"]
    L["List quality:\nverified, lawful basis,\nsuppressions applied"] --> R
    R --> I["Inbox placement"]
    C["Content:\nhonest, light,\neasy opt-out"] --> I
    I --> E["Engagement:\nreplies and clicks"]
```

---

## 2. Authentication Requirements

| Requirement | What it does | Status |
| :--- | :--- | :--- |
| **SPF** | Lists the servers allowed to send for your domain | Required by Gmail, Yahoo, and Outlook for high-volume senders |
| **DKIM** | Signs messages so receivers can verify they were not altered | Required by the same providers |
| **DMARC** | Tells receivers what to do when SPF/DKIM fail and aligns them with the visible From domain | Required for bulk senders; Outlook requires at least `p=none` with SPF or DKIM aligned (preferably both) |
| **One-click unsubscribe** (`List-Unsubscribe` + `List-Unsubscribe-Post`, RFC 8058) | Lets recipients unsubscribe from the inbox interface | Required by Gmail and Yahoo for bulk marketing mail; not required for transactional mail |
| **Unsubscribe processing** | Stop mailing people who opted out | Gmail and Yahoo: within 2 days for bulk senders. US law: within 10 business days at most |
| **Spam complaint rate** | User-reported spam ÷ delivered | Gmail and Yahoo: keep below 0.3%; aim far lower |

**Who counts as a bulk sender:** Gmail treats senders of roughly 5,000 or more messages a day to Gmail accounts as bulk senders; Outlook's high-volume requirements apply to domains sending over 5,000 emails a day. Authenticate every domain regardless of volume; the rules above are the minimum.

---

## 3. Domain and Stream Strategy

```mermaid
flowchart TD
    ROOT["Primary domain\n(company.com)\npeople's normal mail"] --> T["Transactional stream\n(e.g., mail.company.com)\nreceipts, password resets"]
    ROOT --> M["Marketing stream\n(e.g., news.company.com)\nnewsletter, nurture"]
    ROOT --> O["Outreach stream\n(separate domain or subdomain)\ncold email from named mailboxes"]
```

**Rules**
- Separate **transactional**, **marketing**, and **cold outreach** streams so a problem in one does not damage the others.
- Cold outreach domains still need full authentication, a real website or redirect that identifies your company, and honest From names. Do not use lookalike domains designed to confuse recipients.
- **Warm up** new domains and mailboxes gradually, with low volume to engaged recipients first (planning default: increase over several weeks, not days).
- Never send cold outreach from the domain that carries your transactional mail.

---

## 4. List Quality and Hygiene

| Practice | Rule (planning default) |
| :--- | :--- |
| Verification | Verify new addresses before the first send; flag catch-all and risky addresses |
| Hard bounces | Suppress immediately |
| Soft bounces | Retry a few times, then suppress |
| Unengaged marketing contacts | Re-engagement attempt after a long period of no clicks or replies (e.g., 6 months), then remove |
| Spam traps | Never buy lists; remove old, never-engaged addresses |
| Role addresses | Treat with care; follow your legal review |
| Source tracking | Record where each contact came from and the legal basis used |

---

## 5. Monitoring

- **Google Postmaster Tools** (spam rate, domain reputation, authentication) for Gmail.
- **Yahoo Sender Hub** and complaint feedback loop.
- **Microsoft SNDS/JMRP** for Outlook where applicable.
- **Seed or inbox placement tests** before major sends.
- **Weekly dashboard:** complaints, bounces, unsubscribes, reply rates by stream and domain.

**Pause rule:** if the complaint rate trends upward or bounces spike for a stream, the owner pauses that stream and diagnoses before sending more. Agents never override a pause.

---

## 6. Compliance by Region (Summary)

```mermaid
flowchart TD
    C["Recipient country?"] --> US["United States:\nopt-out model (CAN-SPAM)"]
    C --> CA["Canada:\nconsent required (CASL)"]
    C --> UK["United Kingdom:\nPECR + UK GDPR"]
    C --> EU["EU countries:\nGDPR + national rules"]
    C --> OTHER["Other:\ncheck before sending"]
    US --> USR["Honest headers and subject,\nidentify as ad, postal address,\nopt-out honored in 10 business days"]
    CA --> CAR["Express or implied consent,\nsender identification,\nunsubscribe mechanism"]
    UK --> UKR["Corporate subscribers: PECR email\nconsent rule does not apply.\nSole traders and some partnerships:\nconsent or soft opt-in. UK GDPR\nstill applies to named individuals"]
    EU --> EUR["Varies by country:\nsome require prior consent\neven for B2B. Get local advice"]
```

### 6.1 United States (CAN-SPAM)
- Applies to commercial email, **including business-to-business**, and is not limited to bulk email.
- Requirements include: accurate header information; no deceptive subject lines; identify the message as an ad; include a valid physical postal address; a clear way to opt out; honor opt-outs within 10 business days; keep the opt-out mechanism working for at least 30 days after sending; and monitor anyone sending on your behalf.
- Penalties are per email, so mistakes at scale are expensive.

### 6.2 Canada (CASL)
- Commercial electronic messages need **consent** (express or implied), **identification** of the sender, and an **unsubscribe mechanism**.
- "Conspicuous publication" implied consent is narrow: the person must have published the address themselves without a "no marketing" statement, and the message must relate to their business role. Courts have held that addresses mined from third-party directories do not qualify.
- Treat Canadian recipients as consent-first unless counsel confirms an exception applies.

### 6.3 United Kingdom (PECR + UK GDPR)
- PECR's electronic mail marketing consent rule **does not apply to corporate subscribers** (companies, LLPs, Scottish partnerships, some government bodies).
- It **does** apply to sole traders and some partnerships, which need consent or the soft opt-in.
- UK GDPR still applies when you process a named individual's personal data at work: have a lawful basis (often legitimate interests, with a documented assessment), give a privacy notice, and honor objections.

### 6.4 European Union
- GDPR applies to personal data of individuals, including work emails.
- National e-privacy rules differ; **some countries require prior consent for email marketing even to business recipients.** Get local advice per country before cold outreach.

### 6.5 Everywhere
- Honest From name and subject.
- Easy, working opt-out in every commercial email, honored quickly and across all streams.
- Suppression lists shared across tools and teams.
- No purchased or scraped lists without verified provenance and legal basis.

---

## 7. Pre-Send Gate (Used by Every Email Playbook)

- [ ] Sending domain passes SPF, DKIM, and DMARC alignment.
- [ ] Stream is healthy (no active pause; complaint and bounce rates within limits).
- [ ] Recipients filtered by country rules and suppression lists.
- [ ] Message includes sender identity, postal address, and opt-out (marketing and cold).
- [ ] One-click unsubscribe header on bulk marketing mail.
- [ ] Subject line accurately reflects content.
- [ ] Volume within the mailbox/domain plan.

---

## 8. Maturity Levels: Basic → Advanced → Expert

| Level | What you run | What it requires | Move up when |
| :--- | :--- | :--- | :--- |
| **1. Basic** | SPF/DKIM/DMARC on all domains; unsubscribe link and postal address; bounce removal; country check before sending. | DNS access; MAP or sequencer settings. | Monitoring shows healthy reputation for a quarter. |
| **2. Advanced** | Separate streams and domains; one-click unsubscribe headers; Postmaster and feedback-loop monitoring; weekly dashboard; documented legal basis per country. | Monitoring tools; privacy review. | Pause rule used and stable inbox placement. |
| **3. Expert** | Automated pre-send gate that blocks any campaign breaching thresholds; DMARC moved toward enforcement (`quarantine`/`reject`) once aligned; shared suppression across all tools; per-country rule engine. | Integration across MAP, CRM, sequencer; RevOps engineering. | Top level. |

---

## Related

- [01. Email Program Architecture](./01-email-program-architecture-and-marketing-automation.md) · [03. Cold Outreach Email Strategy](./03-cold-outreach-email-strategy.md) · [07. Email Testing & Measurement](./07-email-testing-and-measurement.md)
- [PB-69: Email Infrastructure & Deliverability Hygiene](../07-agent-playbooks/69-cold-email-infrastructure-and-deliverability.md) · [PB-68: Multichannel Sequence](../07-agent-playbooks/68-multichannel-sequence-with-deliverability-guardrails.md)

**Sources:** FTC, [CAN-SPAM Act: A Compliance Guide for Business](https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business) · Google, [Email sender guidelines](https://support.google.com/a/answer/81126) · Yahoo, [Sender best practices](https://senders.yahooinc.com/best-practices) and [FAQs](https://senders.yahooinc.com/faqs) · Microsoft, [Outlook's requirements for high-volume senders](https://techcommunity.microsoft.com/blog/outlook/strengthening-email-security-outlook-new-requirements-for-high-volume-senders/4399730) · ICO, [Business-to-business marketing](https://ico.org.uk/for-organisations/direct-marketing-and-privacy-and-electronic-communications/business-to-business-marketing/) · CRTC, [CASL FAQ](https://crtc.gc.ca/eng/com500/faq500.htm) and [Guidance on implied consent](https://crtc.gc.ca/eng/com500/guide.htm)
