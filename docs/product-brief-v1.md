# 11 — Substrate product brief v1

**Build brief** · 6 December 2026 · *Two hours a week. Consulting and programmes take the rest.*

---

## 0. The brief in one page

**What it is.** Substrate grades the numbers in a deep-tech case, propagates their uncertainty into an output, tells you which unknown is most worth resolving, and remembers every answer so the next case is cheaper.

**Who uses it.** You two, on every paid engagement. Later, clients read the packs and query the registry.

**The constraint that shapes everything.** **Two hours a week, both present, one session.** That is ~100 hours a year, and it means:

- No rewrites. Extend the dormant code.
- No infrastructure. Git is the database.
- No session that doesn't ship.
- The product must be **fed by consulting at zero marginal hours**, or it will starve. §9 is the mechanism.

**The one metric.** Hours per assessment must fall **60% by the tenth assessment in a domain**. Nothing else about this product matters if that doesn't happen.

**Decision already made, do not revisit.** The claim is the atomic object. Everything is a producer or consumer of claims.

---

## 1. What already exists (audit before you build)

| Layer | File | State | Verdict |
|---|---|---|---|
| **L1 schema** | `app/src/lib/l1-claims/schema.ts` | `Claim` interface, `validateClaim`, `GRADE_WIDTH`, per-grade staleness thresholds (A 24mo → D 3mo) | **Keep as is.** This is the product |
| **L1 store** | `app/src/lib/l1-claims/store.ts` | Build-time load of `/data/claims/*.json` via `import.meta.glob`, `auditClaims()` | **Keep.** Git history *is* version lineage |
| **L1 data** | `data/claims/*.json` | 15 claims — 8 SBSP, 7 compute | Keep; this is your seed registry |
| **L2 extraction** | `app/src/lib/l2-extraction/index.ts` | 22 lines, stub | **Build last.** Buy retrieval (§6, S8) |
| **L3 models** | `app/src/lib/l3-models/sbsp.ts` | Pure function, typed params, `DEFAULT_PARAMS`, fixtures in `.test.ts` | **Keep.** This is the extension pattern |
| **L4 uncertainty** | `app/src/lib/l4-uncertainty/engine.ts` | `claimInterval`, `sampleClaim`, `rankVoi` (one-at-a-time tornado as poor-man's VOI), `monteCarlo(n=5000)` → p05/p50/p95. Tested | **Keep. This is the moat** |
| **L5 forecasting** | `app/src/lib/l5-forecasting/index.ts` | 19 lines, stub | **Park.** Not v1 |
| **L6 orchestration** | `app/src/lib/l6-orchestration/index.ts` | 7 lines, stub | **Park.** Not v1 |
| **L7 views** | `app/src/lib/l7-views/index.ts` | `VIEWS` registry, two entries | Keep the idea, replace the list |
| **Binding** | `app/src/pages/app/claims.json.ts` | Serialises active+public claims into the dashboard's parameter shape | **Keep.** The instrument already reads from the substrate |
| **Instrument** | static at `/app` | 6 stages, live | **Freeze.** Don't redesign it this year |
| **Runtime** | Astro 5, `bun test`, wrangler pages | Working | **Keep. No new stack** |

**Conclusion:** you are not rebuilding. You are adding a **write path**, a **read registry**, an **assessment grouping**, and an **export pack** to a skeleton that is already correctly shaped. That is roughly 50 hours of work, not 500.

---

## 2. Architecture decisions (frozen — write these into `docs/adr/001-core.md`)

| # | Decision | Why | Cost of reversing |
|---|---|---|---|
| **A1** | **Git is the database.** Claims are JSON files; a PR is a version. No DB until ~500 claims | Zero infra, zero ops, and two people at 2h/week cannot run a database. The existing `store.ts` already assumes this | Low while under 500 claims |
| **A2** | **Build-time load, static deploy.** No server, no API (except one corroboration endpoint) | Wrangler static hosting already works. A server is a pager you don't want | Low |
| **A3** | **Single tenant. No auth.** One shared password on a client link | You have no self-serve users. Auth would eat 20% of your annual hours for zero revenue | Low |
| **A4** | **Human grading gate, always.** No claim enters the registry ungraded | Ungraded claims are the failure mode that destroys trust. The gate *is* the product | High — never reverse |
| **A5** | **One L3 model per vertical**, pure function with fixtures | The SBSP model proves the pattern. Models are cheap; data is not | Low |
| **A6** | **The export is a by-product; the deposit is the product** | A pack that doesn't deposit claims is a consultancy with a nicer font | High — never reverse |

---

## 3. Data model v1.1 — the only schema change

Additive only. Three fields, one of them important.

```ts
export interface Claim {
  // ... everything already in schema.ts, unchanged ...
  assessment: string;      // NEW — slug of the engagement that produced it, e.g. "2026-12-bank-bms"
  entered_by?: "R" | "S";  // NEW — who graded it (accountability + calibration later)
  graded_at?: string;      // NEW — ISO date; distinct from last_reviewed
}
```

Why `assessment` and not reuse `module`: `module` is the *domain* (`sbsp`, `compute`), `assessment` is the *job*. You need both — "show me every claim from the Acme engagement" and "show me every claim about irradiance" are different questions and both get asked.

**Do not add anything else in v1.** Every extra field is a session you don't have.

---

## 4. The four surfaces (and nothing else)

**S1 · Intake** — enter a technology, produce graded claims.
Minimum: a CLI (`bun run claim:new`) that asks for id, statement, value, unit, grade, contest range, why contested, source URL, assessment slug; validates; writes the JSON. A form is a later luxury.
*Exit test: three claims from a real technology entered in under ten minutes.*

**S2 · Registry** — read everything you know.
Minimum: a table of claims with grade chips, stale flags, module and assessment filters, and the source count. Plus `auditClaims()` output surfaced as a banner (invalid, stale, restricted).
*Exit test: you answer "what do we know about WACC, and how sure are we" in one screen.*

**S3 · Instrument** — propagate to an output.
Already built. Keep it. Only change: let it take an `assessment` parameter so the tornado is scoped to one engagement rather than all claims.

**S4 · Pack** — one assessment, three renderings.
Engineering (claim table + ranges + tornado) · Investor (headline, p05/p50/p95, top-3 VOI, "what would change our mind") · Procurer (spec ranges, supply-chain seams, open questions). Print CSS to PDF is enough; no design system.

---

## 5. Map A — capability map

```
L7  PACK · 3 renderings                    ○ to build   (S5–S7)
    ─────────────────────────────────────
L6  orchestration / agents                 ✕ park
    ─────────────────────────────────────
L5  forecasting                            ✕ park
    ─────────────────────────────────────
L4  uncertainty: grades → MC → VOI         ● works      (keep, scope to assessment)
    ─────────────────────────────────────
L3  model registry: SBSP                   ● works      (+1 model, S11–12)
    ─────────────────────────────────────
L2  extraction & corroboration             ◐ stub       (S8–S10, buy retrieval)
    ─────────────────────────────────────
L1  claim substrate: schema, store, audit  ● works      (+3 additive fields, S1)
    ─────────────────────────────────────
    intake (write path)                    ○ MISSING    (S2)  ← the real gap
    registry (read view)                   ○ MISSING    (S3)  ← the real gap
    assessment grouping                    ○ MISSING    (S4)  ← the real gap
```

**The dormant project's actual gap is not intelligence. It is write, read and group.** Three small things, all unglamorous, all necessary before L2 or L5 matter.

---

## 6. Map B — the 26-session release map

Two hours a week. Each session ships. If a session overruns, the next session finishes it — never two open fronts.

### Block 1 · Foundations (S1–S3) — *can you enter a claim in ten minutes?*

| # | Session | Exit criterion |
|---|---|---|
| S1 | Schema v1.1: add `assessment`, `entered_by`, `graded_at`; update `validateClaim` and tests; write ADR-001 | `bun test` green; all 15 existing claims backfilled with an assessment slug |
| S2 | `claim:new` intake CLI with validation, id convention, and slug check | Three real claims entered in <10 min |
| S3 | `/registry` read-only: table, grade chips, stale flags, filters, audit banner | Deployed; correct on all 15 claims |

**Gate A:** if entering a technology's full claim set still takes more than 30 minutes, stop and fix intake. Nothing downstream matters if intake is slow.

### Block 2 · The pack (S4–S7) — *does it replace a hand-written deliverable?*

| # | Session | Exit criterion |
|---|---|---|
| S4 | Assessment grouping: `/a/[slug]` page + instrument scoped by assessment | One assessment shows its own claims and its own tornado |
| S5 | Pack: **engineering** rendering | Matches what you'd have written by hand, minus prose |
| S6 | Pack: **investor** rendering (headline, p05/p50/p95, top-3 VOI, what-would-change-our-mind) | You would send this to a client without editing it |
| S7 | Pack: **procurer** rendering + print CSS → PDF | One PDF generated end-to-end from a live assessment |

**Gate B:** if you still write the client report by hand after S7, the pack is scoped wrong. Fix the pack, don't add features.

### Block 3 · Corroboration (S8–S10) — *buy it, don't build it*

| # | Session | Exit criterion |
|---|---|---|
| S8 | `/api/corroborate?claim=` → 5 candidate sources via Exa search (US$4/1k), no LLM | Returns usable sources for three different claims |
| S9 | Candidate claims: results create **D-grade** claims in a review queue; human grades or discards | One real claim corroborated end-to-end and graded up |
| S10 | Staleness view: `/registry?stale=1` + a monthly reminder line in the README | You can see what has expired and what it would cost to refresh |

**Do not** integrate Crunchbase, PitchBook or Harmonic. They prohibit redistribution and you would be selling the output.

### Block 4 · The second model (S11–S13) — *prove the pattern generalises*

| # | Session | Exit criterion |
|---|---|---|
| S11 | Model #2 as a pure function + fixtures (candidates: PUE/cooling economics, battery US$/kWh pack, or compute $/token) | Tests green; parameters bound to claim ids |
| S12 | Model #2 wired into the instrument and the pack | One assessment run entirely on model #2 |
| S13 | Model picker in the instrument | Selecting a model changes params, outputs and tornado |

**Gate C:** has hours per assessment fallen **30%** versus the first assessment? If not, the registry is not working — stop building and raise your price.

### Block 5 · Instrumentation (S14–S16) — *measure the only number that matters*

| # | Session | Exit criterion |
|---|---|---|
| S14 | `hours_spent` captured at assessment close-out; `/metrics` page: hours/assessment, claims/assessment, grade mix | Two assessments visible with real hours |
| S15 | Deposit compliance: flag assessments with zero claims, or claims with no source | Banner shows zero violations on a clean assessment |
| S16 | Registry text search: "what do we know about X" | One query across 40+ claims returns a useful answer |

### Block 6 · Client surface (S17–S20) — *can someone pay for this?*

| # | Session | Exit criterion |
|---|---|---|
| S17 | Read-only client link to one assessment, shared password | A client opens a pack without an account |
| S18 | `access: restricted` enforced end-to-end | Restricted claims never appear in a client link |
| S19 | Static HTML bundle export (zip) for clients who won't log in | One zip delivered and opened by a real client |
| S20 | v1 release: README, ADRs, one-page "what this is", pricing note | A stranger can run it from the README |

**Gate D:** one client paying for access — pack or registry — at any price. If nobody will pay for access, the registry is a cost centre and you should sell assessments only.

**S21–S26 are deliberately unallocated.** If you are on schedule at S20 you are ahead of everyone; use the slack for whatever the first three clients actually asked for.

---

## 7. Map C — the data flow, and the deposit rule

```
   PAID ENGAGEMENT                         SPRINT / PROGRAMME
   (consulting — the hours you already     (the events you already run)
    bill for)
          │                                        │
          │ 30-min close-out (§9)                  │ 1 hour after the room
          ▼                                        ▼
   ┌─────────────────────── INTAKE (S2) ───────────────────────┐
   │  graded claims + sources + contest ranges + assessment     │
   └───────────────────────────┬───────────────────────────────┘
                               ▼
                    L1 REGISTRY  (/data/claims/*.json)
                               │
              ┌────────────────┼─────────────────┐
              ▼                ▼                 ▼
        L3 model          L4 MC + VOI       /registry read
              │                │                 │
              └────────┬───────┘                 │
                       ▼                         ▼
                 PACK (S5–S7)              "what do we know"
                       │                         │
                       ▼                         ▼
             client deliverable          next engagement starts
             (revenue)                   pre-loaded (margin)
```

**The rule, in one line:** every engagement and every event ends with graded claims in the registry, or it did not happen.

**The compounding, stated as arithmetic:** assessment #1 of a technology costs ~20 hours; #5 in the same domain should cost 6–8, because six of its nine claims already exist. That gap is the entire business model and it is measurable from S14.

---

## 8. Map D — the scope perimeter

**In v1:** claim schema · intake CLI · registry table · assessment grouping · three pack renderings · PDF export · Exa corroboration (candidates only) · staleness view · hours metric · text search · one client link · static bundle.

**Out of v1, explicitly, with the reason:**

| Out | Why |
|---|---|
| User accounts, billing, org management | No self-serve users. Invoices are manual |
| A crawler | Buy retrieval. Exa at US$4/1k is cheaper than your evenings |
| Chat interface | You are not competing with ChatGPT. The structure is the value |
| Autonomous agents that grade | The human gate is the product. Ungraded output destroys trust |
| Multi-tenancy | Premature by a year |
| Own model or fine-tune | The moat is the corpus and VOI logic, not weights |
| Redesign of `/app` | It works. Aesthetic work at 2h/week is theft from intake |
| L5 forecasting | Real, but not until three clients pay |
| Mobile | Nobody has asked |

---

## 9. The consulting → product handshake (the part that makes 2h/week work)

Two hours a week cannot build a product *and* populate it. So population must cost **30 minutes, after a paid engagement you already did**:

**The close-out ritual — 5 fields, 15 minutes, no exceptions:**

1. Which claims did this engagement *confirm*, *correct*, or *create*?
2. For each: value, unit, grade, contest range, one source.
3. One `why_contested` sentence per claim (this is the sentence that sells the next engagement).
4. Hours spent, total.
5. Anything you'd have got wrong without the instrument.

Enter them at S2's CLI. Ten engaged claims per engagement is the target; three is acceptable.

**Events version:** one hour after each sprint, convert the room's three most interesting technologies into claim trees. That hour pays for itself twice — demo material for the next sprint, and deposits for the registry.

If the close-out doesn't happen within 48 hours of delivery, it never happens. Put it in the invoice workflow, not in your intentions.

---

## 10. Definition of done for v1

- [ ] A new technology can be assessed end-to-end without editing code
- [ ] A pack PDF can be generated and sent unedited
- [ ] Every claim is graded, sourced, and has a contest range
- [ ] The registry answers "what do we know about X" in one search
- [ ] Hours per assessment is tracked and visibly falling
- [ ] A client can read a pack through a password-protected link
- [ ] `bun test` green; README lets a stranger run it
- [ ] Three paid engagements have passed through the system

---

## 11. Backlog parking lot (write ideas here, don't build them)

Deferred deliberately, so they stop interrupting sessions: FYP ingestion pipeline · university partner registry · grade calibration from hindsight · correlated Monte Carlo · event-shock models (L5) · Procurer-mode tender library · bilingual (BM) claim statements · public registry extracts as marketing · API for partners · second tenant.

Revisit at S20, not before.

---

## 12. Map E — risks and kill criteria

| Risk | Signal | Response |
|---|---|---|
| **Scope creep at 2h/week** | A session ends with nothing deployed | Revert to the last green commit; pick the next session from Map B, not from inspiration |
| **The registry stays empty** | Under 5 claims added per engagement | The close-out ritual is the fix, not the software |
| **Pack doesn't replace the report** | You still hand-write deliverables after S7 | Cut renderings, not claims. One excellent investor pack beats three thin ones |
| **Retrieval costs creep** | API spend > RM200/month | Cache results as claims; you should be re-reading the registry, not the web |
| **Two-person divergence** | Conflicting edits in one week | One 30-min schema review weekly; never both in the same file |
| **Nobody pays for access** | Gate D fails | Keep the instrument internal, sell assessments. That is a fine business — just a smaller one |

**Hard kill:** if by S13 hours per assessment have not fallen 30%, stop building. Sell the service at a higher price and keep the instrument as your private edge. That outcome is worth more than a half-built platform you maintain for free.

---

## 13. Open questions before S1

1. **Who owns the repo and the data?** The architecture already names "R's IP boundary" and `access: restricted` exists for exactly this. Settle it in writing before the first new claim — it is the only decision here that is genuinely hard to undo.
2. **Is the client-facing brand Substrate or the Deeptech Initiative?** Pick one, because the pack footer is a session's worth of rework.
3. **Which vertical gets model #2** — compute or energy storage? Choose the one your next paid engagement is in, not the one that's more interesting.
