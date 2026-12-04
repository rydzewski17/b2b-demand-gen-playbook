# Visual Playbook Map & Selector

> **Applies to:** All motions | **Primary Owner:** Head of Demand Gen | **Review Cadence:** Quarterly, and whenever a playbook is added or changes label

This page is the visual entry point to the 113 agent playbooks in [`07-agent-playbooks/`](07-agent-playbooks/00-agent-playbook-schema-and-lifecycle.md). Use it to see **where each play sits in the funnel**, **which play to choose**, and **how plays hand buyers to each other**. Each playbook file holds the full detail: inputs, branches, exclusions, measurement, test plan, and YAML.

**Label key**
- `[PROVEN]`: Requires live evidence per [PB-00 §2](07-agent-playbooks/00-agent-playbook-schema-and-lifecycle.md). PB-02 to PB-06 carry this label from the original repository **without** evidence in the repo; treat them as `ESTABLISHED` until your data promotes them.
- `[ESTABLISHED]`: Mechanics are documented or standard practice; thresholds are planning defaults.
- `[EXPERIMENTAL]`: A hypothesis with a bounded test, pass/fail rules, and a sandbox budget.

---

## 0. Maturity Levels: Basic → Advanced → Expert

Every playbook has an **entry level** (the lowest level where it makes sense to start) and a **Maturity Levels** section describing how to run it at Basic, Advanced, and Expert, what each level requires, and when to move up. Agents run the highest level whose requirements are fully met and never skip a level.

```mermaid
flowchart LR
    B["Level 1: Basic\nStandard tools, small team,\none or two channels,\nmanual review"]
    A["Level 2: Advanced\nCRM + server-side tracking,\ncoordinated channels,\nholdouts and controls"]
    E["Level 3: Expert\nAccount-level data, automation\nwithin caps, incrementality,\nagents at L3 autonomy"]
    B -- "Requirements met\nand results stable" --> A
    A -- "Measurement proves\nlift and data is reliable" --> E
```

| Level | Typical team and stack | Measurement | Agent autonomy |
| :--- | :--- | :--- | :--- |
| **1. Basic** | Small team; standard ad, email, and CRM tools; one or two channels | Platform reports + self-reported attribution (PB-101) | L2: agents draft, humans publish |
| **2. Advanced** | CRM integration, server-side tracking, offline conversions, coordinated channels | Holdouts, control accounts, cohort windows | L2–L3 |
| **3. Expert** | Account-level data, scoring, automation within caps, multiple teams | Incrementality tests, triangulated attribution, marginal-cost budgeting | L3, L4 only where PB-00 allows |

## 1. Where Each Playbook Sits in the Funnel

### 1a. Categories by funnel stage

```mermaid
flowchart TD
    subgraph CREATE["Demand creation"]
        C_VID["Video & Paid Social\n10 playbooks"]
        C_VOICE["Thought Leadership & Creators\n9 playbooks"]
        C_COMM["Communities & Peer\n5 playbooks"]
    end
    subgraph CONSIDER["Consideration and accounts"]
        C_CONT["Content, SEO & AI Search\n13 playbooks"]
        C_OUT["Signal-Based Outbound\n9 playbooks"]
        C_ABM["ABM & Enterprise\n13 playbooks"]
        C_EVT["Events & Field\n9 playbooks"]
    end
    subgraph CAPTURE["Capture"]
        C_SRCH["Search & Paid Capture\n7 playbooks"]
        C_PART["Partners & Ecosystem\n5 playbooks"]
    end
    subgraph CONVERT["Conversion"]
        C_PLG["Product-Led & Conversion\n8 playbooks"]
    end
    subgraph POST["Post-sale"]
        C_CUST["Customer & Expansion\n7 playbooks"]
    end
    subgraph FOUND["Foundations across stages"]
        C_MEAS["Measurement & RevOps\n9 playbooks"]
        C_AI["AI-Native Experiments\n9 playbooks"]
    end
    CREATE ~~~ CONSIDER
    CONSIDER ~~~ CAPTURE
    CAPTURE ~~~ CONVERT
    CONVERT ~~~ POST
    POST ~~~ FOUND
```

### 1b. Core playbooks PB-01 to PB-27

Read top to bottom: each panel is a funnel stage, and each box is a playbook with its evidence label. The full list of all playbooks is in the catalog (section 4).

```mermaid
flowchart TD
    subgraph CREATE["Demand Creation: out-of-market buyers"]
        PB01["PB-01 YouTube waterfall\nESTABLISHED"]
        PB04["PB-04 LinkedIn TL to ABX\nPROVEN label"]
        PB20["PB-20 LinkedIn video quartiles\nEXPERIMENTAL"]
        PB22["PB-22 Peer roundtables\nEXPERIMENTAL"]
        PB08["PB-08 AI search GEO\nEXPERIMENTAL"]
        PB25["PB-25 Content syndication\nESTABLISHED"]
        PB26["PB-26 Rented communities\nESTABLISHED"]
        PB27["PB-27 Owned community\nEXPERIMENTAL"]
    end

    subgraph CONSIDER["Consideration: evaluating, not yet raising a hand"]
        PB02["PB-02 Interactive tool\nPROVEN label"]
        PB06["PB-06 Live workshop\nPROVEN label"]
        PB16["PB-16 Exec dinner\nESTABLISHED"]
        PB19["PB-19 Direct mail surround\nESTABLISHED"]
        PB09["PB-09 Micro-vertical pods\nEXPERIMENTAL"]
        PB10["PB-10 Signal spike 72h\nEXPERIMENTAL"]
        PB23["PB-23 Tiered ABM orchestration\nESTABLISHED"]
    end

    subgraph CAPTURE["Capture: in-market, high intent"]
        PB05["PB-05 Search intent ladder\nPROVEN label"]
        PB03["PB-03 Competitor displacement\nPROVEN label"]
        PB12["PB-12 High-intent page recovery\nESTABLISHED"]
        PB21["PB-21 AI chat concierge\nEXPERIMENTAL"]
        PB18["PB-18 Partner co-sell\nESTABLISHED"]
    end

    subgraph CONVERT["Conversion: in product, in pipeline, or re-opened"]
        PB17["PB-17 Trial to PQL\nESTABLISHED"]
        PB13["PB-13 Closed-lost win-back\nESTABLISHED"]
        PB07["PB-07 Autonomous LP co-evolution\nEXPERIMENTAL"]
        PB24["PB-24 Deal acceleration\nESTABLISHED"]
    end

    subgraph POST["Post-Sale: expand and supply proof"]
        PB14["PB-14 Customer expansion\nESTABLISHED"]
        PB15["PB-15 Advocacy and referral\nESTABLISHED"]
    end

    VAL["PB-11 Holdout validation\nEXPERIMENTAL\n(tests PB-01 Stage 3-4)"]

    CREATE ~~~ CONSIDER
    CONSIDER ~~~ CAPTURE
    CAPTURE ~~~ CONVERT
    CONVERT ~~~ POST
```

**The loop back:** PB-14 and PB-15 feed approved proof and referrals into every earlier stage. The diagram shows the forward path only so it stays readable.

---

## 2. Which Playbook Should an Agent Choose?

Start at the top and answer each question with facts from the account, not assumptions. If a required fact is missing, the agent asks the human owner before choosing.

```mermaid
flowchart TD
    START["What is the constraint?"] --> Q1{"Existing in-market\ndemand not fully captured?"}
    Q1 -- "Yes" --> CAP["Capture first:\nPB-05 search ladder\nPB-03 competitor\nPB-12 page recovery"]
    Q1 -- "No" --> Q2{"Lost deals or customers\nwith untapped value?"}
    Q2 -- "Lost deals" --> WB["PB-13 win-back"]
    Q2 -- "Customers" --> EXP["PB-14 expansion\n+ PB-15 advocacy"]
    Q2 -- "Neither" --> Q3{"Product-led with\na trial or free tier?"}
    Q3 -- "Yes" --> PLG["PB-17 trial to PQL\n+ PB-02 interactive tool"]
    Q3 -- "No" --> Q4{"ACV and buyer type?"}
    Q4 -- "Enterprise, named\naccounts" --> ABM["PB-23 tiered ABM orchestrates:\nPB-04, PB-16, PB-19, PB-10\n+ PB-24 on open deals"]
    Q4 -- "Mid-market or SMB,\nshowable product" --> MID["PB-01 YouTube waterfall\nPB-06 live workshop"]
    Q4 -- "Ecosystem-dependent" --> PART["PB-18 partner co-sell"]
    Q4 -- "Buyers trust peers,\nlow organic reach" --> PEER["PB-26 rented communities\nPB-25 syndication to TAL"]
    ABM --> Q5{"Sandbox budget\nfor an experiment?"}
    MID --> Q5
    PLG --> Q5
    Q5 -- "Yes" --> EXPR["Pick ONE experiment that\ntests your biggest open question:\nPB-11, PB-20, PB-21, PB-22,\nPB-27, PB-07 to PB-10"]
    Q5 -- "No" --> RUN["Run the chosen\nestablished play only"]
```

**Escalate to a human instead of choosing** when: the account has no server-side tracking or CRM match (fix measurement first); the offer, pricing, or claims would need to change; or two plays would target the same people with conflicting messages.

---

## 3. How Playbooks Hand Buyers to Each Other

Plays are not islands. The arrows show the most common handoffs; the receiving play's exclusion rules decide who enters.

```mermaid
flowchart LR
    PB01["PB-01 YouTube"] -- "Tier A viewers search" --> PB05["PB-05 Search ladder"]
    PB01 -- "Mid-step: tool" --> PB02["PB-02 Tool"]
    PB01 -- "Mid-step: workshop" --> PB06["PB-06 Workshop"]
    PB05 -- "Pricing page abandon" --> PB12["PB-12 Page recovery"]
    PB03["PB-03 Competitor"] -- "Compare page abandon" --> PB12
    PB12 -- "Starts trial" --> PB17["PB-17 Trial to PQL"]
    PB04["PB-04 LinkedIn ABX"] -- "Tier 1 accounts" --> PB16["PB-16 Exec dinner"]
    PB04 -- "Tier 1 accounts" --> PB19["PB-19 Direct mail"]
    PB06 -- "No decision" --> PB13["PB-13 Win-back"]
    PB16 -- "Lost later" --> PB13
    PB17 -- "Becomes customer" --> PB14["PB-14 Expansion"]
    PB14 -- "Success moment" --> PB15["PB-15 Advocacy"]
    PB15 -- "Approved proof" --> PROOF["Claim-evidence library\nused by PB-01, PB-12,\nand every other play"]
    PB15 -- "Referral" --> REF["Referred hand-raiser\nrouted per SOP 05"]
    PB18["PB-18 Partner"] -- "Overlap intro" --> PB12
    PB25["PB-25 Syndication"] -- "TAL contacts score" --> PB23["PB-23 Tiered ABM"]
    PB26["PB-26 Communities"] -- "Peer-referred visits" --> PB12
    PB23 -- "MQA becomes opp" --> PB24["PB-24 Deal acceleration"]
    PB23 -- "Tier 1 engaged" --> PB16
```

**Collision rule:** When a buyer qualifies for two plays at once, the play closer to a hand-raise wins and the other suppresses itself. Customers are always excluded from acquisition plays and handled by PB-14 and PB-15.

---

## 4. Full Catalog by Category

**113 playbooks:** 86 Established, 22 Experimental, 5 with the original PROVEN label (pending evidence).

### 4a. Where to start: entry level by category

| Category | Basic | Advanced | Expert |
| :--- | :--- | :--- | :--- |
| Video & Paid Social | PB-33, PB-34, PB-36, PB-40, PB-41 | PB-01, PB-20, PB-31, PB-35, PB-37 | — |
| Search & Paid Capture | PB-05, PB-12, PB-28, PB-29 | PB-03, PB-30, PB-32 | — |
| Content, SEO & AI Search | PB-42, PB-46, PB-47, PB-49, PB-50 | PB-02, PB-25, PB-43, PB-44, PB-48, PB-51 | PB-45, PB-53 |
| Thought Leadership & Creators | PB-113, PB-54, PB-55, PB-57, PB-59 | PB-56, PB-60, PB-61 | PB-62 |
| Signal-Based Outbound | PB-63, PB-64, PB-65, PB-68, PB-69 | PB-66, PB-67, PB-71 | PB-10 |
| ABM & Enterprise | — | PB-04, PB-19, PB-23, PB-24, PB-39, PB-58, PB-73, PB-74, PB-76 | PB-09, PB-38, PB-75, PB-77 |
| Events & Field | PB-06, PB-72, PB-78, PB-79 | PB-16, PB-80, PB-82, PB-83 | PB-81 |
| Product-Led & Conversion | PB-17, PB-87 | PB-84, PB-85, PB-86, PB-88, PB-89 | PB-90 |
| Partners & Ecosystem | PB-94 | PB-18, PB-91, PB-93 | PB-92 |
| Customer & Expansion | PB-13, PB-15, PB-98 | PB-14, PB-96, PB-97 | PB-95 |
| Communities & Peer | PB-26 | PB-22, PB-99 | PB-100, PB-27 |
| Measurement & RevOps | PB-101, PB-107, PB-108 | PB-102, PB-103, PB-104 | PB-105, PB-106, PB-11 |
| AI-Native Experiments | — | PB-08, PB-109, PB-112, PB-21, PB-70 | PB-07, PB-110, PB-111, PB-52 |

### Video & Paid Social (10)

| ID | Playbook | Label | Entry level | Funnel stage | What it does |
| :---: | :--- | :---: | :---: | :--- | :--- |
| [PB-01](07-agent-playbooks/01-youtube-video-waterfall-to-handraiser.md) | YouTube Video Waterfall → 50% Viewer Segmentation → Multi-Channel Hand-Raiser Engine | ESTABLISHED | Advanced | Creation → capture | Video 1 → Video 2 → 50% Tier A gate → multichannel mid-step → hand-raiser sprint, with branches for every viewer state. |
| [PB-20](07-agent-playbooks/20-exp-linkedin-video-quartile-waterfall.md) | LinkedIn Native Video Quartile Waterfall → Lead Gen Form Hand-Raiser | EXPERIMENTAL | Advanced | Creation → capture | LinkedIn video waterfall on 50%/75% quartile audiences, tested against the current LinkedIn play. |
| [PB-31](07-agent-playbooks/31-google-demand-gen-campaigns-with-customer-match-seeds.md) | Google Demand Gen Campaigns Seeded with Customer Match & Qualified Converters | ESTABLISHED | Advanced | Creation | Use Google Demand Gen (YouTube, Discover, Gmail) with first-party seed lists of best customers and SQOs to find similar buyers, gated by qualified-value bidding. |
| [PB-33](07-agent-playbooks/33-cross-channel-retargeting-recency-ladder.md) | Cross-Channel Retargeting Recency Ladder (0–7 / 8–30 / 31–90 Days) | ESTABLISHED | Basic | Consideration → capture | Retarget site visitors by recency and intent with different messages and caps per window, so recent high-intent visitors see offers and older visitors see proof. |
| [PB-34](07-agent-playbooks/34-linkedin-document-ads-preview-gated.md) | LinkedIn Document Ads with Preview-Gated Lead Gen | ESTABLISHED | Basic | Creation → consideration | Let buyers read a useful preview in the feed, gate the rest with a Lead Gen Form, and retarget readers who did not unlock. |
| [PB-35](07-agent-playbooks/35-linkedin-conversation-ads-to-warm-audiences.md) | LinkedIn Message & Conversation Ads to Warm Audiences Only | ESTABLISHED | Advanced | Consideration → hand-raiser | Send sponsored messages only to people who already engaged (event registrants, document readers, video viewers) with choose-your-path options, never to cold lists. |
| [PB-36](07-agent-playbooks/36-meta-and-instagram-b2b-retargeting-for-smb.md) | Meta & Instagram Retargeting for SMB and Owner-Operator Buyers | ESTABLISHED | Basic | Consideration → capture | Use Meta mainly for retargeting and lookalikes of qualified customers when buyers are owner-operators or small teams who live on Facebook and Instagram. |
| [PB-37](07-agent-playbooks/37-exp-reddit-ads-for-technical-buyers.md) | Reddit Ads + Community Listening for Technical Buyers | EXPERIMENTAL | Advanced | Creation | Test whether Reddit's community and keyword targeting reaches technical evaluators more cheaply than LinkedIn, with community-native creative. |
| [PB-40](07-agent-playbooks/40-podcast-host-read-ads-with-vanity-url.md) | Podcast Host-Read Ads with Vanity URLs & Self-Reported Attribution | ESTABLISHED | Basic | Creation | Buy host-read spots on niche B2B podcasts the ICP trusts, with a dedicated offer page and SRA to measure what tracking cannot. |
| [PB-41](07-agent-playbooks/41-newsletter-sponsorship-to-owned-list.md) | Niche Newsletter Sponsorship → Owned-List Capture | ESTABLISHED | Basic | Creation | Sponsor niche newsletters the ICP reads, offer something worth subscribing to, and convert rented attention into your owned list. |

### Search & Paid Capture (7)

| ID | Playbook | Label | Entry level | Funnel stage | What it does |
| :---: | :--- | :---: | :---: | :--- | :--- |
| [PB-03](07-agent-playbooks/03-competitor-displacement-surround-sound.md) | Competitor Displacement Surround-Sound Funnel | PROVEN label | Advanced | Capture | Competitor search, review, and technographic capture → switch-proof surround sound → migration assessment. |
| [PB-05](07-agent-playbooks/05-google-search-intent-ladder-and-rlsa-loop.md) | Google Search Intent Ladder → Engaged-Scroll Segmentation → RLSA & Multi-Channel Closure | PROVEN label | Basic | Capture | Tiered exact/phrase search → engaged-scroll gate → RLSA and proof retargeting → value-weighted conversions. |
| [PB-12](07-agent-playbooks/12-high-intent-page-abandonment-recovery.md) | High-Intent Page Abandonment → Objection-Matched Recovery Waterfall | ESTABLISHED | Basic | Capture | Pricing/demo/compare abandoners split by identity and answered with objection-matched assets. |
| [PB-28](07-agent-playbooks/28-branded-search-defense-and-competitor-conquest.md) | Branded Search Defense & Competitor Conquest Policy | ESTABLISHED | Basic | Capture | Decide brand and competitor bidding from data: protect brand terms where rivals bid, test brand pause where they do not, and run competitor terms only with an honest comparison page. |
| [PB-29](07-agent-playbooks/29-microsoft-ads-linkedin-profile-targeting-search.md) | Microsoft Ads Search with LinkedIn Profile Targeting | ESTABLISHED | Basic | Capture | Layer LinkedIn company, industry, and job-function data onto Microsoft Ads search to bid up for ICP searchers on proven keywords. |
| [PB-30](07-agent-playbooks/30-performance-max-for-b2b-with-qualified-values.md) | Performance Max for B2B Trained on Qualified-Lead Values | ESTABLISHED | Advanced | Capture and creation | Run Google Performance Max only when it learns from CRM-qualified outcomes with values, behind brand and placement guardrails. |
| [PB-32](07-agent-playbooks/32-review-site-category-capture-and-intent-retargeting.md) | Review-Site Category Capture & Buyer-Intent Retargeting | ESTABLISHED | Advanced | Capture / late consideration | Win the review-site category page with verified reviews and a complete profile, then use the site's buyer-intent data (where licensed) for account-level follow-up. |

### Content, SEO & AI Search (13)

| ID | Playbook | Label | Entry level | Funnel stage | What it does |
| :---: | :--- | :---: | :---: | :--- | :--- |
| [PB-02](07-agent-playbooks/02-interactive-tool-magnet-to-retargeting-blitz.md) | Interactive Tool / Grader Magnet → Score-Segmented Retargeting & Email Blitz | PROVEN label | Advanced | Consideration | Ungated diagnostic tool → score bands → gap-matched email and retargeting → pre-filled demo. |
| [PB-25](07-agent-playbooks/25-quality-gated-content-syndication.md) | Quality-Gated Content Syndication → Separate Nurture Lane → Hand-Raiser | ESTABLISHED | Advanced | Creation | Validated syndication leads in a separate nurture lane, routed only on their own later intent. |
| [PB-42](07-agent-playbooks/42-bofu-pain-point-seo-pages.md) | Bottom-of-Funnel Pain-Point SEO (Jobs-to-Be-Done Pages) | ESTABLISHED | Basic | Capture | Publish pages that answer the specific problems buyers search when they are close to choosing a solution, each with a direct next step. |
| [PB-43](07-agent-playbooks/43-programmatic-seo-integrations-and-use-cases.md) | Programmatic SEO for Integrations & Use Cases (With a Quality Gate) | ESTABLISHED | Advanced | Capture | Generate templated pages for real integration and use-case combinations only where each page carries unique, useful data, avoiding scaled-content abuse. |
| [PB-44](07-agent-playbooks/44-original-research-report-tentpole.md) | Original Research Report as a 6-Month Content Tentpole | ESTABLISHED | Advanced | Creation | Run a credible survey or data study once, then turn it into months of content, PR, sales assets, and events. |
| [PB-45](07-agent-playbooks/45-exp-live-benchmark-data-product.md) | Live Benchmark Data Product from Anonymized Customer Data | EXPERIMENTAL | Expert | Creation → consideration | Publish a continuously updated benchmark built from anonymized, aggregated product data, letting buyers compare themselves and request a personal readout. |
| [PB-46](07-agent-playbooks/46-template-and-resource-library-engine.md) | Template & Resource Library Engine | ESTABLISHED | Basic | Creation → capture | Publish genuinely useful templates (checklists, calculators, plans) that solve a job today, with a natural path to the product that automates it. |
| [PB-47](07-agent-playbooks/47-youtube-search-channel-how-to-videos.md) | YouTube Search Channel: How-To Videos That Rank | ESTABLISHED | Basic | Creation → capture | Build an organic YouTube library answering practical how-to questions in your category, feeding PB-01 audiences and branded search. |
| [PB-48](07-agent-playbooks/48-developer-docs-as-acquisition.md) | Developer Documentation as an Acquisition Channel | ESTABLISHED | Advanced | Capture → activation | Treat public docs, API references, and quickstarts as search-ranking, trust-building pages with a path to a free tier or sandbox. |
| [PB-49](07-agent-playbooks/49-interactive-demo-gallery.md) | Interactive Demo Gallery (Self-Serve Product Tours) | ESTABLISHED | Basic | Consideration | Publish a gallery of short, ungated product tours by use case and role, so buyers can see the product before talking to sales. |
| [PB-50](07-agent-playbooks/50-content-upgrade-ungated-article-gated-template.md) | Content Upgrade: Ungated Article, Optional Gated Add-On | ESTABLISHED | Basic | Creation → consideration | Keep the main content fully open and offer a specific add-on (template, checklist, calculator) for an email, capturing intent without blocking reach. |
| [PB-51](07-agent-playbooks/51-exp-ai-answer-share-of-voice-and-gap-closing.md) | AI Answer Share-of-Voice Monitoring & Content Gap Closing | EXPERIMENTAL | Advanced | Creation → consideration | Track how AI assistants describe and recommend your category for a fixed prompt set, then close gaps with citable content and third-party presence. |
| [PB-53](07-agent-playbooks/53-category-point-of-view-launch.md) | Category Point-of-View Launch (Name the Problem) | ESTABLISHED | Expert | Creation | Publish a clear, opinionated point of view that names a problem buyers feel, then run it across every channel for two quarters. |

### Thought Leadership & Creators (9)

| ID | Playbook | Label | Entry level | Funnel stage | What it does |
| :---: | :--- | :---: | :---: | :--- | :--- |
| [PB-113](07-agent-playbooks/113-exp-build-in-public-founder-narrative.md) | Build-in-Public Founder Narrative | EXPERIMENTAL | Basic | Creation | Share real metrics, decisions, and lessons openly as you build, and test whether transparency creates more qualified demand than standard founder content. |
| [PB-54](07-agent-playbooks/54-founder-and-executive-linkedin-content-system.md) | Founder & Executive LinkedIn Content System | ESTABLISHED | Basic | Creation | A repeatable system for executives to publish specific, experience-based posts weekly, with ghostwriting support and amplification into paid. |
| [PB-55](07-agent-playbooks/55-employee-advocacy-program.md) | Employee Advocacy Program (Experts, Not Megaphones) | ESTABLISHED | Basic | Creation | Equip subject-matter experts and customer-facing staff to share their own expertise, with optional suggested content, never forced reposts. |
| [PB-56](07-agent-playbooks/56-exp-b2b-creator-partnerships.md) | B2B Creator Partnerships (LinkedIn, YouTube, Newsletter Creators) | EXPERIMENTAL | Advanced | Creation | Pay independent creators trusted by the ICP for disclosed, creator-voiced content and test whether it beats equivalent paid media on SQOs. |
| [PB-57](07-agent-playbooks/57-podcast-guest-tour.md) | Podcast Guest Tour | ESTABLISHED | Basic | Creation | Place executives and experts as guests on niche shows the ICP listens to, with a consistent story and a show-specific resource. |
| [PB-59](07-agent-playbooks/59-short-form-clip-engine.md) | Short-Form Clip Engine: Repurpose Long-Form Into Shorts | ESTABLISHED | Basic | Creation | Turn every webinar, podcast, and talk into short vertical clips for LinkedIn, YouTube Shorts, and paid tests. |
| [PB-60](07-agent-playbooks/60-owned-newsletter-as-media-asset.md) | Owned Newsletter as a Media Asset | ESTABLISHED | Advanced | Creation → nurture | Run a newsletter the ICP would pay attention to even if you sold nothing, and use it as the core of nurture and creation. |
| [PB-61](07-agent-playbooks/61-data-led-pr-and-earned-media.md) | Data-Led PR & Earned Media | ESTABLISHED | Advanced | Creation | Pitch journalists and newsletters with original data and a clear story, earning coverage and links that support search and AI-answer visibility. |
| [PB-62](07-agent-playbooks/62-analyst-relations-to-shortlist.md) | Analyst Relations → Shortlist Inclusion | ESTABLISHED | Expert | Consideration | Brief the industry analysts enterprise buyers consult, so you appear on shortlists and are described accurately. |

### Signal-Based Outbound (9)

| ID | Playbook | Label | Entry level | Funnel stage | What it does |
| :---: | :--- | :---: | :---: | :--- | :--- |
| [PB-10](07-agent-playbooks/10-exp-dark-funnel-trigger-to-instant-surround-sound.md) | Real-Time Buying-Signal Spike -> 72-Hour Multi-Channel Surround-Sound Blitz | EXPERIMENTAL | Expert | Consideration | Composite buying-signal spike → 72-hour multichannel air cover → Day-3 outreach, with holdout. |
| [PB-63](07-agent-playbooks/63-champion-job-change-follow.md) | Champion Job-Change Follow (Former Users & Buyers) | ESTABLISHED | Basic | Creation | When a former champion or power user joins a new ICP company, reach out personally with congratulations first and a relevant offer later. |
| [PB-64](07-agent-playbooks/64-hiring-signal-outbound.md) | Hiring-Signal Outbound | ESTABLISHED | Basic | Creation | Use job postings that reveal a relevant initiative (new team, tool mentioned, role you serve) as the reason for timely, specific outreach. |
| [PB-65](07-agent-playbooks/65-funding-leadership-and-mna-triggers.md) | Funding, Leadership Change & M&A Triggers | ESTABLISHED | Basic | Creation | Respond to funding rounds, new leaders in your buyer role, and mergers with timed, relevant outreach and account air cover. |
| [PB-66](07-agent-playbooks/66-technographic-change-trigger.md) | Technographic Change Trigger (Tool Added, Removed, or Renewing) | ESTABLISHED | Advanced | Creation → capture | Act when an account adopts a complementary tool, drops a competitor, or approaches a competitor's renewal. |
| [PB-67](07-agent-playbooks/67-third-party-intent-surge-with-validation.md) | Third-Party Intent Surge with Validation & Holdout | ESTABLISHED | Advanced | Creation → consideration | Use third-party intent surges only after validating them against first-party signals, and measure with a held-out set of surging accounts. |
| [PB-68](07-agent-playbooks/68-multichannel-sequence-with-deliverability-guardrails.md) | Multichannel Sequence (Email + LinkedIn + Phone) with Deliverability Guardrails | ESTABLISHED | Basic | Creation → hand-raiser | A short, relevant multichannel sequence for signal-qualified accounts, run within sender rules and consent requirements. |
| [PB-69](07-agent-playbooks/69-cold-email-infrastructure-and-deliverability.md) | Email Infrastructure & Deliverability Hygiene | ESTABLISHED | Basic | Operations (supports all email plays) | Set up and monitor authentication, unsubscribe handling, complaint rates, and list hygiene so outreach and nurture reach inboxes. |
| [PB-71](07-agent-playbooks/71-personalized-video-prospecting.md) | Personalized Video Prospecting (Recorded by a Real Person) | ESTABLISHED | Advanced | Creation → hand-raiser | Send short recorded videos that walk through something specific to the account (their site, a benchmark), used for high-value accounts only. |

### ABM & Enterprise (13)

| ID | Playbook | Label | Entry level | Funnel stage | What it does |
| :---: | :--- | :---: | :---: | :--- | :--- |
| [PB-04](07-agent-playbooks/04-linkedin-thought-leader-to-search-and-abx-harvest.md) | LinkedIn Thought Leader Waterfall → Buying-Committee Saturation → Hand-Raiser Harvest | PROVEN label | Advanced | Creation → consideration | Executive Thought Leader Ads → account engagement gate → buying-committee ads → ABX hand-raiser. |
| [PB-09](07-agent-playbooks/09-exp-micro-vertical-programmatic-abx-pods.md) | AI-Generated Micro-Vertical Programmatic Funnels (1:Few at 1:Many Scale) | EXPERIMENTAL | Expert | Consideration | Evidence-gated micro-vertical pods of 150–500 accounts with 30-day sprints and pruning. |
| [PB-19](07-agent-playbooks/19-tier1-direct-mail-and-digital-surround.md) | Tier 1 Direct Mail + Digital Surround (Offer-Led, Not Swag-Led) | ESTABLISHED | Advanced | Consideration | Offer-led direct mail to Tier 1 with recipient-confirmed addresses, ads, and SDR follow-up. |
| [PB-23](07-agent-playbooks/23-tiered-abm-orchestration-1to1-1tofew-1tomany.md) | Tiered ABM Orchestration (1:1 / 1:Few / 1:Many) → Account-Stage Progression | ESTABLISHED | Advanced | Whole funnel (account) | Shared TAL → tiers → account score and stage → tier-by-stage play matrix → weekly pod decisions. |
| [PB-24](07-agent-playbooks/24-in-pipeline-deal-acceleration-and-multithreading.md) | In-Pipeline Deal Acceleration & Buying-Committee Multithreading | ESTABLISHED | Advanced | Open pipeline | Diagnose the gap blocking an open deal and supply the AE-approved asset or air cover. |
| [PB-38](07-agent-playbooks/38-exp-connected-tv-for-b2b-abm.md) | Connected TV for B2B Account-Based Awareness | EXPERIMENTAL | Expert | Creation | Test household/IP-level CTV ads to target-account employees as an awareness layer, measured by account engagement lift against control accounts. |
| [PB-39](07-agent-playbooks/39-programmatic-account-based-display.md) | Programmatic Account-Based Display (ABM DSP) with Control Accounts | ESTABLISHED | Advanced | Creation → consideration | Serve display and native ads to target accounts through an ABM ad platform, judged on account engagement and opportunity lift against held-out accounts. |
| [PB-58](07-agent-playbooks/58-prospect-as-guest-abm-podcast.md) | Prospect-as-Guest Podcast (ABM Media Play) | ESTABLISHED | Advanced | Creation → relationship | Run your own interview show and invite target-account leaders as guests to share expertise, building relationships without a pitch. |
| [PB-73](07-agent-playbooks/73-buying-committee-mapping-and-role-content-kit.md) | Buying-Committee Mapping & Role-Based Content Kit | ESTABLISHED | Advanced | Consideration → opportunity | Map each target account's buying committee and give every role a short asset answering its specific question, delivered by the right person. |
| [PB-74](07-agent-playbooks/74-account-specific-microsite-hub.md) | Account-Specific Microsite / Personalized Content Hub | ESTABLISHED | Advanced | Consideration → opportunity | Build a private or personalized page per Tier 1 account with relevant proof, assets, and next steps that the champion can share internally. |
| [PB-75](07-agent-playbooks/75-executive-sponsor-program.md) | Executive Sponsor Program (Exec-to-Exec) | ESTABLISHED | Expert | Opportunity → expansion | Assign senior executives to Tier 1 accounts and deals for peer relationships, used sparingly at key moments. |
| [PB-76](07-agent-playbooks/76-mutual-action-plan-and-digital-sales-room.md) | Mutual Action Plan & Digital Sales Room | ESTABLISHED | Advanced | Opportunity | Agree a shared plan with the buyer (steps, owners, dates) in a shared space with all assets, reducing slippage in complex deals. |
| [PB-77](07-agent-playbooks/77-insight-led-strategic-account-pov.md) | Insight-Led Strategic Account Point of View | ESTABLISHED | Expert | Creation (Tier 1) | Research one Tier 1 account deeply and present a specific point of view on its situation, opening an executive conversation. |

### Events & Field (9)

| ID | Playbook | Label | Entry level | Funnel stage | What it does |
| :---: | :--- | :---: | :---: | :--- | :--- |
| [PB-06](07-agent-playbooks/06-webinar-and-live-workshop-conversion-waterfall.md) | Live Teardown Workshop → 4-Cohort Attendance Waterfall → Hand-Raiser Conversion | PROVEN label | Basic | Consideration | Live teardown workshop → four attendance cohorts → cohort-specific follow-up and 1:1 teardown. |
| [PB-16](07-agent-playbooks/16-executive-dinner-and-field-event-waterfall.md) | Executive Dinner & Field Event → 5-Cohort Attendance Waterfall | ESTABLISHED | Advanced | Consideration | Vendor-light executive dinners with five attendance cohorts and specific follow-up. |
| [PB-72](07-agent-playbooks/72-third-party-event-attendee-outbound.md) | Third-Party Conference Pre/Post Outreach (Attendee & Speaker Signals) | ESTABLISHED | Basic | Creation → hand-raiser | Use public speaker lists and lawful attendee signals around industry conferences to book meetings before and follow up after. |
| [PB-78](07-agent-playbooks/78-trade-show-booth-waterfall.md) | Trade Show Booth Waterfall (Pre / At / Post) | ESTABLISHED | Basic | Creation → hand-raiser | Treat a booth as a 6-week campaign: pre-booked meetings, a reason to stop by, qualified scans, and fast tiered follow-up. |
| [PB-79](07-agent-playbooks/79-conference-side-event.md) | Conference Side Event (Breakfast, Happy Hour, Roundtable) | ESTABLISHED | Basic | Creation | Host a small event next to a major conference where your ICP already is, without paying for a booth. |
| [PB-80](07-agent-playbooks/80-hosted-virtual-summit.md) | Hosted Virtual Summit (Multi-Speaker, Category-Level) | ESTABLISHED | Advanced | Creation | Host a half-day or full-day virtual event with outside speakers, building a category audience and content library. |
| [PB-81](07-agent-playbooks/81-customer-conference-user-summit.md) | Customer Conference / User Summit (Customers + Prospects) | ESTABLISHED | Expert | Expansion + creation | A flagship in-person event where customers teach, prospects meet peers, and expansion and advocacy accelerate. |
| [PB-82](07-agent-playbooks/82-hands-on-workshop-bootcamp.md) | Hands-On Workshop / Bootcamp | ESTABLISHED | Advanced | Consideration → activation | Teach a practical skill in a live, hands-on session (often with a free tier or sandbox), producing activated users and warm accounts. |
| [PB-83](07-agent-playbooks/83-launch-week-campaign.md) | Launch Week (Daily Releases + Coordinated Distribution) | ESTABLISHED | Advanced | Creation + expansion | Bundle several releases into a week of daily announcements with coordinated content, community, and sales enablement. |

### Product-Led & Conversion (8)

| ID | Playbook | Label | Entry level | Funnel stage | What it does |
| :---: | :--- | :---: | :---: | :--- | :--- |
| [PB-17](07-agent-playbooks/17-free-trial-activation-to-pql-handraiser.md) | Free Trial / Freemium Activation → PQL Hand-Raiser | ESTABLISHED | Basic | Conversion | Data-chosen activation milestone → PQL definition → in-app expert offer and sales-assist. |
| [PB-84](07-agent-playbooks/84-reverse-trial.md) | Reverse Trial (Full Features, Then Downgrade to Free) | ESTABLISHED | Advanced | Conversion | Give new signups the paid tier for a limited period, then downgrade to free, so users experience premium value before deciding. |
| [PB-85](07-agent-playbooks/85-invite-and-collaboration-viral-loop.md) | Invite & Collaboration Viral Loop | ESTABLISHED | Advanced | Activation → expansion | Design the product so sharing and inviting colleagues is part of getting value, turning users into acquisition. |
| [PB-86](07-agent-playbooks/86-self-serve-pricing-and-quote-builder.md) | Self-Serve Pricing Page & Quote Builder | ESTABLISHED | Advanced | Capture → conversion | Let buyers configure and see a price (or a price range) without a call, with an easy path to talk to sales for complex needs. |
| [PB-87](07-agent-playbooks/87-demo-request-form-and-instant-scheduler.md) | Demo Request Form + Instant Scheduler | ESTABLISHED | Basic | Conversion | Shorten the demo form, qualify with enrichment instead of fields, and let qualified buyers book a time instantly. |
| [PB-88](07-agent-playbooks/88-sandbox-test-drive-environment.md) | Sandbox / Test-Drive Environment with Sample Data | ESTABLISHED | Advanced | Consideration → conversion | Give evaluators a pre-loaded environment to try real workflows without setup, with a path to a guided session. |
| [PB-89](07-agent-playbooks/89-upgrade-moment-paywall-experiments.md) | Upgrade-Moment (Paywall) Experiments | ESTABLISHED | Advanced | Conversion | Test where, when, and how upgrade prompts appear at real limit moments, measuring upgrades and retention together. |
| [PB-90](07-agent-playbooks/90-template-marketplace-ugc-loop.md) | Template Marketplace & User-Generated Content Loop | ESTABLISHED | Expert | Creation → activation | Let users publish templates or workflows built in your product; each public template ranks in search and brings new users who copy it. |

### Partners & Ecosystem (5)

| ID | Playbook | Label | Entry level | Funnel stage | What it does |
| :---: | :--- | :---: | :---: | :--- | :--- |
| [PB-18](07-agent-playbooks/18-integration-partner-and-marketplace-co-marketing.md) | Integration Partner & Marketplace Co-Marketing → Overlap-Account Co-Sell | ESTABLISHED | Advanced | Capture | Joint use-case content, account mapping, and reciprocal co-sell intros with integration partners. |
| [PB-91](07-agent-playbooks/91-agency-and-consultant-referral-partners.md) | Agency & Consultant Referral Partner Program | ESTABLISHED | Advanced | Creation → capture | Recruit agencies and consultants who advise your buyers, enable them, and reward referrals within clear rules. |
| [PB-92](07-agent-playbooks/92-cloud-marketplace-listing-and-co-sell.md) | Cloud Marketplace Listing & Co-Sell | ESTABLISHED | Expert | Capture → conversion | List on major cloud marketplaces so buyers can purchase through existing cloud agreements, and co-sell with cloud provider teams where eligible. |
| [PB-93](07-agent-playbooks/93-b2b-affiliate-program.md) | B2B Affiliate Program | ESTABLISHED | Advanced | Creation → capture | Pay content creators and publishers per qualified signup or paid customer, with fraud controls and clear disclosure. |
| [PB-94](07-agent-playbooks/94-complementary-vendor-content-swap.md) | Complementary Vendor Content Swap & Co-Hosted Webinar | ESTABLISHED | Basic | Creation | Partner with a non-competing vendor who sells to the same ICP for a co-hosted webinar or content swap, sharing audiences fairly. |

### Customer & Expansion (7)

| ID | Playbook | Label | Entry level | Funnel stage | What it does |
| :---: | :--- | :---: | :---: | :--- | :--- |
| [PB-13](07-agent-playbooks/13-closed-lost-and-stalled-opportunity-reengagement.md) | Closed-Lost & Stalled-Opportunity Re-Engagement by Loss Reason | ESTABLISHED | Basic | Re-capture | Closed-lost and stalled deals segmented by loss reason and re-opened when the reason goes away. |
| [PB-14](07-agent-playbooks/14-customer-expansion-and-cross-sell-waterfall.md) | Customer Expansion & Cross-Sell Waterfall (Health-Gated) | ESTABLISHED | Advanced | Expansion | Health gate first; adoption or signal-matched expansion offers coordinated with customer success. |
| [PB-15](07-agent-playbooks/15-customer-advocacy-referral-flywheel.md) | Customer Advocacy → Referral & Peer-Proof Flywheel | ESTABLISHED | Basic | Proof supply | Six-rung advocacy ladder supplying approved proof to every playbook and capturing referrals. |
| [PB-95](07-agent-playbooks/95-customer-advisory-board.md) | Customer Advisory Board (CAB) | ESTABLISHED | Expert | Expansion + proof | A small group of strategic customers who advise on roadmap and market direction, strengthening retention, references, and positioning. |
| [PB-96](07-agent-playbooks/96-customer-education-academy-and-certification.md) | Customer Education Academy & Certification | ESTABLISHED | Advanced | Adoption → expansion → creation | Teach users the job (not just the product) through courses and certificates, raising adoption, expansion, and career-driven advocacy. |
| [PB-97](07-agent-playbooks/97-renewal-risk-save-play.md) | Renewal-Risk Save Play (Marketing-Assisted) | ESTABLISHED | Advanced | Retention | When health signals show renewal risk, support CS with value reviews, education, and executive outreach, never discounts by default. |
| [PB-98](07-agent-playbooks/98-win-loss-interview-program.md) | Win-Loss Interview Program → Messaging & Playbook Loop | ESTABLISHED | Basic | Measurement + messaging | Interview recent buyers who chose you and who did not, and feed findings into messaging, assets, and playbook selection. |

### Communities & Peer (5)

| ID | Playbook | Label | Entry level | Funnel stage | What it does |
| :---: | :--- | :---: | :---: | :--- | :--- |
| [PB-100](07-agent-playbooks/100-open-source-and-free-tool-community-growth.md) | Open-Source or Free-Tool Community-Led Growth | ESTABLISHED | Expert | Creation → expansion | Grow adoption through an open-source project or free tool with an active community, converting organizations that need enterprise features. |
| [PB-22](07-agent-playbooks/22-exp-private-peer-roundtable-series.md) | Private Peer Roundtable Series → Account-Level Hand-Raiser | EXPERIMENTAL | Advanced | Creation | Moderated, vendor-light peer roundtables tested against control accounts. |
| [PB-26](07-agent-playbooks/26-rented-community-expert-participation.md) | Rented Community Expert Participation → Self-Reported Demand | ESTABLISHED | Basic | Creation | Named experts answer in existing communities with disclosure; agents research but never post. |
| [PB-27](07-agent-playbooks/27-exp-owned-community-to-account-signal-pipeline.md) | Owned Community → Consented Account Signals → Member-Initiated Hand-Raiser | EXPERIMENTAL | Expert | Creation → expansion | Tests whether opted-in community activity predicts pipeline without hurting member trust. |
| [PB-99](07-agent-playbooks/99-shared-slack-channels-for-late-stage-deals.md) | Shared Messaging Channels for Late-Stage Deals & Onboarding | ESTABLISHED | Advanced | Opportunity → onboarding | Open shared channels (e.g., Slack Connect) with buyers in late-stage deals and new customers for fast answers and visible responsiveness. |

### Measurement & RevOps (9)

| ID | Playbook | Label | Entry level | Funnel stage | What it does |
| :---: | :--- | :---: | :---: | :--- | :--- |
| [PB-101](07-agent-playbooks/101-self-reported-attribution-rollout.md) | Self-Reported Attribution (SRA) Rollout & Coding | ESTABLISHED | Basic | Measurement | Add an open-text 'How did you hear about us?' field to hand-raiser forms, code responses monthly, and use them alongside software attribution. |
| [PB-102](07-agent-playbooks/102-paid-social-geo-holdout-lift-test.md) | Paid Social Geo-Holdout Lift Test | ESTABLISHED | Advanced | Measurement | Turn a paid channel off in matched regions to measure its incremental pipeline, instead of trusting platform attribution. |
| [PB-103](07-agent-playbooks/103-branded-search-pause-and-lift-test.md) | Branded Search Pause Test & Brand-Lift Tracking | ESTABLISHED | Advanced | Measurement | Measure what branded search ads add over organic results, and track branded search volume as a health metric for creation channels. |
| [PB-104](07-agent-playbooks/104-lead-to-account-scoring-migration.md) | Lead Scoring → Account Scoring Migration | ESTABLISHED | Advanced | RevOps | Move from individual lead scores to account-level engagement and fit scores, validated against past opportunities. |
| [PB-105](07-agent-playbooks/105-monthly-marginal-cpa-budget-reallocation.md) | Monthly Marginal-CPA Budget Reallocation Loop | ESTABLISHED | Expert | RevOps / planning | Move budget each month toward the playbooks whose next dollar buys the most qualified pipeline, using triangulated measurement. |
| [PB-106](07-agent-playbooks/106-exp-lightweight-mmm.md) | Lightweight Marketing Mix Model for B2B | EXPERIMENTAL | Expert | Measurement | Build a simple, regularly updated mix model calibrated with incrementality tests, and test whether it improves budget decisions. |
| [PB-107](07-agent-playbooks/107-waterfall-enrichment-and-crm-data-hygiene.md) | Waterfall Enrichment & CRM Data Hygiene | ESTABLISHED | Basic | RevOps | Keep account and contact data accurate with multi-source enrichment, deduplication, and decay checks, because every playbook depends on it. |
| [PB-108](07-agent-playbooks/108-creative-fatigue-monitoring-loop.md) | Creative Fatigue Monitoring & Refresh Loop | ESTABLISHED | Basic | Operations (all paid playbooks) | Watch frequency, engagement decay, and cost trends per creative, and refresh before performance drops, using a library of tested hooks. |
| [PB-11](07-agent-playbooks/11-exp-youtube-50pct-viewer-holdout-validation.md) | YouTube 50% Viewer Holdout Validation | EXPERIMENTAL | Expert | Measurement | Randomized holdout inside the YouTube 50%-viewer pool to validate PB-01's expensive stages. |

### AI-Native Experiments (9)

| ID | Playbook | Label | Entry level | Funnel stage | What it does |
| :---: | :--- | :---: | :---: | :--- | :--- |
| [PB-07](07-agent-playbooks/07-exp-autonomous-full-stack-lp-and-ad-co-evolution.md) | Autonomous Full-Stack Ad + Landing Page + Design/Tone Co-Evolution Loop | EXPERIMENTAL | Expert | Conversion | Agent-generated ad + landing page bundles within brand tokens, tested with SQO-weighted allocation. |
| [PB-08](07-agent-playbooks/08-exp-ai-search-geo-to-paid-capture-flywheel.md) | AI Search (GEO/LLM Referral) -> Dedicated Proof Retargeting & Capture Flywheel | EXPERIMENTAL | Advanced | Creation | Detect AI-assistant referrals → shortlist proof pages → neutral retargeting, validated with holdout. |
| [PB-109](07-agent-playbooks/109-exp-synthetic-buyer-panel-message-pretest.md) | Synthetic Buyer Panel for Message Pre-Testing | EXPERIMENTAL | Advanced | Messaging (pre-launch) | Use AI-simulated buyer personas, grounded in real interview data, to screen message variants before testing the survivors with real buyers. |
| [PB-110](07-agent-playbooks/110-exp-ai-generated-account-research-brief-offer.md) | AI-Generated Account Research Brief as an Offer | EXPERIMENTAL | Expert | Creation (Tier 1–2) | Offer target accounts a personalized, human-verified research brief (benchmarks, peer moves, options) and test whether it opens more meetings than standard outreach. |
| [PB-111](07-agent-playbooks/111-exp-consented-voice-ai-inbound-callback.md) | Consented Voice-AI Callback for Inbound Requests | EXPERIMENTAL | Expert | Conversion | Test an AI voice assistant that calls back inbound requesters who explicitly asked for a call, to qualify and book within minutes, with full disclosure and legal review. |
| [PB-112](07-agent-playbooks/112-exp-ai-claim-compliance-checker.md) | AI Pre-Publish Claim & Brand Compliance Checker | EXPERIMENTAL | Advanced | Operations (all playbooks) | An agent checks every ad, page, and email against the claim-evidence library and brand rules before publishing, and the test measures errors caught versus human review alone. |
| [PB-21](07-agent-playbooks/21-exp-ai-chat-concierge-inbound-qualification.md) | AI Chat Concierge on High-Intent Pages → Instant Booking | EXPERIMENTAL | Advanced | Capture | Grounded AI assistant with instant booking on high-intent pages, tested on randomized sessions. |
| [PB-52](07-agent-playbooks/52-exp-agent-ready-website.md) | Agent-Ready Website: Machine-Readable Pricing, Docs & Product Facts | EXPERIMENTAL | Expert | Consideration | Make product facts, pricing, security, and docs easy for AI agents and assistants to read accurately, and test whether that raises accurate AI recommendations and agent-sourced traffic. |
| [PB-70](07-agent-playbooks/70-exp-ai-researched-outbound-with-human-review.md) | AI-Researched 1:1 Outbound with Human Review (AI SDR, Supervised) | EXPERIMENTAL | Advanced | Creation | Let an AI agent research accounts and draft personalized outreach, with a human approving every message, and test against human-only outreach. |


---

## 5. Portfolio Sequencing by Maturity

```mermaid
flowchart LR
    subgraph A["Stage A: Capture and measure"]
        A1["PB-05 search ladder"]
        A2["PB-03 competitor"]
        A3["PB-12 page recovery"]
        A4["Server-side tracking\n+ CRM match"]
    end

    subgraph B["Stage B: Re-capture and expand"]
        B1["PB-13 win-back"]
        B2["PB-14 expansion"]
        B3["PB-15 advocacy"]
    end

    subgraph C["Stage C: Scaled creation"]
        C1["PB-01 or PB-04\nby ACV"]
        C2["PB-02 or PB-06\nmid-step engine"]
        C3["PB-23 tiered ABM with\nPB-16, PB-19, PB-24"]
        C4["PB-26 rented communities\nPB-25 syndication trial"]
    end

    subgraph D["Stage D: Sandbox experiments"]
        D1["One or two at a time:\nPB-11, PB-20, PB-21, PB-22,\nPB-27, PB-07 to PB-10"]
    end

    A4 --> A1
    A1 --> B1
    A2 --> B1
    A3 --> B2
    B1 --> C1
    B2 --> C1
    B3 --> C1
    C1 --> D1
    C2 --> D1
    C3 --> D1
    C4 --> D1
```

**Why this order:** capture plays make use of demand that already exists and expose tracking problems cheaply. Re-capture and expansion plays use relationships you already paid for. Creation plays are the most expensive and the slowest to read, so they come after measurement works. Experiments run last and in a capped sandbox.

---

## 6. How a Playbook Earns Its Label

```mermaid
flowchart LR
    H["HYPOTHESIS\nwritten, not running"] --> E["EXPERIMENTAL\nbounded test,\nsandbox budget"]
    E -- "Pass with live data" --> P["PROVEN\nlive evidence on file"]
    E -- "Fail" --> D["DEPRECATED\npost-mortem logged"]
    S["ESTABLISHED\ndocumented mechanics,\nassumed thresholds"] -- "60-90 days of own data\nmeets PB-00 gate" --> P
    S -- "Thresholds miss for\n2 review cycles" --> D
    P -- "Marginal CP-SQO\ndegrades" --> D
```

An agent must state the label every time it recommends a play, and must describe `ESTABLISHED` thresholds as planning defaults, never as benchmarks.

---

## Related

- [PB-00: Schema, Autonomy & Lifecycle](07-agent-playbooks/00-agent-playbook-schema-and-lifecycle.md) · [README](README.md) · [GLOSSARY](GLOSSARY.md)
- [Email & Marketing Automation section](08-email-and-marketing-automation/03-cold-outreach-email-strategy.md) (cold outreach, deliverability, nurture) · [Motion Selection Matrix](02-gtm-motions/05-motion-selection-matrix.md) · [Demand Creation vs. Capture](01-foundations/01-demand-creation-vs-capture.md)
