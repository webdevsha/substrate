# 10 — Access & intake: why there are no logins, and how to get me his profile cleanly

**Status: decision recorded 6 Dec 2026. No credentials accepted, none requested, none stored.**

---

## The decision: we do not log in to LinkedIn (or anywhere else)

You offered to fill in logins so I could go in and pull his profile. I'm declining — and it's not
squeamishness, it's that this specific shortcut fails on four separate counts:

1. **It breaks the one rule this folder is built on.** `01-guardrails.md` line 1: no automated
   access to LinkedIn, no credential use, no login-gated content. If we exempt the most convenient
   case, the guardrail was decoration.
2. **It's the version that can be traced back to us.** LinkedIn logs sessions and surfaces
   viewers. A profile of a friend, viewed through a logged-in account that belongs to you or R,
   is not anonymous — it's attributable, permanently, and it's the first thing that would come up
   if the partnership ever went sideways.
3. **It's a ToS breach with a real penalty attached** — account restriction or ban on *your* real
   account, which is a business asset, plus PDPA exposure for processing his data outside any
   announced purpose.
4. **It's unnecessary.** Everything a logged-in view gives us, he can give us better, faster and
   with his blessing — and the asking is itself the trust-building move we want.

> Rule for the rest of this project: **no secrets enter this chat.** Not his, not yours. If a source
> needs a login, it is the wrong source.

---

## Three clean ways to get his LinkedIn content — pick one

### Option 1 — He clicks "Save to PDF" and sends it (best, 30 seconds)
1. Open his own profile → **More** (under the banner) → **Save to PDF**.
2. Send us the file.

It's *his own data, exported by him, for a purpose he knows*. Zero ToS issue, zero PDPA issue, and
it captures the full profile including sections the public view hides. This is the gold standard.

### Option 2 — He uses LinkedIn's own data export (best if he's happy to share more)
Settings & Privacy → Data privacy → **Get a copy of your data** → choose *Want something in
particular?* → select **Profile** (and optionally *Connections*, if he wants us to map overlaps).
Arrives as a file within ~24 h. Same consent quality, more completeness.

### Option 3 — You paste it (fine for a first pass)
Copy the visible profile text and paste it into a `.md` file in `aphelia-haafiz/raw/`, or past it
into chat. Slightly lossy, but enough for `templates/capability-brief-v0.md`, and we can upgrade
later.

All three end the same way: **the source is him, or you, voluntarily.** That's the whole point.

---

## What I already have, from sources he chose to publish

Public, no login, and it's already useful (recorded as **hypothesis**, not fact):

| Field | Value | Source | Type |
|---|---|---|---|
| Name as published | "Haafiz Noordin" | AMEU *EConversations* ep. 2 (25 Aug 2021) | fact |
| Positioning, his own ecosystem's words | "passionate management consultant from PwC… enriching experiences in **Finance, Strategy and Sustainability**" | same | fact (their words, not his) |
| Topic range | Malaysia's automotive/EV future; **Islamic Social Finance** as a sustainable approach for banking | same | fact |
| Public-speaking appetite | Sat for a 42-minute student-association podcast on technical-economic topics | same | fact |
| Sector adjacency | Automotive/EV · Islamic finance · sustainability · banking | inferred | inference |
| Likely client-facing seniority | Consultant-grade at PwC as of 2021 | same | inference — **superseded by whatever he tells us** |
| Entity variants to resolve | "Haafiz Noordin" / "Mohammad Haafiz Nordin" | web | unresolved — see `05-data-model.md` IR notes |

**What this already tells us strategically:** the finance × sustainability × Islamic-finance
triangle in `06-fit-matrix.md` F3 is *not* a guess invented in this folder — it was his public
positioning five years ago. That materially raises confidence in the `O2 Bankable Case` offer as
the differentiated one. But it is still 2021 data and must be refreshed by him before we price
anything on it.

---

## Still needed (IR-4, IR-8 are blockers for any retainer proposal)

Nothing about his current practice can be responsibly inferred from a 2021 podcast. To get past
`templates/capability-brief-v0.md` we need, from him:

- **IR-4 capacity** — days/month available, current commitments. *No retainer can be proposed without this.*
- **IR-8 contracting entity** — which legal vehicle invoices.
- **IR-12** — does he want to sell the Islamic/sustainability-finance angle, or leave it behind?
- **IR-9** — any non-compete / cooling-off / NDA constraints.

All four are answered by one 20-minute call, or by four lines in a reply.

---

## Recommended move, in order

1. **Ask him for the PDF export** (Option 1), plus the four answers above.
2. While waiting, let me work the **non-LinkedIn public sources** — his site, the podcast audio,
   registries. That needs your go-ahead only; no credentials.
3. Build `capability-brief-v0.md` → he corrects it → that corrected brief is what you bring to
   the meeting. The corrections are the point.
