# 05 — Data model & entity resolution

## Why this file exists

The first thing the light public check surfaced is the thing that most often corrupts this kind of
work: **the name is ambiguous.**

Observed in the wild, unverified:

| Variant | Where seen | Note |
|---|---|---|
| "Haafiz Noordin" | podcast/event copy (AMEU *EConversations* ep. 2, 2021) | "management consultant from PwC… Finance, Strategy and Sustainability" |
| "Mohammad Haafiz Nordin" | a LinkedIn public profile | Overlapping content (Islamic social finance, waqf/zakat/takaful, fintech) — **probable same person, unconfirmed** |
| Same spelling, different person | e.g. a Teach For Malaysia finance-consultant profile | **Possible collision** — must not be merged |

Consequence: any fact we assemble must be tied to an **entity decision with a confidence level**,
and the final call is his. A brief built on a merged identity is worse than no brief — it's
confidently wrong in front of the person who knows the truth.

---

## Core entities

```
subject        (the person)            id, canonical_name, aliases[], confirm_status
organisation   (firm/entity)           name, type[employer|client|venture|partner], ssm_no?
engagement     (a piece of his work)   org_id, role, period, sector, scope_summary
offering       (what he sells)         name, deliverable, duration, price_signal, ip_owner
capability     (a skill/method)        name, evidence_strength, certification?
artifact       (a public source doc)   url, retrieved_at, sha256, quoteable
claim          (an assertion)          entity, predicate, value, claim_type, confidence, artifact_id
```

Relationships: `subject —(has_role_in)→ organisation —(has)→ engagement`;
`subject —(offers)→ offering —(requires)→ capability`;
`claim —(evidenced_by)→ artifact`.

---

## Entity resolution rules

1. **Never auto-merge.** A merge requires: one shared strong identifier (same profile URL, same
   employer + period, or his confirmation) **plus** one supporting signal (topic overlap, location,
   co-appearance).
2. **Score, then show your work.** `confidence = f(shared_identifier, topic_overlap, location,
   co_appearance)`. Store the components, not just the number.
3. **Two-spelling default:** treat "Noordin"/"Nordin"/"Nur" variants as `alias`, not as different
   people — but only assert sameness after confirmation.
4. **Collision quarantine:** if two candidate profiles can't be separated, keep **neither one's**
   details in the brief; list them under "unresolved" with both URLs. Wrong-but-confident is the
   only truly unacceptable outcome.
5. **His confirmation outranks every inference**, permanently, and is logged with a date.

---

## Minimal schema (SQLite flavour, if we ever move past CSV)

```sql
CREATE TABLE subject (
  id            TEXT PRIMARY KEY,
  canonical_name TEXT NOT NULL,
  aliases       TEXT,              -- JSON array
  confirm_status TEXT CHECK(confirm_status IN ('unconfirmed','he_confirmed','he_corrected')),
  confirmed_on  TEXT
);

CREATE TABLE artifact (
  id           TEXT PRIMARY KEY,
  url          TEXT NOT NULL,
  title        TEXT,
  retrieved_at TEXT NOT NULL,
  sha256       TEXT,
  pii_flag     INTEGER DEFAULT 0,
  keep_until   TEXT
);

CREATE TABLE claim (
  id           INTEGER PRIMARY KEY,
  subject_id   TEXT REFERENCES subject(id),
  predicate    TEXT NOT NULL,      -- e.g. 'offering_name', 'day_rate', 'employer'
  value        TEXT NOT NULL,
  quote        TEXT NOT NULL,      -- verbatim, <=300 chars
  claim_type   TEXT CHECK(claim_type IN ('fact','inference','hypothesis')),
  confidence   REAL CHECK(confidence BETWEEN 0 AND 1),
  artifact_id  TEXT REFERENCES artifact(id),
  ir_ref       TEXT,               -- 'IR-1' etc.
  UNIQUE(predicate, value, artifact_id)
);

CREATE TABLE offering (
  id            TEXT PRIMARY KEY,
  name          TEXT NOT NULL,
  deliverable   TEXT,
  duration_days INTEGER,
  price_signal  REAL,
  price_basis   TEXT,              -- 'day_rate'|'fixed_fee'|'retainer'|'public_award'
  ip_owner      TEXT,              -- 'his'|'aphelia'|'joint'|'unknown'  <-- matters at contract
  source_claim  INTEGER REFERENCES claim(id)
);
```

---

## Ledger contract (CSV column definitions)

`ledgers/sources.csv`
`source_id, url, ir_targets, method(ASK|MANUAL|FEED|POLITE|LICENSED|OFFICIAL), robots_verdict, status_code, fetched_at, bytes, blocked_reason, logged_by, notes`

`ledgers/evidence.csv`
`claim_id, subject_id, ir_ref, predicate, value, quote, claim_type, confidence, artifact_url, retrieved_at, logged_by, superseded_by`

`ledgers/entities.csv`
`candidate_id, name_variant, url, shared_identifier, topic_overlap, location, co_appearance, score, decision(MERGE|SPLIT|QUARANTINE), decided_by, decided_on`

---

## Anti-patterns we will not commit

- Writing a sentence in the brief that has no `claim_id` behind it.
- Letting a hypothesis ("he's probably aiming at GLC clients") age into a fact because it got
  copy-pasted a few times.
- Averaging two conflicting price anchors into one number. Show both, with sources.
- Storing full article text "in case we need it later". Quote + link + date.
