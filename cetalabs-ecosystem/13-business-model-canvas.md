# 13 — Substrate business model canvas

**D-ESHIP / Disciplined Entrepreneurship canvas, filled** · 6 December 2026
*Companion to `11-product-brief.md` and `12-data-engine-harness.md`.*

---

## 0. How to read this

Every cell is tagged:

| Tag | Meaning |
|---|---|
| **[E]** | **Evidenced** — a real number, a real document, or something you already own |
| **[H]** | **Hypothesis** — plausible, untested, must be killed or confirmed with a conversation |
| **[U]** | **Unknown** — you cannot fill this yet and *should not pretend to* |

**Block-level: 4 evidenced (1, 3, 4, 8), 6 hypothesis (2, 5, 6, 7, 9, 10), 0 blocks that pretend to be finished.** A canvas where every cell is confident-looking is a canvas nobody acts on.

**Six individual cells are still genuinely unknown** — and they are precisely what the ten-hour plan in §11 exists to close:

1. The names of customers 8–10
2. The current Cradle / MRANTI call dates
3. The repeat-purchase rate (I assumed 2.2× in 18 months)
4. The close rate on warm conversations (I assumed 1 in 4)
5. Whether anyone will pay for a licence at all
6. The follow-on TAM (the RM16m figure is arithmetic on an assumed institution count)

**The one-line model:** a claim registry with an uncertainty engine, sold as assessments to people who must defend a deep-tech number, fed at zero marginal cost by every engagement and event you already run.

---

# Block 1 — Raison d'Être
*Why are you in business?*

**Mission.** Make the doubt in deep-tech numbers visible — so capital, grants and policy go to the technologies that actually work, not the ones with the most confident slide.

**Founder passions.** **[E]** From the interview: *building* — the corpus, the tooling, the eval packs, the code. R: deep technology, space, and teaching people to reason about it.

**Values.**
- **Publish the method.** Anything we sell, a client can check. **[H→E]** The refusal clause is already drafted this way.
- **Grade every number, including ours.** No claim enters the registry ungraded. **[E]** Already enforced in `validateClaim`.
- **No lock-in.** The claim schema and the packs are portable; we do not hold client data hostage.
- **Name the funders.** Independence is judged, not asserted. **[H]**

**Initial assets — what you actually have today. [E]**

| Asset | State |
|---|---|
| Live instrument | `substrate-9bc.pages.dev/app` — six stages, working |
| L1 registry | 15 active claims · 5 stale · 0 restricted |
| L3 model | SBSP LCOE **US$305/MWh**, 90% CI **US$152–564**, Monte Carlo n=5000 |
| L4 engine | Grade→width, intervals, sampling, VOI ranking, tests passing |
| VOI result | WACC **48%** of swing · capacity **32%** · launch **11%** |
| Domain grounding | CRESS rules, TNB tariffs, DC demand, SBSP literature — already in the claims |
| Channel | Aphelia (space/energy projects) · UNITEN National Energy Centre (research areas explicitly include SBSP) |
| Funnel | Deeptech Initiative sprint — RM299 × 20 seats, RM500 × 10 |
| Credibility | BankBench-MY, Cetavals, arXiv 2506.20530, Sinar Civic Tech Fellow |
| Buyer ledger | 63 named organisations, already researched |

**Initial idea.** A registry of graded techno-economic claims, sold as assessments and packs, which gets cheaper every time you use it.

---

# Block 2 — Initial Market
*Who is your customer?*

**Beachhead market. [H]** — one, not three:

> **Malaysian deep-tech founders and university spin-offs submitting a techno-economic case to a public commercialisation fund** — in energy, compute and space, where your claims already exist.

**Why this one, and not the alternatives:**

| Candidate | Verdict |
|---|---|
| Grant/spin-off applicants | **Beachhead.** Calendar-driven trigger, you hold the claims already, RM3–8k is inside their budget |
| Consultancies (as buyers) | Better money, but they think they can do it in-house. **Channel, not beachhead** |
| Banks / corporates | Real budget, wrong product — that is Cetavals' market, not Substrate's |
| DFIs (ADB, UK PACT) | Highest fees, 6–18 month cycles. **2027, not 2026** |

**End user profile. [H]**
Technical founder or PI, 28–45, PhD or engineering background, one working prototype and a partner letter. No finance staff. Applying to Cradle CIP, MRANTI's 13MP Commercialisation Fund, or a university commercialisation fund. The reviewer is an engineer who will ask *"where did this number come from?"* — and they have no answer that survives the question.

**TAM — bottom-up, and deliberately unflattering. [E on inputs, H on conversion]**

| Layer | Count | Source |
|---|---|---|
| Public-university spin-offs (stock) | ~450 | Budget 2026 / commercialisation gap reporting |
| Cradle applications per year | 500–600, of which ~100 approved | Cradle |
| 13MP Commercialisation Fund | up to RM1m per project | MRANTI |
| MRANTI-linked entities | 7,394 | MRANTI |
| **Reachable: applicants/yr in energy, compute, space-adjacent** | **~150 [H]** | Your own estimate — needs the awardee lists |
| × price RM6,000 × 15% purchase **[H]** | **≈ RM135,000/yr** | |
| Ceiling if all 150 bought once | RM900,000/yr | |

**Say it plainly: the beachhead supports one person, not a firm.** That is the same conclusion as `07` §4, and it is not a problem — it is a reason to keep costs at RM2,000/yr (§8) and to treat the beachhead as a *beachhead*, not a business.

**Persona. [H]**
*Aina, 34.* PhD in materials, second spin-off from a public university. Holds RM120,000 of Cradle money and a reviewer comment asking for "a clear commercialisation pathway". Forty pages of science, two pages of economics — and the two pages are guesses she inherited from a previous application. She will pay RM6,000 to stop guessing, but only if someone she trusts has already done it once.

**10 customers. [E for 6, U for 4]**

| # | Organisation | Why |
|---|---|---|
| 1 | **UNITEN R&D Sdn Bhd (URND)** | Contracting route; research areas include SBSP. Warm |
| 2 | **Universiti Teknologi Malaysia** (innovation/commercialisation office) | Largest engineering output in the country |
| 3 | **Universiti Malaya** (commercialisation centre) | Active spin-off pipeline |
| 4 | **UKM** (UKM Technology) | Existing commercialisation machinery |
| 5 | **MRANTI** | Runs the fund the applicants apply to; also a potential channel |
| 6 | **Aphelia Space** | Internal pilot — dogfood, and the reference case |
| 7 | **Deeptech Initiative sprint alumni** | Already paid RM299; already self-identified as having a technology and a number |
| 8–10 | **[U]** | **To be named from the Cradle and MRANTI awardee lists. This is hour 1 of the ten-hour plan** |

I have deliberately not invented rows 8–10. Naming ten imaginary customers is the single habit that makes canvases useless, and you have a rule about it already: ask for the role, not the person.

---

# Block 3 — Value Creation
*What can you do for your customer?*

**Problem. [E]**
In Malaysian deep tech, the techno-economic case is **two pages of D-grade numbers presented as facts.** The reviewer cannot tell which number is soft, so they fund the confident one rather than the sound one. Founders lose six to twelve months per rejection; funders misallocate; nobody is ever corrected. Malaysia commercialises ~5% of its research against a ~60% benchmark — this is one of the mechanical reasons why.

**Use case. [E — it is already built]**
Bring one technology. Get back, for every number: a value, a range, a grade, why it is contested, a source — plus the single unknown most worth resolving, and a pack you can submit.

**Product description. [E]**
A claim registry with an uncertainty engine. The export is a by-product; the deposit is the product.

**Quantified value proposition.** Four sentences, each checkable:

| Claim | Number |
|---|---|
| A defensible techno-economic case | **10 working days, RM6,000** — versus RM60,000 and 8 weeks from a consultancy **[H on the comparison]** |
| One grant rejection costs | **6–12 months** of a company's life |
| Retrofitting three D-grade numbers costs | **RM6,000** — less than the resubmission |
| Approval odds | ~**1 in 6** for Cradle; the difference is usually the commercialisation section **[E]** |

**What you are *not* selling:** a report. Reports are read once. You are selling a number that survives a question, and a registry that answers the next question faster.

---

# Block 4 — Competitive Advantage
*Why you?*

**Core.** **We grade the doubt. Everyone else sells the number.**

**Moats, strongest first.**

| # | Moat | Why it holds |
|---|---|---|
| 1 | **The graded registry** | 15 claims today, compounding. A competitor starts at zero and must redo every source |
| 2 | **Resolution data** | Nothing comparable exists — see `12` §1.2. It produces a calibration record nobody can buy |
| 3 | **Local grounding** | Malaysian tariffs, CRESS rules, Cradle behaviour, local supplier prices. No global report carries these |
| 4 | **Published method** | Trust transfers to a checkable method; uncopyable without the data behind it |
| 5 | **Cross-domain adjacency** | Space, compute and energy in one registry — consultancies keep these in separate silos |

**What is *not* a moat:** the LLM, the UI, the PDF, the domain name. Say so, so you never build strategy on them.

**Competitive positioning. [E]**

| Competitor | Their price | What they cannot do |
|---|---|---|
| ChatGPT / Perplexity | Free–US$20/mo | No grades, no memory, no source discipline, no accountability. Confidently wrong at scale |
| Big 4 / Roland Berger | RM200,000+ | 3 months, undated numbers, no uncertainty propagation, no registry |
| Grant consultants | RM2,800/application | Paperwork, not physics or economics. They format your guesses |
| Tracxn / Crunchbase | US$10–30k/yr | Company and funding data — not the physics of a technology |
| Lux / IDTechEx / Cleantech Group | US$20–60k/yr | Global reports, no Malaysian prices, no per-client ranges, no VOI |
| Entermind / micro-ark | — | Chatbot quality and remediation. **Different axis — not a competitor** |

**Positioning statement.** For the founder who must defend a number, Substrate is the only place in Malaysia where the number arrives with its doubt attached and a method you can audit.

---

# Block 5 — Customer Acquisition
*How does your customer acquire your product?*

**Decision-making unit.**

| Role | Applicant case | Institutional case |
|---|---|---|
| User | Founder / PI | Analyst or commercialisation officer |
| Economic buyer | Founder (own pocket or grant budget line) | Director of commercialisation / R&D |
| Influencer | Cradle coach, mentor, TTO officer | Peer institution, a funder |
| Blocker | *"We can do it ourselves"* | *"We have a consultant already"* |
| Process | 3–10 days, 1 approval | 2–6 weeks, PO + 2 quotes **[H]** |

**Decision-making process.**
- **A — Applicant:** sees a pack → asks for one claim free → 30-minute call, hands over their numbers → pays 50% → pack in 10 days → close-out deposits their claims.
- **B — Institution:** referral → one-technology pilot → internal presentation → annual subscription.

**Windows of opportunity — the calendar does the selling. [E]**

| WoO | Date |
|---|---|
| Cradle / MRANTI call openings | cycle-driven; needs the dates in hour 1 |
| 13MP Commercialisation Fund | rolling, RM1m ceiling |
| University financial year-end | December — budget flush |
| CRESS acceleration package COD | **31 December 2028, no extension** |
| DCTF screening | live now |
| AI Governance Bill tabling | **Q1 2027** — adjacent, Cetavals' WoO |

**Possible triggers.** A rejection letter · a reviewer asking for justification · a partner's due-diligence request · a competitor's press claim that needs checking · a new grant call · a board asking "how much will this cost per megawatt hour?"

**The channel you already own.** The sprint at RM299 × 20 seats is a **paid qualification funnel**: everyone in the room has a technology and a number. One hour after each sprint, converting three technologies into demo claims makes the event R&D instead of marketing (`11` §9).

---

# Block 6 — Product Unit Economics
*Can you make money?*

**Business model. [E]** Services-led, product-fed. Five rungs:

| Rung | What | Price |
|---|---|---|
| Entry | Sprint / workshop | **RM299–500** |
| 1 | Single-technology assessment | **RM3,000–8,000** (anchor **RM6,000**) |
| 2 | Feasibility study, multi-technology | **RM15,000–40,000** |
| 3 | Registry access + quarterly refresh | **RM1,500–3,000/mo** |
| 4 | Licensed deployment (consultancy / TTO) | **RM60,000–150,000/yr** |

**Unit cost — and the number that surprises people. [E]**

| Assessment | Delivery hours | Cash cost |
|---|---|---|
| #1 in a domain | ~20 h | **RM30** (API + hosting) |
| #5 in the same domain | 6–8 h | RM30 |
| Tenth | must be ≤8 h or stop building | RM30 |

**Marginal cash cost is about RM30.** Gross margin ≈ **99.5%**. The cost of this business is your calendar, not your P&L.

**LTV. [H]**

| Buyer type | LTV |
|---|---|
| Assessment only | **RM6,000** |
| Repeat (2.2× in 18 months) | ~**RM13,000** |
| Subscription | **RM18,000–36,000/yr** |
| Licence | **RM60,000–150,000/yr** |

**CoCA. [E on cash, H on hours]**
Cash: **RM0–200** — a sprint seat, a coffee, a post. Hours: **~4–10 h per won assessment** through the warm channel.

**LTV/CoCA — and why this ratio is close to meaningless here.**

| Horizon | In cash | If one hour is costed at RM150 |
|---|---|---|
| Short | Undefined (÷0) | 6,000 ÷ 900 ≈ **6.7 : 1** |
| Medium | Undefined | 13,000 ÷ 900 ≈ **14 : 1** |
| Long | Undefined | 30,000 ÷ 600 ≈ **50 : 1** |

The canvas template assumes paid acquisition. With relationship selling your CoCA is nearly all *time*, so the ratio flatters you and tells you nothing. **Track CoCA-hours instead** — conversations started per week, and hours per closed assessment. That is the number that binds at two hours a week.

---

# Block 7 — Sales
*How do you sell your product?*

**Preferred sales channel.** Direct and warm — deliberately **not** self-serve.
- **A — Applicant:** outreach from the sprint, the Cradle/MRANTI communities, and the 63-name ledger.
- **B — Institution:** referral and partnership (TTOs, consultancies, Aphelia's energy channel).

**The pack is the salesperson. [E]**
One public, beautifully built pack for a real technology — with grades, ranges, and the VOI ranking — will out-sell any amount of copy you could write in 100 hours. This is why the pack (S5–S7) is the single highest-leverage thing in the build brief.

**Sales funnel.**
- **A:** graded claim seen in a post → opens the sample pack → *"can you do mine?"* → 30-min call, collect their numbers → invoice 50% → pack in 10 days → close-out deposits claims → offer quarterly refresh.
- **B:** referral → one-technology pilot → presentation → annual subscription.

**Short-term mix (0–90 days).**
1. 1:1 outreach — 2 conversations/week from warm lists.
2. Two posts a week, each showing **one graded claim** with its range. Never a product announcement.
3. One free teardown for a named founder, publicly, with consent — the reference case.

**Medium/long-term mix.** Partner-led: consultancies and TTOs reselling the licence; the published coverage table as inbound; the sprint as a quarterly qualification engine.

**The 60-day arithmetic. [E]**
RM25,000 needs **4 assessments at RM6,000** or **2 studies**. At a 1-in-4 close rate on warm conversations that is **16 conversations in 8 weeks = 2 per week.** That is achievable at part-time. It is also the entire cash plan — there is no other rung that moves fast enough, which is why the 2027 floor stays under RM60k.

---

# Block 8 — Overall Economics
*Does your product make money?*

| Line | Annual, RM | Note |
|---|---|---|
| **R&D** | **0 cash** (≈15,600 notional) | 2 h/week × 52 = 104 h, unpaid |
| Hosting | **0** | Cloudflare Pages free tier |
| Domain | **60** | |
| APIs (Exa, Sonar) | **≤1,800** | usage-based |

**Total cash burn ≈ RM2,000/yr.**

**Breakeven: one assessment per year.** That is the most important economic fact on this canvas, and it changes the strategy:

> **This business cannot fail from its costs. It can only fail from not selling.** So the canvas's whole job is to make selling cheap — which is why the pack, the published coverage table, and the warm lists matter more than any feature.

**LTV/CoCA:** 6.7 : 1 → 14 : 1 → 50 : 1 (see §6 for the caveat).

**Contribution per assessment:** RM6,000 − RM30 = **RM5,970**. The real cost is 20 hours falling to 8 — which is why hours per assessment is the only metric worth a dashboard.

---

# Block 9 — Design & Build
*How do you produce the product?*

**Key assumptions — ranked, each with a kill line.**

| # | Assumption | Test | Kill |
|---|---|---|---|
| **A1** | Someone will pay RM6,000 for a graded assessment **before the product exists** | Sell one from a sample pack and slideware in 30 days | 10 warm conversations, no sale → wrong buyer or wrong price |
| **A2** | Hours per assessment fall **60% by #10** | Log hours from #1 (`12` S14) | No fall by #5 → stop building, sell the service only |
| **A3** | Claims are reusable across clients in a domain | Count % of claims reused in assessment #2 | Under 30% reuse → the registry is not an asset |
| **A4** | Clients pay for registry access after one assessment | 2 of the first 5 take it up | 0 of 5 → delete the subscription from this canvas |

**Assumption tests you can run this month with no code. [E]**
Sell from slideware · publish one teardown · ask five past sprint attendees what they would pay · count how many already-completed claims a second energy client would reuse.

**MVP — already exists. [E]**
Instrument + registry + **one** PDF pack. Not a rebuild: `11` S1–S7, about 20 hours over ten weeks. The 2 h/week constraint is satisfied by *not* adding a second model, a crawler, or auth.

**Tracking metrics — five, no more.**
1. Hours per assessment (must fall)
2. % of claims reused from the registry (the moat, measured)
3. Paid assessments (the only revenue signal that matters at this stage)
4. Winkler score on the gold set (the credibility signal — `12` §3.4)
5. Conversions to subscription or licence (the scaling signal)

---

# Block 10 — Scaling
*How do you scale your business?*

**Product plan for the beachhead. [H]**
Assessment → pack → registry access → quarterly refresh. Add a second vertical model **only when a client has paid in that vertical.** Price rises with reuse; it does not fall.

**Next markets, in order.**
1. **Consultancies and TTOs — sell the licence, not the assessment.** They have the clients; you have the registry. One licence is worth twenty assessments and costs a fraction of the hours. **[H]**
2. **Indonesia.** The method travels; the SPAR/banking relationships already exist. Different vertical, same engine.
3. **Singapore / ASEAN deep tech.** 94.1% of SEA's US$13.5bn goes through Singapore — that is where the fees are, and the Kuala Lumpur regional position is an advantage, not a substitute.

**Product plan beyond the beachhead.** The corpus becomes the product: a licensed registry, a **published annual coverage table** (*"our 90% intervals contained the truth 87% of the time"*), and eventually an API. The benchmark becomes the brand — which is the same "named through the artefacts" strategy you chose, arriving as a technical asset rather than a marketing one.

**Follow-on TAM. [H]**
~200 consultancies, TTOs and DFIs across ASEAN × RM80,000 licence = **≈ RM16,000,000/yr** — a number I would not put in front of a buyer, because the honest version is: *unknown, and irrelevant until one licence is signed.*

**Explicit non-scaling.** No self-serve signup · no per-seat SaaS · no mobile app · no regional sales team. Growth comes from **price × reuse**, not from users.

---

# 11. The ten-hour plan

You said ten hours as a start. Here is where those hours do the most damage — each one closes a canvas cell rather than polishing a document.

| Hour | Do this | Closes |
|---|---|---|
| **1** | Pull the Cradle and MRANTI awardee lists; name customers 8–10 and the current call dates | Block 2 [U] rows, Block 5 WoO dates |
| **2** | Build the **sample pack** for one real technology (Aphelia or SBSP — you hold the claims) | Block 3, Block 7 |
| **3–4** | **Five warm conversations** with the pack open. Ask one question: *"what would you pay for this?"* | A1, A4, Block 6 pricing |
| **5** | Ask five past sprint attendees the same question in writing | Block 6, Block 2 conversion |
| **6** | Publish one teardown publicly (one claim, graded, with its range) | Block 7 inbound, Block 4 credibility |
| **7–8** | Deliver assessment #1 with a stopwatch: log hours per phase | A2, Block 8 contribution, `12` S14 |
| **9** | One licence conversation with a consultancy or TTO | Block 10 route 1 |
| **10** | **Re-tag the canvas.** Move cells from [H] to [E] or to killed. Rewrite Block 9's assumption table | Everything |

**What good looks like at hour 10:** four or five cells turn [E], one assumption gets killed, and the canvas has a smaller TAM and a clearer buyer than it does today. That is a *better* canvas, not a worse one.

**What failure looks like:** ten hours spent making the canvas prettier. If you finish with the same tags you started with, the ten hours bought nothing.

---

# 12. Unverified and deliberately excluded

- **The RM60,000 consultancy comparison** is an estimate; no Malaysian quote is in hand. Get one before using it in a pitch.
- **"~150 applicants/yr in energy, compute, space"** is my estimate. It needs the awardee lists.
- **Purchase rate of 15%** is a guess. It is the single most consequential guess on the canvas.
- **Conversion 1-in-4 on warm conversations** is optimistic for a first-time seller.
- **The Cradle "1 in 6" approval rate** is from published coverage, not Cradle's own reporting.
- **No figure from market-size reports is used anywhere on this canvas.** They disagree by 3×–21× and none of them describe a buyer who pays RM6,000.
- **Excluded on purpose:** the "USD 5.04bn Malaysian K-12 online tutoring" figure (banned), and any TAM expressed as a percentage of a global report.
- **The six-month institutional bridge** (AI Malaysia Berhad at RM9–13k/mo, or the ASEAN AI Safety HQ in KL) is a *Cetavals* route. It is not on this canvas, because Substrate's buyer is not a government agency yet.
