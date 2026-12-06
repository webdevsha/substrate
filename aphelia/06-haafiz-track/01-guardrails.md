# 01 — Guardrails: how we collect without it becoming a problem

The subject is a **friend we intend to do business with**. That single fact outranks every
technical consideration here. Secret profiling of a future partner is the most likely way to
lose both the deal and the friendship — and in a market as small as Malaysian deep-tech /
consulting, it would be remembered.

---

## The one test

> **Front-page test:** if Haafiz read this folder, would he shrug — or would he feel handled?
> Anything in column two gets cut, not softened.

---

## Purpose limitation (write it down, then obey it)

| We collect for | We do NOT collect for |
|---|---|
| Designing a partnership structure that fits his actual practice | Competitive intelligence on him |
| Pricing a chargeable front-end service line | Building a dossier for leverage in negotiation |
| Avoiding overlap/conflict with his existing clients | Surveillance, monitoring, or "keeping tabs" |
| Knowing what he can credibly be sold as able to do | Anything about his personal life |

If a data point doesn't serve the left column, the answer is no.

---

## Legal frame (Malaysia)

Not legal advice — get counsel to sanity-check before Phase 2. What it means practically:

| Instrument | Practical read |
|---|---|
| **PDPA 2010 + Amendment Act 2024** (DPO + breach-notification duties from mid-2025) | His professional profile is still *personal data* under PDPA. Minimise, purpose-limit, secure, don't retain forever, and prefer **consent**. Given he's a friend, consent is free to get and removes the whole argument. |
| **Computer Misuse Act 1997** | No unauthorised access. No credential sharing, no bypassing access controls, no "just to see." |
| **Copyright Act 1987** | Store a short quote + link + date, not full copies of articles, decks or transcripts. Fair dealing for research ≠ republishing. |
| **Site terms of service** | A ToS prohibition is a contract term, not a law — but breaching it is still a breach, and LinkedIn in particular enforces it. Treat ToS as binding on us. |
| **CMA 1998 s.233** | Don't circulate anything false or misleading about him, including internally. Every line in the brief carries a source. |
| **MACC Act 2009 s.17A** | Relevant later: success fees / referral fees on **government-linked** contracts can create corporate-liability exposure if undisclosed. Flag any success-fee structure for counsel before proposing it. |

---

## Red lines (hard no, no exceptions, no clever workarounds)

1. **No automated access to LinkedIn.** Their User Agreement prohibits scraping without consent;
   they enforce it. Manual reading of public pages, or his own data export that he gives us, only.
2. **No Facebook, Instagram, Threads, WhatsApp, Telegram, private Slack/Discord.** Even public
   posts. The signal is poor and the optics are terrible.
3. **No data brokers, people-search sites, leaked datasets, "OSINT tools", or scraping-as-a-service
   APIs** (Apify actors, PhantomBuster, etc.).
4. **No CAPTCHA solving, no Cloudflare bypass, no rotating proxies to evade blocking, no spoofed
   user agents.** If a site doesn't want us, we don't go. Blocked = stop, log it, move on.
5. **No paywalled or login-gated content**, including "free trial" harvesting.
6. **No personal-life data**: family, marital status, health, religion beyond what he publicly
   professionalises, politics, home address, personal mobile, personal email, photos, location.
7. **No contacting his clients, employers or colleagues** without his knowledge and consent.
8. **No NDA-adjacent fishing.** If a public source reveals client names that look confidential,
   record the *capability*, not the client.
9. **No inference laundering.** "Likely ex-PwC" is labelled a hypothesis. It never becomes "is"
   without a source or his confirmation.

---

## Transparency model (this is the strategy, not a chore)

Do it in three moves, and it becomes a trust asset instead of a risk:

1. **Before Phase 2** — tell him the shape of it, casually and honestly:
   *"We're putting together a picture of where your practice and ours actually fit, so we're not
   wasting your time in the meeting. We'll only look at what's public and we won't poke at your
   client work — tell me what to leave alone."*
2. **At the meeting** — hand him the capability brief and say *"correct us."* People love this.
   It flips the frame from *assessment* to *shared draft*, and any error he fixes becomes a
   rapport moment.
3. **Throughout** — a **conflict screen**, not a conflict investigation. Ask directly: *"Anyone we
   bid against that you'd have a problem with? Anyone we shouldn't be in the room with?"*

---

## Data hygiene commitments

- **Minimise:** business/professional only; no special-category data.
- **Provenance:** every claim has `source_url` + `retrieved_at` + short quote. No orphan claims.
- **Access:** one shared folder, named people only (suggest: you, R, and whoever runs the meeting).
  No forwarding, no chat screenshots of the brief.
- **Retention:** raw captures deleted after 90 days; the distilled brief (≤2 pages) is the only
  thing kept long-term. A "delete subject" one-liner exists in `04-collection-design.md`.
- **Security:** nothing in a public repo, nothing in a third-party AI tool that trains on inputs.
- **Correction:** his corrections overwrite our note, and the correction is logged.

---

## If we ever scale this into a tool

Then the guardrails become product requirements: an **allowlist of domains**, `robots.txt`
enforcement on by default, a hard page budget, a visible kill switch, a per-subject deletion
path, and no feature that requires logging in anywhere. Design it so the *default* behaviour is
polite, and a misuse takes deliberate effort.
