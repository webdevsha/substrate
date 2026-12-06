# 04 — Collection design (to run only if approved)

**Status: design only. No script built, no request made.**

---

## First: right-size the tool

| Approach | Effort | Risk | Right for |
|---|---|---|---|
| **A. Manual capture into `ledgers/`** | ~4 h | ~0 | One subject. **Recommended.** |
| **B. Politely-fetched, allowlisted pages → local snapshot → extract** | ~1 day | Low, if allowlist enforced | 5–15 individual pages: his site, a podcast page, a registry PDF |
| **C. Full crawler + queue + scheduler** | 3–5 days | High (scope creep, robots edge cases, rate-limit fights) | Never for one person |
| **D. Productised "Partner Radar"** for all future partners | 5–8 days | Medium | Only if the user decides this is a recurring need |

**Recommendation: A + B.** Build C/D only on an explicit decision that this is a repeatable
capability. A crawler aimed at a single friend is disproportionate engineering *and*
disproportionate risk.

---

## If we run B: the politeness contract (enforced in code, not by discipline)

Compliant behaviour must be the **default**, not a flag someone remembers to set.

```
ALLOWLIST = [                        # deny-by-default; nothing else is ever fetched
  "<his-site-domain>",               # filled in at Phase 2
  "ameu.substack.com",
  "anchor.fm",
  "feeds.transistor.fm",
  "web.archive.org",
]
DENYLIST  = ["linkedin.com","facebook.com","instagram.com","x.com","twitter.com",
             "tiktok.com","wa.me","t.me"]          # hard-blocked even if allowlisted by mistake

UA            = "ApheliaPartnerResearch/0.1 (+contact:<email>; one-off; robots-compliant)"
ROBOTS        = RFC 9309 via urllib.robotparser; re-read per host, honour Crawl-delay
DELAY         = max(2.0s, Crawl-delay) per host
CONCURRENCY   = 1 per host, 2 total
PAGE_BUDGET   = 60 per run, hard stop
SIZE_CAP      = 3 MB per response, no auto-follow of binary/large media
STATUS_HANDLING = 403/401/451 → STOP that host permanently, log "blocked", never retry
                  429         → exponential backoff, then abandon (do not retry aggressively)
RETRY_MAX     = 2 for 5xx only
NO cookies, NO auth headers, NO proxy rotation, NO UA spoofing, NO JS challenge solving
```

Two additional rules that are easy to forget:
- Honour `<meta name="robots">` and `rel="nofollow"` on-page, not just `/robots.txt`.
- If a page renders meaningfully different content only via JS, **do not** escalate to a headless
  browser to defeat that. Take the server-rendered version or skip the page.

---

## Provenance pipeline (the actual value)

```
fetch → raw snapshot (sha256 addressed) → main-text extract (trafilatura/readability)
      → claim candidates (LLM, must return exact quote + span)
      → schema validation → human review → ledger row → brief
```

Non-negotiables:
1. **Raw snapshot kept** for each fetch (`raw/<sha256>.html` + `.meta.json` with url, status,
   fetched_at, content_length). Deleted at day 90.
2. **Every claim carries a verbatim quote.** If the extractor can't produce a quote, the claim is
   discarded — not paraphrased.
3. **`claim_type`** is mandatory: `fact` (source says it plainly) vs `inference` (we concluded it)
   vs `hypothesis` (to test). The brief renders inferences in a visually distinct way.
4. **No claim merging across name variants** without an entity-resolution decision (see `05`).
5. LLM use is extraction/summarisation only, over pages we lawfully fetched; no page content goes
   to a third-party tool that trains on inputs.

---

## Storage layout

```
aphelia-haafiz/
  raw/<sha256>.html, .meta.json        # 90-day life
  ledgers/sources.csv                  # what we touched, when, result
  ledgers/evidence.csv                 # claim + quote + provenance
  ledgers/entities.csv                 # resolved identity records
  brief/capability-brief-v0.md         # the only long-lived artefact
```

SQLite is optional; at this volume, CSV is more useful because you can eyeball it and diff it.

---

## Kill switches and the deletion path

- `--dry-run` prints the fetch plan (URLs, robots verdicts, budget) and fetches nothing. **Always
  run this first.**
- A single `BUDGET_EXCEEDED`/`BLOCKED` stop condition halts the run; it never "tries one more".
- **Subject deletion** — one command that (a) deletes `raw/*`, (b) deletes his rows from
  `evidence.csv` and `entities.csv`, (c) leaves a tombstone line `deleted_on=<date>, reason=`.
  We should be willing to run this the day he asks, and say so out loud in the meeting.
- Retention cron: `find raw -mtime +90 -delete`.

---

## What we capture *for* each page (keeps us honest)

| Field | Example |
|---|---|
| `what_it_is` | "his services page, 2026-12 snapshot" |
| `yields` | IR-1, IR-2 |
| `quote` | verbatim, ≤300 chars |
| `claim_type` | fact / inference / hypothesis |
| `confidence` | 0.0–1.0 |
| `pii_flag` | y/n — any `y` requires a reason to keep, default delete |
| `keep_until` | fetched_at + 90d |
