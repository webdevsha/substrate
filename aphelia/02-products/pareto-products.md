# 01 — The Pareto set: four revenue lines out of fourteen

Aphelia has limited resources. So the only useful question is: **which few revenue lines produce
almost all of the money and almost all of the de-risking, and which ones are expensive theatre?**

Scoring used for every candidate line:

```
Score = (speed to first invoice × probability of closing × SBSP de-risking value) ÷ effort
```

Speed and probability are weighted hardest, because a pre-revenue company's scarcest asset is time
and its most dangerous state is "nearly there" for eighteen months.

---

## Tier 0 — do these now (first invoice inside ~6 months)

### P1 · Wireless power for terrestrial and remote industrial assets ★ **the only near-cash line**

The mmWave wireless-power IP does not need orbit to earn money. Malaysia has thousands of offshore
structures, pipelines, remote sensors, ports and defence perimeters where **running a cable is the
expensive part**. Wireless powering of sensors, valves-monitoring and security payloads is a
fundable, quotable, this-quarter problem.

| | |
|---|---|
| Buyer | PETRONAS upstream and its offshore service contractors; ports; defence; telecom tower operators; plantation/estate remote assets |
| Offer | A **paid pilot**: power *N* remote assets wirelessly for 6 months, with a measured reliability and cost-per-asset-saving number |
| Cheque | RM 0.5m–5m per pilot *(hypothesis)* |
| Speed | 3–9 months — a pilot is a decision a single asset owner can make |
| Why it's Pareto | It's the **only** line that can produce revenue this year from IP you already have. It also generates the field-reliability evidence every SBSP conversation needs |
| Risk | Offshore operators are conservative and safety-gated; expect a long qualification even for a small pilot |

### P2 · Paid techno-commercial studies for energy buyers

Sell the *analysis*, not the hardware. This is the consultant layer, productised — and it's what
funds the team while P1/P3/P4 mature.

| | |
|---|---|
| Buyer | Data-centre operators and their energy partners; corporates with firm-clean-power obligations; IPPs/RE developers needing firming; state governments; Gentari/TNB |
| Offer | X1/X2/X3 from `02-product-catalogue.md` — fixed fee, 4–8 weeks |
| Cheque | RM 40k–250k per study |
| Speed | 1–3 months |
| Why it's Pareto | Each study is **cash + a customer map + demand data**. You get paid to learn who will actually buy firm power |
| Risk | Becomes a consultancy instead of a technology company if you let it. Cap it at a set share of team time |

---

## Tier 1 — the de-risking tier (6–18 months, mostly non-dilutive)

### P3 · Non-dilutive programme money

Malaysia is currently running an unusually dense set of funding and convening vehicles, and SBSP
fits several of them at the *study and demonstration* stage:

- **MOSTI / MYSA** — the "new space economy" strategic framework; **MSE2030** expert-panel process;
  MYSA's stated preference for *niche, high-value* space segments (which SBSP is, precisely)
- **NETR** — six levers, ten flagship catalyst projects, RM25bn of flagship investment, and a
  transition now entering delivery phase. SBSP is not in it; a *firm clean firm-power option study*
  plausibly is
- **CRESS** — not a grant, but a revenue mechanism (see the box below)
- **Free/cheap flight opportunities** for a demo — UNOOSA/JAXA **KiboCUBE**-type programmes, APRSAF
  channels, university rideshare. A flight slot can be worth more than the grant

| Cheque | RM 1m–10m grant or contract, plus a possible free launch slot *(hypothesis)* |
|---|---|
| Speed | 6–18 months — grant cycles are slow but they are the cheapest capital available |
| Why it's Pareto | Directly funds P4, and a government/national programme association is what converts Aphelia from "a startup with an idea" into "the Malaysian option" |

### P4 · The in-orbit demonstration — a capital instrument, not a product

Be blunt internally: **the demo is not revenue. It is the thing that makes revenue possible.**
A flight that transmits measurable power from orbit — even watts — changes every downstream
conversation: CRESS offtake, utility interest, sovereign funding, valuation, press.

| | |
|---|---|
| What | Smallest credible demo: power transmission from orbit, measured at a ground station, with a published result |
| Partners | Do **not** build the bus. Partner: Uzma has in-house satellite manufacturing; MEASAT is the incumbent operator; MASIC is the industry convenor |
| Why it's Pareto | It is the single gating item. Skip it and every other line stays a slide |
| Risk | Classic deep-tech death: demo scope creep. Fix the success criterion at "one measurable watt, published", and refuse all additions |

---

## The CRESS insight — the most important commercial fact in this folder

**Malaysia's CRESS framework prices firmness directly.** Verified in Skrine's September 2026 alert: the
**System Access Charge** was initially **25 sen/kWh for firm output and 45 sen/kWh for non-firm**, and was
subsequently revised to **20 sen/kWh firm and 40 sen/kWh non-firm** — reviewed every three years, revisions
capped at 15%, with the charging principles to be improved from the fifth regulatory period in **2028**.

The same alert adds the detail that makes this urgent: a **minimum 10-year Bilateral Energy Supply
Contract**, and under the CRESS Acceleration Package a project must reach commercial operation **no later
than 31 December 2028, with no extension of time considered**. Final guidelines were published
**17 November 2026**.

So **firm green power carries half the access charge of intermittent green power**, and space-based solar
is the only renewable that is firm *by construction* rather than by storage.

> **Don't sell electricity. Sell firmness.**

Note the precise wording: this is a **grid access charge, not a power price**. Say it that way — the sloppy
version ("firm power sells for 20 sen") is wrong and a regulator or a lawyer will catch it.

That reframe has three consequences:
1. Aphelia's pitch to a corporate or DC buyer is a **firmness premium argument**, not a
   "we have a cool space technology" argument.
2. The X1 product (firm-power options and CRESS structuring) becomes the natural wedge — it's the
   document a CFO needs in order to value firmness for the first time.
3. It sets up a *long-dated but real* commercial pathway: SBSP as a CRESS-registered firm supplier,
   decades out, with each intervening step a paid milestone.

⚠️ **Re-read the 17 Nov 2026 guidelines before quoting.** The 20/40 sen figures are confirmed by a
Skrine partner alert (22 Sep 2026), not by the guidelines PDF itself — so the *number* is solid but the
exact scope of what the charge covers should come from the primary document before it appears in a
customer paper. See `ledgers/market-sources.csv` S01.

---

## Kill list — and why (this is the half that saves the resources)

| Candidate line | Why it dies |
|---|---|
| Selling GW-scale SBSP power | There is no buyer, no regulatory category, no offtake counterparty, and a 15+ year horizon. Any energy spent here is spent on narrative, not revenue |
| Building your own satellite bus or constellation | Capital-intensive, and Malaysia already has Uzma manufacturing and MEASAT operating. Partner, don't duplicate |
| Bidding LSS6 | 2,650 MW of quota (2,500 MW solar + 1,250 MW BESS + a separate 150 MW Bumiputera allocation) with **COD by 31 Dec 2029**, but **bidders must have solar development experience** — the RFP window closed in Aug 2026 anyway. Commodity solar is the wrong margin structure. Revisit as a *firming* partner to a winning bidder, not as a bidder |
| Competing with MEASAT / Uzma on satellite services or manufacturing | You'd be a worse version of an incumbent, in their home market, with less capital |
| Generic strategy consulting | Low fee ceiling, no IP accumulation, and it eats the founder's calendar. Only acceptable bundled with a technical wedge |
| Equity-for-services from consultants | Converts a clean cash relationship into a valuation argument |
| Sovereign mega-MoUs with no deliverable | Burns a year and produces a photo. Prefer one paid study over three MoUs |
| Building a terrestrial solar farm business | Different business, capital-hungry, and you'd be competing on cost with LSS6 winners |

---

## The Pareto table (full scoring in `ledgers/product-portfolio.csv`)

| Rank | Line | First cash | Probability | De-risks SBSP? | Resource load | Verdict |
|---|---|---|---|---|---|---|
| 1 | **P1** Wireless power pilots (terrestrial) | 3–9 mo | Medium-high | Medium (field data) | Medium | **Build** |
| 2 | **P2** Paid firm-power studies | 1–3 mo | High | High (customer map) | Low | **Build** |
| 3 | **P3** Non-dilutive programme money | 6–18 mo | Medium | High (funds demo) | Low | **Pursue in background** |
| 4 | **P4** In-orbit demo | none | Medium | **Decisive** | High | **Protect at all costs** |
| — | Project development with an IPP/GLC | 18–36 mo | Low | High | High | Park until P4 |
| — | Licensing/IP | 24 mo+ | Low | Low | Low | Park |
| — | Satellite component supply | 12–24 mo | Low-med | Low | High | Park (partner route only) |

**The one-sentence version:** sell wireless-power pilots and firmness studies to fund the team, take
government money to fund the demo, and treat the demo as the only thing that matters structurally.
Everything else is a distraction dressed as an opportunity.
