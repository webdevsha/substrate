# 09 — Plan, gates and risks

## Phases and effort

| Phase | What | Effort | Blocker to start |
|---|---|---|---|
| **P0 — Confirm assumptions** | Answer A1–A4 in `README.md`; confirm Aphelia entity; name the live deal | 15 min | You |
| **P1 — Consent-first outreach** | Send `templates/ask-haafiz-message.md` | 15 min | P0 |
| **P2 — Public capture (no logins)** | Allowlisted public sources only: his site, the podcast, registries. Fill `ledgers/` | 4–6 h | Your go-ahead; P1 sent |
| **P3 — Capability brief v0** | `templates/capability-brief-v0.md`, every line sourced, inferences labelled | 2–3 h | P2 + his PDF export |
| **P4 — Fit map + offer architecture** | Turn `06` and `07` into specific numbers for specific packages | 3–4 h | P3 |
| **P5 — Meeting pack + term sheet** | `08` + `templates/term-sheet-skeleton.md` | 2 h | P4 |
| **P6 — The meeting** | 75 min | — | P5 |
| **P7 — SOW in 3 days** | Pilot SOW drafted and sent regardless of how the meeting felt | 2 h | P6 |

**Total to meeting-ready: ~2 working days of effort**, spread across a week. Not a project.
If it starts feeling like a project, we've over-built it.

---

## Decision gates (each needs an explicit yes; nothing auto-proceeds)

**Gate 0 — Do we do this at all, and in this shape?**
Approve this folder's approach, including the no-login rule. *Owner: you.*

**Gate 1 — Is the collection method acceptable?**
Review `03-source-map.md` + `04-collection-design.md`. Kill any source you're uncomfortable with;
the plan works without most of them. *Owner: you.*

**Gate 2 — Do we contact him before or after desk research?**
Recommendation: **before**, with the message in `templates/ask-haafiz-message.md`.
This inverts the usual order deliberately. If we research first and he later learns we did, it's a
file on him. If we ask first, everything after is a shared draft. *Owner: you + R.*

**Gate 3 — Is the brief accurate enough to show him?**
Every claim sourced, every inference labelled, identity resolution confirmed. If IR-12 is
unanswered, the O2 offer stays a hypothesis and does not get priced. *Owner: you.*

**Gate 4 — Do the numbers survive scrutiny?**
At least one external anchor per price band before any number reaches him. No anchor = present it
as a question, not a price. *Owner: you + R.*

**Gate 5 — Do we sign the pilot?**
IP, liability, payment terms, exit clause. Counsel review if the fee exceeds your comfort
threshold for a handshake. *Owner: you + R.*

---

## Risk register

| # | Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|---|
| 1 | **He feels profiled** — discovers we assembled a file before talking to him | Medium if we research first; ~0 if we ask first | **High** (relationship + deal) | Ask first (Gate 2). Hand him the brief and ask him to correct it. Say plainly what we looked at |
| 2 | **Name collision** — facts attributed to the wrong person reach the meeting | Medium (two spellings already found) | High (credibility, instantly) | Entity resolution in `05`; quarantine unresolved; confirm by him |
| 3 | **LinkedIn ToS / account action** if we ever log in | Would be High | High | Declined outright — `10-access-and-intake.md` |
| 4 | **PDPA exposure** — processing his personal data without a stated purpose | Low if consent-first | Medium | Purpose stated, minimal data, 90-day retention, deletion-on-request path |
| 5 | **Conflict we didn't see** — he's tied to a competitor or a restricted client | Medium | High | Ask directly (IR-9); get it in writing; clean-team rule rather than investigation |
| 6 | **He's inside a Big-4 / has a non-compete** — the commercial model changes to subcontract | Medium | Medium | Have a fallback ready: contract with his firm as a named subcontractor |
| 7 | **Capacity illusion** — he commits to days he doesn't have | Medium | Medium | Start with a 2–3 week sprint, not a 6-month retainer; use-it-or-lose-it days |
| 8 | **Scope creep on a fixed fee** — he resents the engagement | High if unpoliced | Medium | Written scope, change-order clause, "out of scope" list in the SOW |
| 9 | **IP dispute** over templates/methodology | Medium | Medium | Decide before signing: deliverables → Aphelia, methodology → his, joint → joint licence |
| 10 | **Success-fee structure on GLC/gov work** | Low | **High** (MACC s.17A) | Counsel review; prefer win bonus over % of contract value; disclose in contract |
| 11 | **We build a crawler nobody needed** | Medium | Low | Right-sizing decision in `04`; start manual |
| 12 | **The mega deal closes and everyone loses interest in the front end** | Medium | Medium | Position the front end as *the pipeline*, not a side project — the pilot must not depend on the mega deal closing |

---

## Honest verdict on the two hard calls

**1. Refusing the login is the right call, not a cautious one.**
The information gain from a logged-in LinkedIn view over his own PDF export is roughly zero. The
downside is asymmetric: a traceable, attributable, ToS-breaching act against a friend who is about
to become a business partner. Nothing about the plan needs it.

**2. Asking him first is also the commercially smarter order.**
Four questions to him replace most of the research, arrive with consent, and are more current than
anything public. The research's job is to make the *meeting* sharp — not to substitute for asking
the person who knows.

---

## What I'd do next, if you say go

1. Send the message (P1) — you send it, not me; it's your relationship.
2. In parallel, I work only the public/non-LinkedIn sources and fill the ledgers.
3. When his PDF lands, I build the capability brief and the priced packages.
No credentials, no crawler, no contact from me.
