#!/usr/bin/env python3
"""Render the Substrate business model canvas (D-ESHIP detcanvas layout, 5x2)."""
import textwrap
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle

W, H = 16.5, 10.6
EDGE = {"E": "#2E7D4F", "H": "#C08A00", "U": "#B03A3A"}
FILL = {"E": "#F1F8F3", "H": "#FDF8EA", "U": "#FBF0F0"}
RED = "#C8102E"
INK = "#1A1A1A"
MUT = "#5A5A5A"

FS_T, FS_H = 8.9, 6.2          # title / helper
FS_SUB, FS_B = 6.6, 6.5        # sub-head, body
LH = 0.01062                    # line height in fig fraction
CHARS = 57

plt.rcParams["text.parse_math"] = False
fig = plt.figure(figsize=(W, H), dpi=200)
fig.patch.set_facecolor("white")

def cell(x0, y0, w, h, num, title, helper, blocks, tag):
    fig.patches.append(FancyBboxPatch((x0, y0), w, h,
        boxstyle="round,pad=0.0015,rounding_size=0.006",
        linewidth=1.5, edgecolor=EDGE[tag], facecolor=FILL[tag],
        transform=fig.transFigure, zorder=1))
    fig.patches.append(Circle((x0 + 0.016, y0 + h - 0.019), 0.0072,
        facecolor=RED, edgecolor="none", transform=fig.transFigure, zorder=3))
    fig.text(x0 + 0.016, y0 + h - 0.019, str(num), color="white", fontsize=7.2,
             fontweight="bold", ha="center", va="center", zorder=4)
    fig.text(x0 + 0.028, y0 + h - 0.0175, title, color=EDGE[tag] if tag != "H" else "#8A6200",
             fontsize=FS_T, fontweight="bold", va="center", zorder=4)
    fig.text(x0 + 0.028, y0 + h - 0.0315, helper, color=MUT, fontsize=FS_H,
             style="italic", va="center", zorder=4)
    y = y0 + h - 0.0435
    x = x0 + 0.010
    tw = w - 0.020
    for kind, text in blocks:
        if kind == "sp":
            y -= LH * 0.55
            continue
        if kind == "h":
            fig.text(x, y, text.upper(), color=INK, fontsize=FS_SUB, fontweight="bold",
                     va="top", zorder=4)
            y -= LH * 1.12
            continue
        wrap = textwrap.wrap(text, width=CHARS) or [""]
        for i, ln in enumerate(wrap):
            prefix = "· " if (kind == "b" and i == 0) else ("  " if kind == "b" else "")
            fig.text(x, y, prefix + ln, color=INK, fontsize=FS_B, va="top", zorder=4)
            y -= LH
    slack = y - (y0 + 0.004)
    print(f"  block {num:>2}: slack {slack:+.4f}in-frac" + ("  !! OVERFLOW" if slack < 0 else ""))

# ── header ────────────────────────────────────────────────────────────────────
fig.text(0.012, 0.982, "SUBSTRATE — BUSINESS MODEL CANVAS", fontsize=15.5,
         fontweight="bold", color=INK, va="top")
fig.text(0.012, 0.9585, "D-ESHIP / Disciplined Entrepreneurship canvas  ·  Cetalabs  ·  6 December 2026  ·  company of one, built two hours a week",
         fontsize=8.2, color=MUT, va="top")
lx = 0.012
fig.text(lx, 0.9385, "A company of one", fontsize=7.4, color=INK, va="top", fontweight="bold")
lx += 0.088
for tag, lab in (("E", "4 of 10 blocks evidenced — a real number, document or asset you own"),
                 ("H", "6 of 10 blocks are hypothesis — each with a written kill line"),
                 ("U", "6 individual cells still unknown — named in the footer")):
    fig.patches.append(FancyBboxPatch((lx, 0.9335), 0.010, 0.0075,
        boxstyle="round,pad=0.0008,rounding_size=0.0015", linewidth=1.2,
        edgecolor=EDGE[tag], facecolor=FILL[tag], transform=fig.transFigure, zorder=2))
    fig.text(lx + 0.014, 0.9375, lab, fontsize=7.3, color=MUT, va="center")
    lx += 0.014 + len(lab) * 0.00395

# ── geometry ──────────────────────────────────────────────────────────────────
GAP, TOP, BOT, LEFT, RIGHT = 0.0060, 0.9220, 0.0140, 0.0080, 0.9920
cw = (RIGHT - LEFT - 4 * GAP) / 5
rh = (TOP - BOT - GAP) / 2
XS = [LEFT + i * (cw + GAP) for i in range(5)]
YT, YB = BOT + rh + GAP, BOT

# ── 1 Raison d'Être ───────────────────────────────────────────────────────────
cell(XS[0], YT, cw, rh, 1, "Raison d'Être", "Why are you in business?", [
 ("h", "Mission"),
 ("p", "Make the doubt in deep-tech numbers visible — so capital, grants and policy go to the technologies that actually work, not the ones with the most confident slide."),
 ("h", "Founder passions"),
 ("b", "Building: the corpus, the tooling, the eval packs, the code. R: deep technology, space, and teaching people to reason about it."),
 ("h", "Values"),
 ("b", "Publish the method — anything we sell, a client can check."),
 ("b", "Grade every number, including ours. No claim enters ungraded."),
 ("b", "No lock-in. The schema and packs are portable."),
 ("b", "Name the funders, so independence is judged not asserted."),
 ("h", "Initial assets"),
 ("b", "Live instrument, six stages, working."),
 ("b", "Registry: 15 active claims, 5 stale, 0 restricted."),
 ("b", "SBSP LCOE US$305/MWh, 90% CI US$152–564, n=5000."),
 ("b", "VOI: WACC 48% of swing, capacity 32%, launch 11%."),
 ("b", "Channel: Aphelia; UNITEN National Energy Centre (SBSP research area)."),
 ("b", "Funnel: Deeptech sprint, RM299 × 20 seats."),
 ("b", "Credibility: BankBench-MY, Cetavals, arXiv, Sinar fellow."),
 ("b", "63-organisation buyer ledger, already researched."),
 ("h", "What we will not do"),
 ("p", "No weapons, lethal autonomy or repressive surveillance; Big Tech is acceptable. We publish the method and name the funders, so independence is judged rather than asserted."),
 ("h", "Initial idea"),
 ("p", "A registry of graded techno-economic claims, sold as assessments, which gets cheaper every time we use it."),
], "E")

# ── 4 Competitive Advantage ───────────────────────────────────────────────────
cell(XS[1], YT, cw, rh, 4, "Competitive Advantage", "Why you?", [
 ("h", "Core"),
 ("p", "We grade the doubt. Everyone else sells the number."),
 ("h", "Moats, strongest first"),
 ("b", "The graded registry — 15 claims today, compounding. A rival starts at zero."),
 ("b", "Resolution data — nothing comparable exists; it yields a calibration record nobody can buy."),
 ("b", "Local grounding — Malaysian tariffs, CRESS rules, Cradle behaviour, local prices."),
 ("b", "Published method — trust transfers to something checkable."),
 ("b", "Cross-domain adjacency — space, compute, energy in one registry."),
 ("h", "Not a moat"),
 ("p", "The LLM, the UI, the PDF, the domain name. Never build strategy on them."),
 ("h", "Positioning"),
 ("b", "vs ChatGPT/Perplexity: free, but no grades, no memory, no accountability — confidently wrong at scale."),
 ("b", "vs Big 4: RM200k+, 3 months, undated numbers, no uncertainty propagation."),
 ("b", "vs grant consultants (RM2,800): paperwork, not physics. They format your guesses."),
 ("b", "vs Tracxn/Crunchbase: company data, not the physics of a technology."),
 ("b", "vs Lux/IDTechEx: global reports, no Malaysian prices, no per-client ranges."),
 ("b", "vs Entermind/micro-ark: chatbot quality — a different axis, not a competitor."),
 ("h", "One line"),
 ("p", "For the founder who must defend a number, we are the only place in Malaysia where the number arrives with its doubt attached and a method you can audit."),
], "E")

# ── 5 Customer Acquisition ────────────────────────────────────────────────────
cell(XS[2], YT, cw, rh, 5, "Customer Acquisition", "How does your customer acquire it?", [
 ("h", "Decision-making unit"),
 ("b", "Applicant: user = founder/PI; buyer = founder or a grant budget line; influencer = Cradle coach, mentor, TTO officer; blocker = 'we can do it ourselves'."),
 ("b", "Institution: user = analyst; buyer = director of commercialisation; 2–6 weeks, PO plus two quotes."),
 ("h", "Decision process"),
 ("b", "A — Sees a pack, asks for one claim free, 30-min call, pays 50%, pack in 10 days, close-out deposits their claims."),
 ("b", "B — Referral, one-technology pilot, internal presentation, annual subscription."),
 ("h", "Windows of opportunity"),
 ("b", "Cradle / MRANTI call openings — cycle-driven, dates needed."),
 ("b", "13MP Commercialisation Fund — rolling, up to RM1m per project."),
 ("b", "University financial year-end, December — budget flush."),
 ("b", "CRESS acceleration package COD 31 Dec 2028, no extension."),
 ("b", "DCTF screening, live now. AI Governance Bill, Q1 2027."),
 ("h", "Triggers"),
 ("b", "A rejection letter. A reviewer asking where the number came from. A partner's due diligence. A competitor's press claim needing checking. A board asking cost per MWh."),
 ("h", "The channel already owned"),
 ("p", "The RM299 sprint is a paid qualification funnel: everyone in the room has a technology and a number. One hour after each event converts three technologies into demo claims — marketing becomes R&D."),
], "H")

# ── 8 Overall Economics ───────────────────────────────────────────────────────
cell(XS[3], YT, cw, rh, 8, "Overall Economics", "Does your product make money?", [
 ("h", "Annual cash cost"),
 ("b", "R&D: 0 cash (≈RM15,600 notional, 104 h unpaid)."),
 ("b", "Hosting: 0 — Cloudflare Pages free tier."),
 ("b", "Domain: RM60.   APIs (Exa, Sonar): ≤RM1,800."),
 ("b", "Total cash burn ≈ RM2,000 per year."),
 ("h", "Breakeven"),
 ("p", "One assessment per year covers every cash cost. This business cannot fail from its costs; it can only fail from not selling."),
 ("h", "Per-assessment contribution"),
 ("b", "Price RM6,000 − cash cost RM30 = RM5,970 (99.5% margin)."),
 ("b", "The real cost is 20 hours, falling to 8."),
 ("b", "Cash cost per assessment is the same at #1 and #10 — all the learning is in the hours."),
 ("h", "LTV / CoCA"),
 ("b", "Short: 6,000 ÷ 900 ≈ 6.7 : 1"),
 ("b", "Medium: 13,000 ÷ 900 ≈ 14 : 1"),
 ("b", "Long: 30,000 ÷ 600 ≈ 50 : 1"),
 ("p", "Caveat: cash CoCA is near zero, so the ratio flatters us and tells us nothing. Track CoCA-hours — conversations started per week, hours per closed sale."),
 ("h", "What this means"),
 ("p", "Because burn is RM2,000, the constraint is attention, not money. Every hour spent on the canvas or the pack is worth more than an hour spent on code."),
 ("h", "What would change it"),
 ("b", "A licence signed: burn rises, headcount stays at one."),
 ("b", "API costs above RM200 a month: the registry is not being reused."),
 ("b", "Cloudflare leaving the free tier: RM50 a month, irrelevant."),
], "E")

# ── 9 Design & Build ──────────────────────────────────────────────────────────
cell(XS[4], YT, cw, rh, 9, "Design & Build", "How do you produce it?", [
 ("h", "Key assumptions"),
 ("b", "A1 Someone pays RM6,000 before the product exists. Test: sell from slideware in 30 days. Kill: 10 warm conversations, no sale."),
 ("b", "A2 Hours per assessment fall 60% by #10. Test: log from #1. Kill: no fall by #5, stop building."),
 ("b", "A3 Claims are reusable across clients in a domain. Test: % reused in #2. Kill: under 30% reuse."),
 ("b", "A4 Clients pay for registry access after one assessment. Test: 2 of 5. Kill: 0 of 5, delete the subscription."),
 ("h", "Tests needing no code"),
 ("b", "Sell from slideware. Publish one teardown. Ask five sprint alumni what they would pay. Count how many completed claims a second energy client would reuse."),
 ("h", "MVP — already exists"),
 ("p", "Instrument + registry + one PDF pack. Not a rebuild: sessions 1–7, about 20 hours over ten weeks. The two-hour constraint is met by not adding a second model, a crawler, or auth."),
 ("h", "Tracking metrics — five"),
 ("b", "Hours per assessment.  % of claims reused."),
 ("b", "Paid assessments.  Winkler score on the gold set."),
 ("b", "Conversions to subscription or licence."),
 ("h", "Not building, deliberately"),
 ("b", "Accounts, billing, a crawler, a chatbot, an unattended agent, multi-tenancy, our own model, a mobile app, a redesign of the instrument."),
 ("p", "Each is a season of work at two hours a week, and none of them produces the one asset that can be owned: graded claims with outcomes attached."),
], "H")

# ── 2 Initial Market ──────────────────────────────────────────────────────────
cell(XS[0], YB, cw, rh, 2, "Initial Market", "Who is your customer?", [
 ("h", "Beachhead — one, not three"),
 ("p", "Malaysian deep-tech founders and university spin-offs submitting a techno-economic case to a public commercialisation fund, in energy, compute and space, where the claims already exist."),
 ("h", "Why this one"),
 ("b", "Calendar-driven trigger; RM3–8k sits inside their budget; the claims are already built."),
 ("b", "Consultancies: better money, but they think they can do it in-house. Channel, not beachhead."),
 ("b", "Banks and corporates: real budget, wrong product — that is Cetavals."),
 ("b", "DFIs (ADB, UK PACT): highest fees, 6–18 month cycles. 2027."),
 ("h", "End user profile"),
 ("p", "Technical founder or PI, 28–45, one prototype and a partner letter, no finance staff. Applying to Cradle, MRANTI's 13MP fund or a university fund. The reviewer is an engineer who asks 'where did this number come from?'"),
 ("h", "TAM — bottom-up, unflattering"),
 ("b", "~450 spin-offs (stock). 500–600 Cradle applications a year, ~100 approved. 7,394 MRANTI-linked."),
 ("b", "Reachable ~150 applicants a year; × RM6,000 × 15% ≈ RM135,000. Ceiling RM900,000."),
 ("p", "Supports one person, not a firm — a reason to keep burn at RM2,000, not a problem."),
 ("h", "Persona"),
 ("p", "Aina, 34. PhD, second spin-off. RM120,000 of Cradle money and a reviewer asking for a commercialisation pathway. Forty pages of science, two of economics — both inherited guesses."),
 ("h", "10 customers"),
 ("b", "1 UNITEN R&D Sdn Bhd · 2 UTM commercialisation · 3 Universiti Malaya · 4 UKM Technology · 5 MRANTI · 6 Aphelia Space (pilot) · 7 sprint alumni"),
 ("b", "8–10: to be named from awardee lists — hour 1 of the ten-hour plan. Not invented here."),
], "H")

# ── 3 Value Creation ──────────────────────────────────────────────────────────
cell(XS[1], YB, cw, rh, 3, "Value Creation", "What can you do for your customer?", [
 ("h", "Problem"),
 ("p", "In Malaysian deep tech the techno-economic case is two pages of D-grade numbers presented as facts. The reviewer cannot tell which number is soft, so they fund the confident one rather than the sound one. Founders lose six to twelve months per rejection; funders misallocate; nobody is ever corrected."),
 ("p", "Malaysia commercialises about 5% of its research against a ~60% benchmark. This is one of the mechanical reasons."),
 ("h", "Use case"),
 ("p", "Bring one technology. Get back, for every number: a value, a range, a grade, why it is contested, a source — plus the single unknown most worth resolving, and a pack that can be submitted."),
 ("h", "Product description"),
 ("p", "A claim registry with an uncertainty engine. The export is a by-product; the deposit is the product."),
 ("h", "Quantified value"),
 ("b", "A defensible case in 10 working days for RM6,000, against RM60,000 and 8 weeks from a consultancy."),
 ("b", "One grant rejection costs 6–12 months of a company's life."),
 ("b", "Retrofitting three D-grade numbers costs RM6,000 — less than the resubmission."),
 ("b", "Cradle approves roughly 1 in 6; the difference is usually the commercialisation section."),
 ("h", "What is not being sold"),
 ("p", "A report. Reports are read once. We sell a number that survives a question, and a registry that answers the next one faster."),
], "E")

# ── 6 Product Unit Economics ──────────────────────────────────────────────────
cell(XS[2], YB, cw, rh, 6, "Product Unit Economics", "Can you make money?", [
 ("h", "Business model"),
 ("p", "Services-led, product-fed."),
 ("h", "Pricing ladder"),
 ("b", "Entry: sprint / workshop — RM299–500."),
 ("b", "Rung 1: single-technology assessment — RM3,000–8,000, anchor RM6,000."),
 ("b", "Rung 2: feasibility study — RM15,000–40,000."),
 ("b", "Rung 3: registry access + quarterly refresh — RM1,500–3,000 a month."),
 ("b", "Rung 4: licensed deployment — RM60,000–150,000 a year."),
 ("h", "Unit cost"),
 ("b", "Assessment #1: ~20 hours, RM30 cash."),
 ("b", "Assessment #5: 6–8 hours, RM30 cash."),
 ("b", "Tenth: must be ≤8 hours or stop building."),
 ("b", "Marginal cash cost ≈ RM30. Gross margin ≈ 99.5%. The cost of this business is the calendar."),
 ("h", "LTV"),
 ("b", "Assessment only: RM6,000."),
 ("b", "Repeat, 2.2× in 18 months: ≈RM13,000."),
 ("b", "Subscription: RM18,000–36,000 a year."),
 ("b", "Licence: RM60,000–150,000 a year."),
 ("h", "CoCA"),
 ("b", "Cash RM0–200: a sprint seat, a coffee, a post."),
 ("b", "Hours: ~4–10 per won assessment, warm channel."),
 ("p", "The template's LTV/CoCA ratio assumes paid acquisition. With relationship selling the ratio is undefined in cash and flattering in hours — track CoCA-hours instead."),
], "H")

# ── 7 Sales ───────────────────────────────────────────────────────────────────
cell(XS[3], YB, cw, rh, 7, "Sales", "How do you sell it?", [
 ("h", "Preferred channel"),
 ("b", "Direct and warm — deliberately not self-serve."),
 ("b", "Applicant: outreach from the sprint, the Cradle/MRANTI communities, the 63-name ledger."),
 ("b", "Institution: referral and partnership — TTOs, consultancies, Aphelia's energy channel."),
 ("h", "The pack is the salesperson"),
 ("p", "One public, beautifully built pack for a real technology — with grades, ranges and the VOI ranking — will out-sell any copy that could be written in 100 hours. This is why the pack is the highest-leverage build item."),
 ("h", "Funnel — applicant"),
 ("p", "Graded claim seen in a post → opens the sample pack → 'can you do mine?' → 30-min call, collect their numbers → invoice 50% → pack in 10 days → close-out deposits claims → offer quarterly refresh."),
 ("h", "Funnel — institution"),
 ("p", "Referral → one-technology pilot → presentation → annual subscription."),
 ("h", "Short term, 0–90 days"),
 ("b", "Two warm conversations a week."),
 ("b", "Two posts a week, each showing one graded claim with its range. Never a product announcement."),
 ("b", "One free teardown for a named founder, publicly, with consent — the reference case."),
 ("h", "Medium and long term"),
 ("p", "Partner-led: consultancies and TTOs reselling the licence; the published coverage table as inbound; the sprint as a quarterly qualification engine."),
 ("h", "The 60-day arithmetic"),
 ("p", "RM25,000 needs 4 assessments or 2 studies. At a 1-in-4 close rate that is 16 conversations in 8 weeks — two a week. Achievable part-time, and the entire cash plan."),
], "H")

# ── 10 Scaling ────────────────────────────────────────────────────────────────
cell(XS[4], YB, cw, rh, 10, "Scaling", "How do you scale it?", [
 ("h", "Product plan for the beachhead"),
 ("p", "Assessment → pack → registry access → quarterly refresh. Add a second vertical model only when a client has paid in that vertical. Price rises with reuse; it does not fall."),
 ("h", "Next markets, in order"),
 ("b", "1 Consultancies and TTOs — sell the licence, not the assessment. They have the clients; we have the registry. One licence is worth twenty assessments at a fraction of the hours."),
 ("b", "2 Indonesia. The method travels, and the SPAR/banking relationships already exist."),
 ("b", "3 Singapore / ASEAN deep tech. 94.1% of SEA's US$13.5bn flows through Singapore — that is where the fees are, and the Kuala Lumpur regional position helps rather than substitutes."),
 ("h", "Beyond the beachhead"),
 ("p", "The corpus becomes the product: a licensed registry, a published annual coverage table ('our 90% intervals contained the truth 87% of the time'), and eventually an API. The benchmark becomes the brand — the 'named through the artefacts' strategy arriving as a technical asset, not marketing."),
 ("h", "Follow-on TAM"),
 ("b", "~200 consultancies, TTOs and DFIs across ASEAN × RM80,000 licence ≈ RM16m a year."),
 ("b", "Honest version: unknown, and irrelevant until one licence is signed."),
 ("h", "Explicit non-scaling"),
 ("p", "No self-serve signup, no per-seat SaaS, no mobile app, no regional sales team. Growth comes from price × reuse, not from users."),
], "H")

# ── footer ────────────────────────────────────────────────────────────────────
fig.text(0.008, 0.0065, "Evidenced: 1, 3, 4, 8.   Hypothesis: 2, 5, 6, 7, 9, 10.   Still unknown (6): the names of customers 8–10 · the current fund call dates · the repeat-purchase rate · the warm-conversation close rate · licence demand · the follow-on TAM.",
         fontsize=6.6, color=MUT, va="center")
fig.text(0.992, 0.0065, "Cetalabs · v1", fontsize=6.8, color=MUT, va="center", ha="right")

fig.savefig("/workspace/bmc/substrate-bmc.png", dpi=200, facecolor="white")
print("saved")
