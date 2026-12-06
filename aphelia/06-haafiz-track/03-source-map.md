# 03 — Source map

For each source: what it yields, the **compliant** method, the gate, priority.
Priority: **P0** = do before the meeting · **P1** = do before the meeting if cheap · **P2** = only if a gap remains · **P3** = skip.

> Method legend — **ASK** = from him directly · **MANUAL** = a human reads a public page and types
> notes, no automation · **FEED** = official RSS / public API · **POLITE** = allowlisted domain,
> robots.txt obeyed, ≥2 s delay, identified UA · **LICENSED** = paid API intended for the purpose ·
> **OFFICIAL** = government/registry database, paid or free, used as intended.

---

## Tier A — ask him (do this first, always)

| Source | Yields | Method | Gate | Pri |
|---|---|---|---|---|
| A direct message + one 45-min call | IR-1,2,4,5,8,9,10,12 — most of the set | ASK | None. Send it before any desk research; it also inoculates us on the transparency question | **P0** |
| His own deck / capability statement / rate card, if he offers | IR-1,2,5 | ASK | He shares it, under a simple mutual-NDA framing | **P0** |
| Mutual contacts / reference check | IR-6,7,9,10 | ASK (with his blessing) | Ask him who to talk to — never go around him | **P1** |

## Tier B — public, free, clean

| Source | Yields | Method | Gate | Pri |
|---|---|---|---|---|
| His LinkedIn **public** profile (headline, About, roles, dates) | IR-1,3,6,11 | MANUAL, logged out | **No automation.** ToS prohibits scraping; we read by eye and type the note | P0 |
| His own website / newsletter / blog | IR-1,3,11,12 | POLITE (sitemap + `robots.txt`, 1 concurrent, 2 s delay, ≤40 pages) | Respect `noindex`; no forms; no member areas | P0 |
| Podcast appearances — e.g. AMEU *EConversations* ep. 2 (Substack/Anchor RSS, YouTube) | IR-3,11,12 | FEED + YouTube Data API v3 captions (quota-bounded) | Official RSS/API only. Store ≤3 short quotes per episode, not transcripts | P0 |
| Speaker / conference bios (regional fintech, space, sustainability, Khazanah-type forums) | IR-1,11 | MANUAL or POLITE | Public bio pages only | P1 |
| Career-cohort / programme pages ("Catalyst" cohort mentions) | IR-3,6 | MANUAL | Public pages | P2 |
| Wayback Machine (CDX API) for his site's history | IR-1,2 (old offer/price pages) | LICENSED-ish (public archive API) | Public archive only; it's a legitimate research tool | P2 |
| GitHub / Kaggle / Hugging Face, if he has public work | IR-5 | FEED (official API) | Public repos, respect licences | P3 |

## Tier C — official registries and public procurement (highest evidentiary value)

| Source | Yields | Method | Gate | Pri |
|---|---|---|---|---|
| **SSM e-Search / e-Info** — companies where he's director or shareholder | IR-8 (contracting route), IR-3 | OFFICIAL, paid per report | Use as intended. Business data only — do **not** pull personal credit/CTOS-style data for targeting | P1 |
| **ePerolehan / MyProcurement / agency procurement portals** — published consultancy awards | IR-2 (price anchors), IR-3 | MANUAL / public search | Public award records only | **P1** |
| **MyIPO** trademark search | IR-1 (branded offer names) | OFFICIAL, free | Public DB | P2 |
| **HRD Corp / PSMB** registered-trainer listings, if applicable | IR-1,2 (training offers) | MANUAL | Public registry | P2 |
| Grant/funding ecosystem announcements (Cradle, MDEC, MRANTI, MAVCAP, sovereign funds) | IR-8, IR-12 | MANUAL / FEED | Public announcements | P2 |

## Tier D — discovery only, licensed APIs

| Source | Yields | Method | Gate | Pri |
|---|---|---|---|---|
| Brave Search API / Bing Web Search API / SerpAPI | Free-text discovery ("what else exists") | LICENSED | **Never scrape Google/Bing result pages directly** — that's a ToS breach. Use a licensed API or `web_search` tool | P1 |
| Malaysian tech/business media RSS (Digital News Asia, The Edge, SoyaCincau, KrASIA, BFM) | IR-3,11 | FEED | RSS only; quote briefly | P2 |

---

## Hard-excluded sources (do not revisit)

| Source | Why excluded |
|---|---|
| LinkedIn / Facebook / Instagram / X automation, browser extensions, "profile scrapers" | ToS breach + PDPA exposure + maximal embarrassment if discovered |
| Data brokers, people-search sites, leaked/breach datasets | Lawful-basis failure; reputational poison |
| Private WhatsApp/Telegram groups, closed communities | No consent, no defensible purpose |
| Paywalled or login-gated content, trial harvesting | Circumvention |
| His clients' internal material, or anything that smells like it | NDA exposure |
| Family, home, health, religion, politics, photos, location traces | Not our business, ever |
| Calling his referees or clients without telling him | Betrayal of the relationship we're trying to build |

---

## Coverage check before we write the brief

We are ready to draft `templates/capability-brief-v0.md` when:
- [ ] IR-1 answered (≥3 named offers)
- [ ] IR-2 has at least one anchor price or rate
- [ ] IR-4 answered (capacity) — without it, no retainer proposal
- [ ] IR-8 answered (which entity invoices)
- [ ] IR-12 explicitly confirmed or killed

Everything else can stay as "to confirm at the meeting", clearly labelled.
