#!/usr/bin/env python3
"""Theory of Change diagrams in the Effective Thesis canvas idiom (v2).

Three-track canvas: banner headers, three linked outcome boxes per track,
yellow leverage boxes, right-hand collector line into a two-step goal,
numbered arrow tags coloured by confidence (Low / Medium / High)."""
import textwrap
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
from matplotlib.backends.backend_pdf import PdfPages

plt.rcParams["text.parse_math"] = False
plt.rcParams["font.family"] = "DejaVu Sans"

NAVY = "#1C3D5A"
BANNER = "#2F6FA8"
INK = "#1A1A1A"
RED = "#B03A3A"
YELLOW = "#FBF0C4"
YELLOW_EDGE = "#C9A227"
BOX_EDGE = "#C8D2DA"
GREY = "#7A7A7A"

CONF = {
    "H": ("#B7E2AE", "#1F4A2A"),
    "M": ("#F7C79A", "#6B3A12"),
    "L": ("#F4E7A6", "#5A4A12"),
}

SHARED_GOAL = "Malaysia can build and finance its own deep-tech futures"

ROUTES = {
    "A": dict(
        name="Route A — The Door",
        logic="If we sell graded techno-economic assessments to people who already need one this quarter, then cash clears the floor and the registry accumulates.",
        outputs=["Four paid assessments (RM6,000 each) in 8 weeks",
                 "Registry past 100 graded claims, three domains",
                 "One named public case study"],
        paths=[
            ("For the problem area",
             ["Applicants lose on the commercialisation section for avoidable reasons",
              "A reviewer asks for a range and a source as a matter of course",
              "Fewer unfundable deep-tech projects clear the gate"]),
            ("For my career path",
             ["Both founders at ~RM5k/mo by month 6",
              "A repeatable 10-day process; hours fall 60% by #10",
              "ApheliaX capitalised from cash flow, not dilution"]),
            ("For my community",
             ["Four sprint alumni return as paid associates",
              "Two TTO directors refer spin-offs unprompted",
              "A bench of analysts in three cities grading to one standard"]),
        ],
        goals=["ApheliaX funded from cash flow, not dilution", SHARED_GOAL],
        conf=["H", "M", "L", "H", "M", "M", "M", "M", "L", "M", "M", "M", "M", "L"],
        assumptions=[("A1", "The offer closes at 1-in-4 from warm conversations", True),
                     ("A2", "One assessment leaves a reusable asset (graded claims), not a PDF", False),
                     ("A3", "Delivery ≤20 hrs, then ≤8 hrs by assessment #10", False)],
        evidence="Raffiee & Feng 2014 (hybrid founders ⅓ less likely to fail) · micro-SaaS ~70% under US$1k MRR · Malaysia commercialisation ~5% vs ~60% benchmark · Cradle approves ~1 in 6",
        kill="Kill: <2 paid after 8 weeks. Hours per assessment not down 60% by #10 → it is a job, not a product.",
    ),
    "B": dict(
        name="Route B — The Standard",
        logic="If we make graded, ranged, sourced numbers the normal expectation of funders and TTOs, then the market allocates on evidence and ApheliaX is the first firm fluent in it.",
        outputs=["Published method — open, citable",
                 "Three TTO partnerships; two funder briefings",
                 "One annual public benchmark of a costed claim"],
        paths=[
            ("For the problem area",
             ["Funders and TTOs ask for a range and a source by default",
              "Applications are scored on evidence, not on polish",
              "Capital flows to projects that survive scrutiny"]),
            ("For my career path",
             ["Retainers (RM1.5–3k/mo) and licences (RM60–150k/yr) begin",
              "Income decouples from hours",
              "A firm known for the standard, not for a rate card"]),
            ("For my community",
             ["Twenty analysts trained to one standard",
              "A shared vocabulary for what a number is worth",
              "A Malaysian benchmark others cite"]),
        ],
        goals=["Funders allocate on graded evidence", SHARED_GOAL],
        conf=["M", "M", "L", "M", "L", "L", "M", "M", "L", "M", "M", "M", "L", "L"],
        assumptions=[("A1", "Funders want to be audited, not just to look rigorous", True),
                     ("A2", "A two-person firm sets the standard before a Big Four or a ministry", False),
                     ("A3", "12–24 months to first institutional adoption", False)],
        evidence="ISO/IEC 42001 certifications 19 (2024) → 87 (2025) → 113 (2026) · MySTI certified 836 products for RM38.7m procurement · Kania/Kramer/Senge 2018",
        kill="Kill: no institutional signal by month 12 → services with a standard-shaped leaflet.",
    ),
    "C": dict(
        name="Route C — The Bench",
        logic="If every assessment is also a training ground, then the field grows people faster than either of us can grow hours.",
        outputs=["Two cohorts of 10 (RM299–500 a seat)",
                 "Six trained associates delivering a section unprompted",
                 "A practitioner directory and alumni channel"],
        paths=[
            ("For the problem area",
             ["Malaysia has people who can do techno-economics",
              "Spin-offs find a grader without importing one",
              "Deep-tech build stops waiting on two calendars"]),
            ("For my career path",
             ["Each founder holds three independent income strands",
              "Six trained associates carry the delivery load",
              "Income survives losing any single client"]),
            ("For my community",
             ["Two cohorts of ten, RM299–500 a seat",
              "An alumni channel that refers work, not just asks",
              "Fifty practitioners by 2030"]),
        ],
        goals=["Malaysia can staff its own deep-tech build", SHARED_GOAL],
        conf=["M", "M", "L", "M", "M", "M", "M", "M", "M", "M", "M", "M", "M", "L"],
        assumptions=[("A1", "Training pays a living wage in Malaysia — weak", True),
                     ("A2", "Associates meet quality without supervision", False),
                     ("A3", "Two founders can spare the hours", False)],
        evidence="39% of skills change by 2030 (WEF) · ~40% of global employment AI-exposed (IMF 2024) · Malaysia self-employed ~3.12m (Dec 2024) · 11,000 engineering grads/yr",
        kill="Kill: training >50% of revenue for two quarters → accept it is a training business, and training is the trap.",
    ),
    "D": dict(
        name="Route D — The Wedge",
        logic="If we become the firm that prices firm power — with a range and a source — before 31 December 2028, then ApheliaX enters the one Malaysian market where a deadline, demand and an empty seat coincide.",
        outputs=["One paid X1 study (RM60–150k) for a developer or state",
                 "SBSP pre-feasibility case to ApheliaX's investment standard",
                 "One research partnership (UNITEN NEC lists SBSP)"],
        paths=[
            ("For the problem area",
             ["Firm-power options are priced and legible",
              "A buyer sees what a firm MWh costs across options",
              "Firmness is procured on evidence before 2028"]),
            ("For my career path",
             ["A defensible specialism with few rivals",
              "A study pipeline built on the policy clock",
              "A firm that can price what others only describe"]),
            ("For my community",
             ["A firm-power reference library — the registry itself",
              "Planners and regulators cite it",
              "A Malaysian firm-power record, not a foreign footnote"]),
        ],
        goals=["ApheliaX's first charged energy build", SHARED_GOAL],
        conf=["H", "H", "M", "H", "M", "L", "M", "M", "M", "H", "M", "M", "M", "L"],
        assumptions=[("A1", "The buyer buys a study, not a chat — ~95 buyers ≈ RM170k/yr", True),
                     ("A2", "Policy does not shift (CRESS reviewed 3-yearly, 15% cap)", False),
                     ("A3", "ApheliaX can build the asset, or partner for it", False)],
        evidence="CRESS access charge 20 sen/kWh firm vs 40 non-firm · COD ≤31 Dec 2028, no extension · DC demand 10,544 → 73,274 GWh · >10× connection charge · LSS6 2,650 MW",
        kill="Kill: no paid study by month 9, or CRESS changes to remove the firmness premium.",
    ),
}


def wrap(t, w):
    return "\n".join(textwrap.fill(p, w) for p in t.split("\n"))


def box(ax, x, y, w, h, text, fc="white", ec=BOX_EDGE, fs=8.2, bold=False,
        wrapw=23, lw=1.1, color=INK, rounding=0.7, z=2):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0.25,rounding_size={rounding}",
                                linewidth=lw, facecolor=fc, edgecolor=ec, zorder=z))
    ax.text(x + w / 2, y + h / 2, wrap(text, wrapw), ha="center", va="center", fontsize=fs,
            color=color, fontweight="bold" if bold else "normal", zorder=z + 1, linespacing=1.22)


def banner(ax, x, y, w, h, text):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.15,rounding_size=0.45",
                                linewidth=0, facecolor=BANNER, edgecolor=BANNER, zorder=3))
    ax.text(x + w / 2, y + h / 2, text.upper(), ha="center", va="center", fontsize=8.6,
            color="white", fontweight="bold", zorder=4)


def tag(ax, x, y, n, conf, size=2.25):
    fc, tc = CONF[conf]
    ax.add_patch(FancyBboxPatch((x - size / 2, y - size / 2), size, size,
                                boxstyle="round,pad=0.12,rounding_size=0.35",
                                linewidth=0.9, facecolor=fc, edgecolor="white", zorder=7))
    ax.text(x, y - 0.05, str(n), ha="center", va="center", fontsize=7.6,
            color=tc, fontweight="bold", zorder=8)


def arrow(ax, x1, y1, x2, y2, color=GREY, lw=1.25, rad=0.0, style="-|>", z=1):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle=style, mutation_scale=10,
                                 linewidth=lw, color=color, zorder=z,
                                 connectionstyle=f"arc3,rad={rad}", shrinkA=1.5, shrinkB=1.5))


def draw(R, key, fname=None, pdf=None):
    fig = plt.figure(figsize=(16.0, 10.6), dpi=150)
    fig.patch.set_facecolor("white")
    ax = fig.add_axes([0.012, 0.01, 0.976, 0.98])
    ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")

    # header
    ax.text(2.2, 96.4, "Theory of Change — " + R["name"], fontsize=15.5, fontweight="bold", color=NAVY, va="center")
    ax.text(2.2, 93.1, wrap(R["logic"], 150), fontsize=8.6, color="#3F3F3F", va="center", style="italic")
    ax.plot([2.2, 98.2], [90.6, 90.6], color="#C8D2DA", lw=1.0)

    # column headers
    hy = 88.3
    for x, t in [(11, "OUTPUTS"), (49.5, "OUTCOMES"), (89.5, "GOAL")]:
        ax.text(x, hy, t, fontsize=10.0, fontweight="bold", color=BANNER, ha="center", va="center")

    # geometry
    track_centers = [84.5, 60.5, 36.5]
    box_h = 9.4
    ox, ow = 2.2, 17.4
    bx = [24.0, 41.8, 59.6]
    bw = 14.6
    coll_x = 77.6
    gx, gw = 80.0, 18.4

    # outputs (first box is the leverage box, yellow)
    for i, (t, tc) in enumerate(zip(R["outputs"], track_centers)):
        y = tc - 3.25 - box_h / 2
        box(ax, ox, y, ow, box_h, t, fc=YELLOW if i == 0 else "white",
            ec=YELLOW_EDGE if i == 0 else BOX_EDGE, wrapw=26, fs=8.1)
        # output -> first box of its track
        ymid = y + box_h / 2
        arrow(ax, ox + ow + 0.25, ymid, bx[0] - 0.25, ymid, color=GREY)
        tag(ax, (ox + ow + bx[0]) / 2, ymid + 1.9, i * 3 + 1, R["conf"][i * 3])

    n = 0
    for ti, (head, cells) in enumerate(R["paths"]):
        tc = track_centers[ti]
        y = tc - 3.25 - box_h / 2
        banner(ax, bx[0], tc + 3.0, bx[2] + bw - bx[0], 2.9, head)
        for i, cell in enumerate(cells):
            is_lever = (ti == 0 and i == 0)
            box(ax, bx[i], y, bw, box_h, cell,
                fc=YELLOW if is_lever else "white",
                ec=YELLOW_EDGE if is_lever else BOX_EDGE, wrapw=22, fs=7.9)
            if i > 0:
                x1 = bx[i - 1] + bw + 0.2
                x2 = bx[i] - 0.2
                arrow(ax, x1, y + box_h / 2, x2, y + box_h / 2, color=GREY)
                tag(ax, (x1 + x2) / 2, y + box_h / 2 + 1.9, ti * 3 + i + 1, R["conf"][ti * 3 + i])
        # last box -> collector
        ymid = y + box_h / 2
        arrow(ax, bx[2] + bw + 0.2, ymid, coll_x - 0.15, ymid, color=GREY)
        tag(ax, (bx[2] + bw + coll_x) / 2, ymid + 1.9, 10 + ti, R["conf"][9 + ti])

    # collector line + into goal 1
    g1_y, g1_h = 63.0, 9.4
    top_y = track_centers[0] - 3.25
    bot_y = track_centers[2] - 3.25
    ax.plot([coll_x, coll_x], [bot_y - 1.3, top_y + 0.4], color=GREY, lw=1.25, zorder=1)
    arrow(ax, coll_x, g1_y + g1_h / 2, gx - 0.25, g1_y + g1_h / 2, color=GREY)
    tag(ax, gx - 1.5, g1_y + g1_h / 2 + 2.2, 13, R["conf"][12])

    # goals: two chained boxes
    box(ax, gx, g1_y, gw, g1_h, R["goals"][0], fc="white", ec=BOX_EDGE, fs=8.8, bold=True, wrapw=26)
    g2_y, g2_h = 41.0, 13.0
    box(ax, gx, g2_y, gw, g2_h, R["goals"][1], fc=NAVY, ec=NAVY, fs=9.6, bold=True,
        wrapw=25, color="white")
    arrow(ax, gx + gw / 2, g1_y - 0.2, gx + gw / 2, g2_y + g2_h + 0.2, color=GREY)
    tag(ax, gx + gw / 2, (g1_y + g2_y + g2_h) / 2, 14, R["conf"][13])

    # recommendation callout
    box(ax, gx, 24.0, gw, 12.5,
        "Recommendation: can you collaborate with the key stakeholders whose decisions you hope to change right from the start?",
        fc=YELLOW, ec=YELLOW_EDGE, wrapw=30, fs=7.7)

    # legend
    ly = 15.0
    ax.text(gx, ly + 4.6, "CONFIDENCE IN THE LINK", fontsize=7.4, fontweight="bold", color=NAVY)
    for i, (k, lab) in enumerate([("L", "Low"), ("M", "Medium"), ("H", "High")]):
        xx = gx + i * 6.3
        ax.add_patch(FancyBboxPatch((xx, ly), 2.3, 2.3, boxstyle="round,pad=0.1,rounding_size=0.3",
                                    facecolor=CONF[k][0], edgecolor="white", lw=0.8, zorder=3))
        ax.text(xx + 2.9, ly + 1.15, lab, fontsize=7.4, va="center", color="#333333")

    # assumptions strip
    ax.add_patch(FancyBboxPatch((2.2, 2.6), 73.0, 19.0, boxstyle="round,pad=0.25,rounding_size=0.7",
                                facecolor="#FBF8EC", edgecolor=YELLOW_EDGE, lw=1.1, zorder=2))
    ax.text(3.8, 19.6, "ASSUMPTIONS & UNCERTAINTY", fontsize=8.4, fontweight="bold", color="#8A6A0A")
    yy = 17.0
    for code, txt, fragile in R["assumptions"]:
        col = RED if fragile else "#333333"
        ax.text(3.8, yy, f"{code}  ", fontsize=7.8, fontweight="bold", color=col, va="top")
        ax.text(7.4, yy, wrap(txt, 96), fontsize=7.7, color=col, va="top",
                fontweight="bold" if fragile else "normal")
        if fragile:
            ax.text(74.6, yy, "★ MOST FRAGILE", fontsize=6.9, fontweight="bold", color=RED,
                    ha="right", va="top")
        yy -= 3.5
    ax.text(3.8, 6.6, "EVIDENCE: " + wrap(R["evidence"], 128), fontsize=7.0, color="#333333", va="top")
    ax.text(3.8, 3.6, wrap(R["kill"], 132), fontsize=7.0, color=RED, va="top")

    # credit
    ax.text(98.0, 1.0, "Template: Effective Thesis — effectivethesis.org  ·  Cetalabs, 15 December 2026",
            fontsize=6.8, color="#8A8A8A", ha="right", va="bottom")

    if fname:
        fig.savefig(fname, facecolor="white", bbox_inches="tight")
    if pdf:
        pdf.savefig(fig, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    import os
    out = "/workspace/cetalabs/toc"
    os.makedirs(out, exist_ok=True)
    with PdfPages(os.path.join(out, "toc-routes-pack.pdf")) as pdf:
        for k in ["A", "B", "C", "D"]:
            draw(ROUTES[k], k, fname=os.path.join(out, f"toc-route-{k}.png"), pdf=pdf)
    print("routes done")
