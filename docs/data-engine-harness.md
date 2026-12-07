# 12 — Data, engine, harness

**Technical brief** · 6 December 2026 · *Companion to the product brief. Two hours a week.*

---

## 0. The three answers in one paragraph

**Data:** the only dataset worth building is one nobody else has — **resolved claims**, i.e. what actually happened to the numbers you graded. You already collect the claim; you don't collect the outcome. Four extra fields make it possible, and thirty minutes per engagement makes it real.

**Engine:** do not build a model. Build a **calibration loop** — intervals that are measured against outcomes — starting with two cheap algorithmic fixes that improve every pack immediately (correlated Monte Carlo and proper EVPI), then learned interval widths once you have ~150 resolutions.

**Harness:** reuse the BankBench pattern (Inspect AI `@task` + `MemoryDataset` + `@scorer`), three tasks, proper interval scoring. The harness is what lets you say *"our 90% ranges contained the truth 87% of the time"* — the single most sellable sentence this product can produce, and the thing that turns a tool into a standard.

---

# Part 1 — What data to add

## 1.1 The four tiers, ordered by value per hour

| Tier | What | Cost to get | Who has it | Verdict |
|---|---|---|---|---|
| **T0 · Resolutions** | What actually happened to each graded number | 30 min per engagement | **Nobody** | **Build now.** It is the whole moat |
| **T1 · Claim features** | 4 fields that make claims comparable | One dropdown each, ~0 min | Nobody, structured | **Build now.** Free with S1 |
| **T2 · Local unindexed corpora** | FYPs, Cradle awardees, spin-offs, tenders, supplier quotes | A partner and a letter, not a scraper | Institutions hold them; nobody publishes them | **2027, via one university** |
| **T3 · Public priors** | Launch prices, cell efficiency, PUE, tariffs, GPU $/FLOP | Reading a handful of sources | Everyone has it | Collect lazily, as claims |

## 1.2 T0 — resolutions: the dataset that makes you unfundable-to-copy

For every claim you grade, eventually one of three things happens: the number is **confirmed**, **corrected**, or **quietly abandoned**. Today Substrate records none of that. Add it, and you accumulate the only record in existence of *how accurate techno-economic claims about ASEAN deep tech actually are*.

Four new fields on the claim:

```ts
resolution?: {
  outcome: "confirmed" | "corrected" | "abandoned";
  resolved_value: number;          // what it turned out to be
  resolved_at: string;             // ISO date
  evidence: string;                // URL or engagement reference
}
```

Then one derived fact, computed not stored: **`was_inside_range`** — was `resolved_value` inside the `contest_range` you published? Over 50 resolutions that answers a question no consultancy can answer about itself.

**What it costs:** at the close-out ritual for each engagement, you already re-read the old claims. Add one line per claim: did it hold? That is genuinely five minutes.

**What it buys:** the ability to ask *which of your grades were wrong, and in which direction*. If D-grade claims resolve inside range 90% of the time, your ranges are too wide and you are leaving confidence on the table. If A-grade claims resolve inside range 60% of the time, your A is not an A, and every pack you have ever sent was overconfident. **You cannot find that out any other way.**

## 1.3 T1 — four features that make claims learnable

Right now claims are comparable only by `module` and `grade`. Add four categorical fields — each a dropdown, each 10 seconds:

| Field | Values | Why it matters |
|---|---|---|
| `claim_type` | `physical_constant` · `vendor_spec` · `market_price` · `policy_rule` · `expert_estimate` · `derived` | Vendor specs and market prices fail in different ways. Fixed width factors cannot know that |
| `source_class` | `peer_reviewed` · `regulator` · `vendor_doc` · `news` · `expert_call` · `internal` | The strongest single predictor of whether a grade holds up |
| `domain` | `space` · `compute` · `energy` · `bio` · `hardware` | Enables per-domain calibration and per-domain packs |
| `geography` | `MY` · `ASEAN` · `global` | Malaysian prices and lead times diverge from global ones routinely. This is your edge |

**Do not add free-text fields.** Every text field is a session you don't have, and it doesn't compute.

## 1.4 T2 — the local corpora (2027, one partner at a time)

Ranked by value, and note that **all of it requires permission, not scraping**:

1. **One university's FYP archive** — titles, abstracts, supervisor, year. ~500–1,500 a year from a single faculty. Gives you: what technologies are being built *before* anyone publishes them, and a supply of demo cases.
2. **Grant awardee lists** — Cradle, MRANTI, 13MP Commercialisation Fund. Public winners only, with amounts. Gives you: what got funded, at what stage, in what domain.
3. **University spin-off register** — the ~450. Gives you: the pipeline of technologies seeking a commercial narrative, which is your customer list.
4. **Tender and procurement notices** — what institutions are actually buying.
5. **Supplier quotes** — the hardest and most valuable. Local prices for components, fabrication, testing. Nobody publishes these; every deep-tech founder needs them. **This is the data a competitor cannot get from the web.**

**The pattern:** Tier 2 arrives through relationships, which is exactly what your consulting and programmes already produce. Don't build a crawler (see §3.4).

## 1.5 T3 — public priors, collected as claims

Not datasets. **Claims.** Falcon 9 list price → `market_price`, grade B, source: SpaceX page. NREL record cell efficiency → `physical_constant`, grade A. Uptime Institute PUE survey → `vendor_doc`, grade C. TNB tariff schedule → `policy_rule`, grade A. GPU US$/FLOP → `market_price`, grade C.

Fifteen of these already exist in `data/claims/`. Keep going opportunistically — every one is reusable across every future assessment in that domain, which is exactly the 60% hours-reduction target.

## 1.6 What not to collect

| Don't | Why |
|---|---|
| Personal data, LinkedIn profiles, contacts | PDPA exposure; you sell to institutions, not individuals |
| Crunchbase, PitchBook, Harmonic bulk data | Licence prohibits redistribution; you'd be reselling it |
| Bulk patent dumps | You will never process them; 400 claims > 4 million rows |
| Social media, forums, reviews | Unverifiable, and grading them destroys the grade scale |
| Anything you would not put your name to in a client pack | The registry's value is that everything in it is graded |

---

# Part 2 — What engine to build

## 2.1 The honest framing: no model of your own

At two hours a week, with a few hundred claims, **training a model is not on the table and would not be defensible anyway**. A foundation model or fine-tune competes on data volume you don't have. What you have is:

- **a claim-level record with provenance** (rare),
- **stated intervals that can be scored** (rarer),
- **outcomes** (rarest).

That combination supports **calibration**, which is statistics, not deep learning. Concretely: scikit-learn, scipy, numpy — all already installed here. No torch, no GPUs, no training runs.

## 2.2 Ranked by value per hour

| # | What | Type | Hours | Why now |
|---|---|---|---|---|
| **1** | **Correlated Monte Carlo** — replace independent draws with rank correlation (Iman–Conover or a Gaussian copula) | algorithm | **6** | The current engine samples every claim independently, which is wrong whenever two inputs are linked. Launch cost and satellite cost move together; WACC and lifetime do too. Independent sampling understates the true spread, so your intervals are too tight in exactly the cases that matter |
| **2** | **Proper EVPI / VOI** — expected value of perfect information, not a one-at-a-time tornado | algorithm | **8** | `rankVoi` today moves one claim at a time and ranks the swing. That's a tornado, not a value of information, and a technical buyer will notice. EVPI = E[best outcome under perfect info] − E[best outcome now] |
| **3** | **Learned interval widths + conformal calibration** | ML-lite | **20** | Replaces the fixed `GRADE_WIDTH` {A .05, B .15, C .4, D 1.0} with widths learned per `claim_type` and `source_class`; then conformal prediction to report honest coverage. **Needs ~150 resolutions to be meaningful** — so it starts in 2027, and T0 starts now to feed it |
| **4** | **Grade suggestion classifier** | ML-lite | **15** | Source bundle → predicted grade, shipped as a pre-fill that a human confirms. Measured as agreement rate with your own grades. Nice, not urgent |
| **5** | **Claim extraction + your validator** | LLM + rules | **30** | An LLM proposes claims from a document; **your validator** enforces units, dimensional consistency, and magnitude sanity against registry priors. The validator is the IP. The LLM is a commodity |
| **6** | **Registry retrieval** — BM25 / full-text first | search | **10** | Gets ~80% of "what do we know about X" with SQLite FTS. Embeddings can wait; `torch` and `sentence-transformers` aren't installed and don't need to be |
| **7** | **Staleness / contradiction prediction** | ML-lite | 10 | Which claims will be superseded. Interesting, lowest value |

**Total for 1, 2, 6: 24 hours** — about twelve weekly sessions, and they improve every single pack.

## 2.3 Why 1 and 2 come before a second model

The product brief had you building a second L3 model at S11–S13. **Move it.** A second model is content — it makes the instrument cover another domain. Correlated Monte Carlo and proper EVPI are **correctness** — they change the answer on every domain you already cover, and they are the two things a technically sophisticated client will check.

A client who finds out your intervals assume independence will stop believing all of them. That is the single largest credibility risk in the product, and it costs six hours to remove.

## 2.4 The engine that is actually yours: the calibration loop

Not a model. A loop:

```
   claim graded  ──►  interval published  ──►  pack sent
                                                    │
                                                    ▼
                                            outcome observed
                                                    │
                                                    ▼
                                    was_inside_range recorded
                                                    │
                          ┌─────────────────────────┴──────────┐
                          ▼                                    ▼
              per-bucket coverage                   width adjustment
              (claim_type × source_class)          (too wide → narrow)
```

**The artefact this creates is the sentence that sells everything else:**

> *"Across 214 graded claims in Malaysian and Indonesian deep tech, our 90% intervals contained the eventual truth 87% of the time. For vendor-supplied specifications our A-grade claims held 71% of the time, which is why we now grade vendor documents as C by default."*

No consultancy can say that about itself. No platform can say it without a registry. **That is the moat, and it is a publishing strategy as much as a technical one** — which is exactly the "named through the artefacts" answer you gave earlier. One paper, one public coverage table per year, your name on it.

## 2.5 What not to build

Your own LLM · a fine-tune · an embedding model · an agent swarm · a RAG chatbot · an "AI analyst" that writes the pack unattended. Each is a year of work at 2h/week, competes where you have no advantage, and none of them produces the one asset you *can* own.

---

# Part 3 — What harness to build

## 3.1 Reuse what works

Your BankBench harness is already the right architecture: `@task` functions, a `MemoryDataset` loaded from JSON, a custom `@scorer` with proper metrics, run via `inspect eval`, logs viewable in `inspect view`. Substrate's harness should be the same shape, so the muscle memory transfers and one skill serves two products.

**One important separation:** the **deterministic core stays TypeScript** (claims, models, MC, VOI — tested with `bun test`). The **statistical and LLM layer lives in Python** (Inspect). They meet at a JSON contract:

```
claims.json  ──►  [TS engine]  ──►  { p05, p50, p95, voi: [...], samples }
```

The harness consumes that JSON, so it scores *your real engine* rather than a Python reimplementation of it. Never maintain two engines.

## 3.2 Layout

```
substrate/
  app/                          # product — TypeScript, Astro, bun test
  harness/                      # measurement — Python, Inspect AI
    substrate_harness/
      tasks/
        calibrate.py            # @task interval_calibration
        grade.py                # @task grade_from_sources
        extract.py              # @task extract_claims
      scorers/
        intervals.py            # coverage, winkler, pinball
        grades.py               # exact, within_one, quadratic weighted kappa
        extraction.py           # field-level F1
      datasets/
        claims_gold.json        # resolved claims — the gold set
        extraction_gold.json    # documents → claims
      engine_bridge.py          # shells out to the TS engine, parses JSON
    run.sh
```

## 3.3 Three tasks, and what each scores

**Task 1 — `interval_calibration` (the one that matters).**

Input: a claim, without its contest range. Outputs to compare: (a) the fixed `GRADE_WIDTH` heuristic, (b) a plain LLM asked for a range, (c) your engine's interval.

| Scorer | What it measures |
|---|---|
| **Coverage** | Empirical % of truths that fell inside the emitted 90% interval. Target ≈ 90%. Under 80% = overconfident |
| **Mean width** | Sharpness. Narrow is only good if coverage holds |
| **Winkler / interval score** | Proper scoring rule combining both. The one number to report |
| **Pinball loss** | Quantile-level accuracy, for diagnosing which tail is wrong |

This gives you a **head-to-head table that is publishable**: heuristic vs LLM vs calibrated engine. My strong expectation is that the plain LLM is overconfident and badly calibrated, and that this table is the best sales document you will ever own.

**Task 2 — `grade_from_sources`.** Source bundle → grade. Score exact agreement, within-one agreement, and quadratic weighted kappa (grades are ordinal, so accuracy alone is misleading). This measures whether grade suggestions are safe to pre-fill.

**Task 3 — `extract_claims`.** Document → claims. Field-level F1: value within tolerance, unit exact, range overlap, statement similarity. Run it against LLM-only extraction vs LLM+validator to prove the validator earns its place.

## 3.4 The gold set, and the rule that makes the harness matter

**The gold set is built from resolutions, not from curation.** Every claim that resolves enters `claims_gold.json`. No hand-picking, no exclusions for awkward cases — that's how benchmarks get gamed, including by their own authors.

**Twenty claims is enough to start.** Coverage estimates are noisy at that size (a 90% target could show anything from 75% to 100%), so report intervals on your estimates, not just point values, and bucket only when a bucket has ≥30 claims.

**The rule:**

> Any change to the grade rubric, the width factors, or the engine must be run through the harness, and must not reduce Winkler score on the gold set. CI fails otherwise.

That single rule is the difference between a tool and a standard. It is also the reason a client can trust the number in the pack: not because you say it is calibrated, but because there is a test that says so.

## 3.5 Practical notes

- `inspect_ai` is **not installed in this workspace** — install it in a venv (`python3 -m venv /workspace/.venv-inspect`), not system-wide.
- `bun` is **not installed here** either, though the repo's `test` script uses it. Either install bun under `/workspace/.boxcompute/tools` or move the test script to `node --test`. **Decide at S1**, because a test runner that doesn't run is worse than no tests.
- `sklearn`, `numpy`, `scipy`, `pandas` are present. `torch` and `sentence-transformers` are not, and you don't need them for anything in Part 2.
- Keep the harness **off the critical path**: it runs on your laptop or in CI, never in the deployed product.

---

# Part 4 — Revised session map (2 hours a week)

Changes from the product brief: **the engine work moves forward (S8–S10), the harness gets a block (S11–S13), and the second L3 model moves to the parking lot.** Reasoning: correctness before content, and the harness has to exist before the calibration data gets interesting.

| # | Session | Exit |
|---|---|---|
| S1 | Schema v1.1: `assessment`, `entered_by`, `graded_at`, `resolution`, plus the four T1 features. ADR-001. Decide test runner | `bun test` (or `node --test`) green; 15 claims backfilled |
| S2 | `claim:new` intake CLI, including the resolution-capture path | Three claims entered in <10 min |
| S3 | `/registry` table: grade chips, stale flags, filters, audit banner | Deployed, correct |
| S4 | Assessment grouping + instrument scoped by assessment | One assessment, own tornado |
| S5 | Pack: **engineering** | Replaces a hand-written table |
| S6 | Pack: **investor** (headline, p05/p50/p95, top-3 VOI, what-would-change-our-mind) | Sendable unedited |
| S7 | Pack: **procurer** + print CSS → PDF | One PDF end-to-end |
| **S8** | **Engine JSON contract**: `claims.json` → engine → `{p05,p50,p95,voi}`, stable schema | One command, documented output |
| **S9** | **Correlated Monte Carlo** (Iman–Conover) with a correlation input | Spread widens where claims are linked; tests green |
| **S10** | **Proper EVPI replacing the tornado ranking** | Ranked list with EVPI values; explainable in one paragraph |
| **S11** | Harness skeleton: Inspect venv, `claims_gold.json` with the first resolved claims, `run.sh` | `inspect eval` runs and logs |
| **S12** | `interval_calibration` task + coverage, width, Winkler scorers | Head-to-head: heuristic vs LLM vs engine |
| **S13** | CI gate: fail on Winkler regression | Red build on a deliberately worse rubric |
| S14 | `hours_spent` + `/metrics` | Two assessments with real hours |
| S15 | Deposit compliance banner | Zero violations on a clean assessment |
| S16 | Registry search (BM25 / SQLite FTS) | "What do we know about X" across 40+ claims |
| S17–S20 | Client link, `restricted` enforcement, static bundle, v1 release | One paying client |

**Parked:** second L3 model · extraction pipeline · grade classifier · staleness prediction · embeddings.

---

# Part 5 — Effort, and what to cut when behind

| Work | Hours | Cut first? |
|---|---|---|
| Schema + intake + registry (S1–S3) | 10 | Never |
| Three packs (S5–S7) | 12 | Keep two, drop procurer |
| Correlated MC + EVPI (S9–S10) | 14 | Never — it's correctness |
| Harness + calibration task (S11–S12) | 12 | Keep task 1 only; drop grade and extract tasks |
| Metrics + search (S14–S16) | 8 | Drop search; keep hours |
| Client surface (S17–S19) | 8 | Keep one link only |
| **Total to v1** | **~64 h** | ≈ 8 months at 2h/week |

**If you are behind, cut in this order:** third pack → registry search → second and third harness tasks → client bundle. **Never cut:** resolution capture, correlated MC, the interval calibration task. Those three are the entire defensible position.

---

# Part 6 — Unverified

- **Coverage estimates at n=20 are almost meaningless** (a 90% target could plausibly show 75–100%). Report confidence intervals, and don't publish a coverage claim until ~100 resolutions.
- **Conformal prediction assumes exchangeability.** Your claims are heterogeneous, so pooled conformal guarantees will be optimistic. Use per-bucket (Mondrian) conformal by `claim_type`, and describe results as empirical coverage, not guaranteed coverage. Overclaiming here would be the one error that costs you credibility with the exact audience you want.
- **Iman–Conover needs a correlation matrix you don't have yet.** Start with three hand-set rank correlations per domain (e.g. launch cost ↔ satellite cost 0.6), recorded as claims so they can be revised.
- **The head-to-head against a plain LLM is an expectation, not a result.** It is possible a good model with a good prompt calibrates well. Run it before building the pitch around it.
- **Inspect AI licensing and version drift** — you've used it, but pin the version in the harness README.
- **T2 data access** is entirely unconfirmed: no university has agreed to share an FYP archive, and PDPA/student-consent questions are unresolved. Do not plan revenue around it.
