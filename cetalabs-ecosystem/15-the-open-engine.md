# 15 · The Open Engine — what to build so Substrate can be read free and run for pay

**Version 0.1 · 15 December 2026 · Cetalabs**
*Read after `10-the-product.md`, `11-product-brief.md`, `13-business-model-canvas.md`.*

---

## 0 · In one sentence

> **Free to read the claim. Paid to run what the claim does to your number.**

The registry is the newspaper that makes the terminal worth buying. We already publish the claims. What we have not built is the **paid verb**: the thing someone pays RM299 or RM1,500 a month to do.

---

## 1 · What Tridge and Bloomberg actually sell

| | Bloomberg Terminal | Tridge Eye | Substrate (this spec) |
|---|---|---|---|
| Free layer | headlines only | **8,308 market pages readable without an account**; free account = bookmarks, quota, own profile | **claim pages, readable without an account** |
| Paid seat | US$31,980/yr single, US$28,320 multi *(reported 2026)* | Tridge Eye Business **$249/mo**, first month free *(search listing)* | **RM299/mo** per seat |
| Firm tier | terminals + data licence | US$5,000–25,000/yr intelligence *(third-party blog — verify)* | **RM1,500–3,000/mo** or RM15–40k/yr |
| Institution tier | enterprise | "one intelligence layer across a membership" | **RM60–150k/yr licence** |
| Network layer | messaging, dealer network | Tridge Ark — offers/requests | *not yet — see §7* |
| Their words for the moat | "the data comes from our network" | **"The datasets are largely public. What is not public is a classification built for how agri-food actually trades."** | **"The numbers are public. What is not public is the claim."** |

Tridge's own page (fetched 15 Dec 2026) says it twice: *"not a data vendor. A classification you can reason on"* — their classification is **the product** (item-level) and **the company** (identity resolved across customs systems). Everything else — the 65M price records, the 682M data points — is normalised public data.

**So the question becomes: what is Substrate's classification?**

It is already in the schema (`app/src/lib/l1-claims/schema.ts`): a claim is a **value + contest range + grade A–D + source + last-reviewed date**, with a grade→width rule and a staleness clock. Tridge resolves *who* and *what*. Substrate resolves **how much this number is worth**: `8% WACC, grade D, range 0–15%, contested because it is absent from internal docs`.

That is the asset. Everything in §4 is packaging around it.

---

## 2 · The line that separates free from paid

Free shows the **claim**. Paid computes **what the claim does to your number**.

| | Free | Seat (RM299/mo) |
|---|---|---|
| Read a claim | ✔ the claim page | ✔ |
| See the grade, range, why contested, sources | ✔ | ✔ |
| One demo model (the SBSP instrument, as now) | ✔ | ✔ |
| Put **your own** 10–40 parameters in | ✘ | ✔ |
| Output as a distribution (p05 / p50 / p95) | ✘ | ✔ |
| **Which unknown to resolve next** (VOI ranking) | the top 1 only | all, with swing per claim |
| Stress scenarios (WACC 12%, capex +50%, capacity −30%) | ✘ | ✔ |
| Save / version / share a project link | ✘ | ✔ |
| Export the claim sheet (PDF/XLSX) | sample | ✔ |
| Bulk API | ✘ | ✔ as a token |
| Private claims that only you see | ✘ | ✔ |

Free gets enough to trust it. Paid gets the number *yours*.

---

## 3 · The five paid verbs — the entire product

Everything else is plumbing. If these five feel worth RM299 a month, we have a product; if they do not, we have a website.

1. **BAND** — give it your parameters, get a distribution, not a point. *Already exists: `monteCarlo()` in `l4-uncertainty/engine.ts`.*
2. **RANK** — which unknown matters most (VOI), the swing each claim causes, the share. *Already exists: `rankVoi()`.* The screenshot is the tornado.
3. **STRESS** — a scenario table: move WACC to 12%, capex +50%, capacity −30% → what happens to the answer, and where it flips.
4. **SAVE** — a project: its 10–40 claims, versioned, with the source list. This is the thing a funder, a TTO or Aphelia asks to see.
5. **SHEET** — the one-page claim sheet (and XLSX): every number, its range, its grade, its source, its VOI rank. *This is Tridge's "export the board as a PDF".*

The moat sentence for the pitch: **"You cannot buy the grading, because the grading is ours."** The registry, not the model, is the asset — that is why every assessment must deposit new claims.

---

## 4 · What to build — four weeks, ~30 hours, six items

Current state: static Astro site (15 claims, 2 modules, 513 lines of TS), `/app` demo, `claims.json.ts` endpoint. Cloudflare Pages. No auth, no DB, no payments. That is a good starting point; do not change it.

| # | Build | File(s) | Hours | Why it earns |
|---|---|---|---|---|
| **B1** | **Registry claim pages** — one static page per claim + an index sorted by grade and staleness | `app/src/pages/registry/[id].astro`, `index.astro` | 5 | The free layer. Tridge has 8,308 of these; we have 15 and can have 60 in a quarter. This is the *entire* acquisition channel. |
| **B2** | **The claim sheet** — print route `/registry/[id]/sheet` → 1-page PDF, and XLSX export of a project | `app/src/lib/l7-views/claimSheet.ts` | 4 | The artefact a TTO forwards internally. The thing that gets you referred. |
| **B3** | **The engine API** — `POST /api/v1/band` accepts a parameter set → `p05/p50/p95` + VOI rows; `GET /api/v1/claims` | `app/functions/api/v1/band.ts`, `claims.ts` | 6 | The paid verbs run here, server-side, behind a token. |
| **B4** | **Licence tokens, issued by hand** — `data/licences.json` in the repo: `{org, email, tier, seats, issued, invoice_ref}`. A `GET /api/v1/whoami`. No signup, no password. | `functions/api/v1/whoami.ts`, `data/licences.json` | 3 | "Open for pay" on day one without building auth or billing. Invoice → token. |
| **B5** | **The workspace** — `/app` becomes project-based: add your claims, override, watch the band/tornado, save to a URL, share a read-only link. localStorage until a client asks for a database. | `app/src/pages/app/` | 8 | "My numbers, not the demo's." This is the seat. |
| **B6** | **Stress table + price page** — scenario leaves; `/start` with three tiers, "invoice me", one booking link. | `app/src/pages/start.astro` | 5 | Nobody pays for a tier table they cannot find. |

**Do not build, this quarter:** self-serve checkout, user accounts / passwords, a database, a crawler, a chat box, a marketplace, a payment automation. Issue tokens by hand until the 20th seat — by then the shape is known and the plumbing is cheaper.

**One more 2-hour job, high leverage:** add JSON-LD (`Dataset` + `PropertyValue`) to each claim page so the registry is what a language model cites when asked "what is the LCOE of space-based solar power in Malaysia?". In 2026 that is the new front page.

---

## 5 · Pricing — anchored, not guessed

RM/USD at ~4.5 is assumed; check the day you print it.

| Tier | Price | Who buys it | What they get |
|---|---|---|---|
| **Read** | **free, no account** | anyone | claim pages, registry, one demo model |
| **Analyst / seat** | **RM299/mo** (RM2,990/yr) — ≈ US$66 | a TTO officer, an analyst at a VC, a PhD founder, a consultant | the five verbs, 5 projects, export, bulk API on request |
| **Team** | **RM1,500/mo** or RM15,000–40,000/yr | funder, developer, consultancy, state agency | 5 seats, private claims, shared project links, quarterly calibration review |
| **Institution** | **RM60,000–150,000/yr** | association, agency, loader, utility | unlimited, onboarding, one training day, a named contact, the licence to cite the method |

Anchors are real and defensible: Tridge Eye Business at $249/mo, Tridge intelligence at $5–25k/yr, a Bloomberg seat at $31,980/yr. **We are a fifth of the cheapest comparables and the only one that grades the numbers.**

Checks (see `calculator` line in the changelog):

- 2027 floor of RM60,000/yr = **4 Team subscriptions**, or **17 seats**, or **one Institution licence**, or — realistically — **3 Teams + 6 seats** (RM75,528).
- It is cleared by people who buy without a committee. That is why the seat exists at RM299 and not at RM3,000.
- A seat is bought after a **RM6,000 assessment**: first assessment includes one seat for three months. Services pays the rent now; the seat is what returns in 90 days.

### Why seat, not per report

A report is a one-off; a seat is a habit and sits under the procurement threshold where nobody needs sign-off. It is also the Bloomberg lesson: everyone pays for the seat, every year, because the data sits inside the seat.

---

## 6 · How a stranger becomes a seat — the two doors

1. **Door one — the assessment (cash in 60 days).** RM6,000 single tech / RM15–40k study. The deliverable *is* a Substrate project: the claim sheet, the band, the VOI. At the end: "your seat is included for three months." Conversion asks only for a decision already made.
2. **Door two — the claim page (compounding).** Every claim is a page. Every assessment deposits 10–30 new claims. Every deposit is a citation. The URL is the whole funnel: `/registry/sbsp-wacc-007` → `/app` → `/start`. No ads, no cold email, no deck.

Measure one number only: **seats ÷ assessments delivered.** Below 1-in-3 after ten assessments, the paid layer is not compelling — fix the private-claims experience before adding features.

---

## 7 · The Tridge part we should *not* copy yet: the network (Ark)

Tridge Ark only works because Tridge has 725,009 resolved companies and 682M transaction records. A network with no liquidity is a dead group chat. Our network layer — if it ever exists — is not a marketplace: it is **submissions and diligence** (a TTO drops project numbers in; a funder reads a data room).

Gate: build nothing until **(a)** the registry holds ≥200 graded claims across ≥3 domains, **(b)** ≥10 paying seats, and **(c)** inbound "can I submit a project?" arrives more than five times a month. All three, or it is vanity.

What it would be when it comes: a private project room (already designed in `10-the-product.md`) with the single button *publish to the registry, attributed or anonymous*. That is the moment the data stops being public and becomes ours — the actual Bloomberg move: proprietary flow, from the network, for free, to the users.

---

## 8 · What "we are Tridge" would really mean, honestly

- Tridge is a venture-scale company with a Series D reported at US$37.2M and a US$2.7bn valuation (2022, third-party). **We are not going to be Tridge.** The comparable is the *shape*: ontology → free pages → paid seats → market.
- Bloomberg took a decade and built network data that could not be bought. Substrate has *15 claims*. The distance is real and it is ours to close.
- Regulatory caution: **PDPA** — an email is personal data; store the minimum, delete on request. **CMA / MACC s.17A** — no gifts to buyers.
- Honest ceiling: at RM299–1,500/seat the 2027 floor is 4–9 customers. That is a business of one. Every plan that needs 200 seats is a plan for a different company.

---

## 9 · The one thing to test in the next two weeks

Not a build. **Send five TTOs their own most-quoted number as a rendered claim sheet** — "this is your claim, this is its grade, this is the range a reviewer could contest." Ask one question: *would you pay RM299 a month to do this to every number in an application?*

- Four of five say "interesting" and none say yes → the claim page is not the wedge; go back to the RM6k assessment and test the seat with someone who has already paid.
- Two say yes → build B1, B2, B4 and sell the seat before B3 exists.

---

## 10 · Sources

| Ref | Source | Status | Link |
|---|---|---|---|
| T1 | Tridge Eye page (fetched 15 Dec 2026): 8,308 markets open without an account; 682M data points; 65M price records; 725,009 company profiles; "the datasets are largely public… classification is not" | read directly | https://tridge.com/about/tridge-eye |
| T2 | Tridge Eye Business $249/mo, first month free | search listing, not the fetched page | search result 7, 15 Dec 2026 |
| T3 | Tridge Intelligence subscription US$5,000–25,000/yr | third-party blog — **Trust C** | businessmodelcanvastemplate.com |
| T4 | Tridge Series D US$37.2M at US$2.7bn (2022) | third-party, via search index | techcrunch.com |
| B1 | Bloomberg Terminal US$31,980/yr single seat (US$28,320 multi) | widely reported 2026 | marketterminal.com; godeldiscount.com |
| — | Substrate claim schema and grade→width rules | read in repo | `app/src/lib/l1-claims/schema.ts`, `l4-uncertainty/engine.ts` |
| — | RM floor, tiers, ladder | prior decision | `13-business-model-canvas.md` |

---

## 11 · Changelog

| Date | Version | What changed | Why |
|---|---|---|---|
| 15 Dec 2026 | v0.1 | First build spec for the open engine | you asked for the Bloomberg/Tridge shape |

Known gaps: no live exchange rate used; T2/T3 unverified on tridge.com; no customer has yet been asked to pay for a seat.
