# 10 — The product: what to build, given you're both part-time

**Artefact 11** · 6 December 2026 · *Response to the "Perplexity for deep tech via API" proposal, plus a buildable product spec*

---

## 1. Verdict in two parts

You asked for support **or** disagreement. The honest answer splits the request in two, because it contains two different claims.

> **Claim A — "a scalable product we use ourselves, refined with our data, insights and events, that clients also use."**
> **Supported, strongly.** Every durable company in this category was built exactly that way.

> **Claim B — "build it with these APIs, and you can build it in an afternoon."**
> **Not supported.** That describes a wrapper. The afternoon is the diagnosis, not the benefit.

The rest of this document is the evidence for both, then the product that satisfies A without falling into B.

---

## 2. The four companies that prove your instinct

All four began as **something their founders used on real engagements**. None began as software.

| Company | How it started | What the software became | Outcome |
|---|---|---|---|
| **Bloomberg** | Bloomberg ran systems development at Salomon Brothers and built bond analytics for the trading floor | A US$25,000/year terminal sold to everyone else | A media and data empire |
| **Tracxn** | Two VC investors "struggled with lack of enterprise-grade information", so they produced **bespoke landscape and business-model reports** for clients | A B2B data platform, launched 2015 | Listed public company |
| **Tegus** | Sold **expert interviews** — a service, with humans on calls | A structured database of **260,000+ expert transcripts**, then an AI research product | Acquired by AlphaSense, **US$930m**, 2024 |
| **Palantir** | Forward-deployed engineers embedded with each customer, building bespoke systems | Foundry and Gotham as products | **US$4.47bn** revenue 2025, **82–87% gross margin** despite heavy field deployment |

**The pattern is identical in all four, and it is the single most important thing in this document:**

> **The service is the data-acquisition mechanism. The product is the accumulated structured record. You sell the report and keep the dataset.**

Tracxn did not stop writing reports because the platform arrived — the reports *were* how the database got built. Tegus did not stop running expert calls — the calls *were* the content. Palantir's engineers were not a cost to be eliminated; they were how the product learned what to be.

**That is precisely what you described.** You want to use Substrate on real work, let engagements and events deposit into it, and have clients use the accumulated result. The evidence says that is correct.

**One caution from the same table.** Tegus was valued at **US$3bn in 2021** and sold for **US$930m in 2024**. Content-database products are real businesses and they also get repriced. Build it as a profitable small company, not as a venture story.

---

## 3. Where Gemini is right

Buying the retrieval layer instead of building it is the correct call, and the costs are trivial against your prices:

| Capability | Provider | Cost |
|---|---|---|
| Synthesised deep research with citations | Perplexity `sonar-deep-research` | US$2/M input, US$8/M output, **US$5 per 1,000 searches**, US$2/M citation tokens, US$3/M reasoning tokens |
| Neural search with category filters | Exa | **US$4/1k** lite, **US$12/1k** deep search, US$5/1k Answer |
| Deep research runs | Exa Agent | **US$0.012–$1.00 per run** |
| Verified company/person lists | Exa Websets | US$0.10/ACU + US$5/1k searches |
| Third-party data (Crunchbase, Harmonic, ZoomInfo) | Exa Connect | On request |

A full corroboration pass across a technology's parameter set costs **roughly US$0.20–1.00**. Against a RM3,000–8,000 assessment, retrieval is not a cost line — it is a rounding error. **Never build a crawler.** That part of Gemini's advice is right and saves you months.

Also worth knowing: **Exa's startup programme gives up to US$15,000 in credits**, and education grants give students US$100 and educators up to US$1,000. For a part-time bootstrapper, that is your entire inference budget for year one.

---

## 4. Where Gemini is wrong — four specific things

### (a) "Build it in an afternoon" is the problem statement

If it can be assembled in an afternoon, so can the competitor's. Every year, thousands of founders ship exactly this and the distribution is brutal and well measured:

- **~70% of micro-SaaS products earn under US$1,000 MRR** (Freemius, 1,000+ products, 2025). About 18% reach US$1–5k. Roughly **5% exceed US$100k MRR**.
- Median *profitable* product ≈ **US$4.2k MRR**; margins 64–76%; 45.7% are solo-founded.
- MicroConf's 2024 survey of 469 independent founders found **28%** under US$1,000 MRR — a better audience, a better outcome, still a hard distribution.

So the wrapper is not a business plan, it is a lottery ticket with known odds. The 30% that escape are almost always the ones with proprietary data or a proprietary workflow. Which is the argument for the registry.

### (b) The sources are American, and your moat is not

Look at what Gemini proposes as ground truth: **SBIR.gov, SAM.gov, PatentsView, GovTech, GovTribe, Crunchbase, PitchBook**. Now ask what any of them contain about:

- a Malaysian final-year project,
- a Cradle application that was rejected,
- an MRANTI programme participant,
- a MyIPO filing by a university spin-off,
- a PETRONAS Research scouting brief.

**Nothing. Not one row.** A deep-tech engine built on those APIs produces exactly the answer a Malaysian founder could already get from any global tool — which means it competes on price against a US$20 subscription and loses.

**Your corpus is the asset, and it is the one thing no API sells.** ~11,000 engineering final-year projects a year, ~550 grant applications, ~450 spin-offs, and every engagement you run. That is unindexed, local, and free. Gemini's stack retrieves the world's public R&D; **your advantage is the part of R&D that has never been published at all.**

### (c) Licensing is a live exposure, not a footnote

Three separate risks, in increasing severity:

1. **Perplexity's consumer terms grant "personal, non-commercial use only."** Commercial use runs through the API terms, which are a separate document and must be read before you resell synthesised output.
2. **Crunchbase, PitchBook and Harmonic are enterprise-licensed and prohibit redistribution.** Using them to enrich a report you sell is a contractual problem, not a feature.
3. **Attribution.** Perplexity's terms require you to cite the service and not misrepresent AI-generated output as your own analysis.

None of these is fatal — the fix is to use *search* APIs (Exa, which permits commercial use) rather than *data-resale* APIs, and to attribute. **But this must be settled before the first paying client, not after.**

### (d) It is a retrieval product, not a judgment product

This is the real objection, and it is about Substrate specifically.

`sonar-deep-research` will produce a fluent, cited, multi-page report on a technology's economics. It will not tell you:

- that this parameter is a **D-grade** claim resting on one vendor whitepaper,
- that the honest range is **US$152–564**, not US$305,
- that **WACC is 48% of the entire swing** and launch cost only 11%, so the argument everyone is having is the wrong argument.

**Retrieval produces prose. Substrate produces a position on what is true and what to doubt.** Those are different products, and the second one is the one nobody has. If you build Gemini's version, you have built the first.

---

## 5. The product: Substrate Console + Registry

One schema, two surfaces. **The console is what you use. The registry is what you sell.**

### The frozen core: one object

```
CLAIM
  id, statement, value, unit
  grade: A | B | C | D          # evidence strength, not confidence
  contest_range: {low, high}    # the honest interval, a commitment
  sources[]: {url, type, reliability}
  access: public | restricted   # R's IP boundary lives HERE, at the data layer
  status: active | superseded | contested | stale
  last_reviewed, superseded_by
```

That object already exists in the repo (`app/src/lib/l1-claims/schema.ts`). **It is the only decision in this document that is expensive to reverse.** Freeze it before writing another line.

### Surface 1 — Console (internal first, forever)

The path that already exists at `/app`, hardened for repeated use:

1. Intake: technology described in plain language.
2. Decompose: candidate claims, each needing a source.
3. **Grade**: A/B/C/D with a written reason. The human gate, always.
4. Model: L3 pure functions (SBSP LCOE is the template; add one model per vertical).
5. Uncertainty: Monte Carlo over contest ranges, then **VOI ranking** — which unknown to resolve next.
6. Export: one pack, three renderings (investor DD, procurer, engineering).

**Non-negotiables for v1:** single-tenant, invite-only, no billing, no signup, no multi-tenancy, token auth. You are the first and only user for months.

### Surface 2 — Registry (the asset)

The same database, read differently:

- "What do we know about solid-state battery energy density, how sure are we, and who says?"
- "Which claims in this sector are stale?"
- "What did we learn from the last six assessments in this domain?"

**It gets valuable only if the console deposits.** So the product rule is one sentence:

> **The export is a by-product. The deposit is the product.**

Every assessment, workshop and sprint must end with claims graded and stored. If it ends with a PDF, nothing compounds and you have a consultancy with a nice UI.

### Why this is the scalable part, measured correctly

Scalability here is **not seats**. It is reuse. Watch one number:

- Assessment #1 of a technology: **~20 hours** (research, grade, model, write).
- Assessment #5 in the same domain: **~6–8 hours**, because the registry pre-loads graded claims and only the deltas need work.

> **Target: hours per assessment must fall 60% by the tenth assessment. If they don't, the registry isn't working and you should stop building it.**

That single metric is the difference between a product and a hobby, and it costs nothing to measure.

---

## 6. What not to build, given part-time

Each of these is a trap that consumes months and returns nothing at your stage.

| Don't build | Why |
|---|---|
| Auth, billing, signup, org management | You have zero self-serve users. Invoice manually |
| A crawler or scraper | Buy retrieval. Exa is US$4/1k and legal |
| A chat interface | You are not competing with ChatGPT. The value is the graded structure |
| Mobile, real-time collaboration, notifications | Nobody has asked |
| An unattended "agent" that runs assessments | Ungraded output is worse than no output. The human gate *is* the product |
| Multi-tenant architecture | Premature by at least a year |
| Your own model or fine-tune | The moat is the corpus and the VOI logic, not weights |

---

## 7. Part-time arithmetic, honestly

**Your capacity:** two people at ~8–10 hours a week each = **16–20 hours a week**, roughly **800–1,000 hours a year** combined, minus holidays and the weeks when Aphelia or research eats everything. Call it 700 usable hours.

**v1 scope:** 300–350 hours. That is four to five months of evenings, which is realistic for what is described above and impossible for a platform.

**The evidence on part-time is on your side.** Raffiee and Feng (2014), following **5,000 entrepreneurs over 14 years**, found hybrid ventures — launched while the founder was employed, later becoming full-time — were **one third less likely to fail** than full-time launches. Similarly, a seven-year German study found roughly one in three academics interested in founding had done so by 2020, overwhelmingly part-time first. **Being part-time is not the risk. Sprawling scope is.**

**The real part-time risk is coordination, not hours.** Two people at eight hours a week on one schema will diverge within a month unless the interface is written down. So:

- **The split:** R owns decomposition, grading and the L3 models (he is the operator; he knows what a credible number looks like). You own extraction quality, the registry schema, and evaluation rigour (L1/L2 — the same discipline as BankBench).
- **Weekly:** one 30-minute schema review. Nothing else.
- **Monthly:** one instrument run on a technology neither of you knows, to keep the models honest and deposit something new.
- **Never** both editing the same file in the same week.

---

## 8. The 12-month build, gated on revenue not features

| Window | Build | Gate to pass |
|---|---|---|
| **Month 1** | Freeze the claim schema and the grade rubric. Write the deposit rule into the README | Schema changes zero times in month 2 |
| **Months 2–3** | Console v1, internal only. **Run three paid assessments through it** | Three paying clients at RM3,000–8,000 |
| **Months 4–6** | Registry read view. Two client logins. First subscription at RM1,500/mo | **Hours per assessment down 30%** — else stop and sell services |
| **Months 7–9** | Ingestion for one external source: FYPs from one university, or Cradle-style applications | One institutional pilot signed |
| **Months 10–12** | Second vertical model (compute or synthetic biology). Public registry extracts | One RM15,000+ study delivered in under half the hours of the first |

**Kill criterion:** if by month 6 the console has not cut delivery hours by 30%, the product is not earning its keep and the correct move is to abandon the software and sell the service at a higher price. That is not failure — it is the cheapest possible answer to the question you are asking.

---

## 9. What events are actually for

You said the platform should be refined "through our events and activities." Concretely, that is a two-way pipe and it should be designed, not hoped for:

**In:** every sprint or workshop produces **three worked claim trees** on real technologies from the room. Those become registry entries with grades, and they are the best possible demo material because they came from a stranger's actual problem.

**Out:** every assessment produces a sanitised case study that becomes the sales asset for the next sprint. Tracxn's reports, Tegus's transcripts and Palantir's field deployments are all this same loop.

Budget it: **one hour per event** to convert the room's technologies into graded demo claims. Without that hour, the event is marketing. With it, the event is R&D.

---

## 10. What I would tell Gemini

Its architecture is correct for someone building a demo and wrong for someone building a company. Buy the retrieval (Exa, ~US$4/1k, commercially usable); skip the resale-restricted data feeds; spend every saved hour on the two layers nobody can buy — **the grade rubric and the value-of-information ranking** — and on the corpus that no API contains.

Then the product is not "Perplexity for deep tech." It is something better and harder to copy:

> **Substrate tells you which number in your deep-tech case is wrong, how wrong, and which unknown to resolve first — and it remembers every answer, so the next client gets a better one.**

---

## 11. Unverified

- **Perplexity's API terms** on reselling synthesised output — I read the consumer terms ("personal, non-commercial use only") but not the API terms. **Read them before building on it.**
- **Crunchbase, PitchBook and Harmonic** redistribution restrictions — assumed from standard enterprise terms, not read.
- **Harmonic's API availability and pricing** — listed in Exa Connect as "on request", which usually means no self-serve tier.
- **Exa's category filters** (`research paper`, `company`) — advertised, not tested. Test before designing around them.
- **Micro-SaaS revenue distributions** come from vendor surveys (Freemius, MicroConf) with self-selected samples. Treat as directional.
- **Tegus and Tracxn histories** are from secondary sources; the founding narratives are consistent across several but not primary-sourced.
- **The 60% hours-reduction target** is my estimate from consulting economics, not measured on your workflow.
