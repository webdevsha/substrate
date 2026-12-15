#!/usr/bin/env python3
"""Two-panel figure: how Substrate opens for pay, and what to build."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

plt.rcParams["text.parse_math"] = False

NAVY = "#1C3D5A"; BLUE = "#2F6FA8"; INK = "#1A1A1A"; GREY = "#6B6B6B"
YEL = "#FBF0C4"; YEDGE = "#C9A227"
GREEN = "#E4F1E2"; GEDGE = "#6B9E6B"
FIG = "#F4F7FA"; FEDGE = "#B9C7D4"

fig = plt.figure(figsize=(15.0, 8.2), dpi=150)
fig.patch.set_facecolor("white")

# ---------------------------------------------------------------- left: ladder
ax = fig.add_axes([0.02, 0.05, 0.44, 0.88])
ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")
ax.text(0, 97, "HOW IT OPENS FOR PAY", fontsize=12.5, fontweight="bold", color=NAVY)
ax.text(0, 92.5, "Free shows the claim. Paid runs the claim against your number.",
        fontsize=8.6, color=GREY, style="italic")

rows = [
    ("INSTITUTION LICENCE", "RM60–150k / yr", "unlimited · onboarding · a training day · cite the method", NAVY, "white"),
    ("TEAM", "RM1,500/mo  or  RM15–40k/yr", "5 seats · private claims · shared project links · quarterly calibration", FIG, INK),
    ("SEAT", "RM299/mo  (≈US$66)", "the five verbs: BAND · RANK · STRESS · SAVE · SHEET · 5 projects", YEL, INK),
    ("READ  —  free, no account", "RM0", "claim pages · grades · ranges · sources · one demo model", GREEN, INK),
]
y = 10.0
h = 17.0
gap = 3.4
for i, (name, price, inside, fc, tc) in enumerate(rows):
    yy = y + i * (h + gap)
    ax.add_patch(FancyBboxPatch((0, yy), 100, h, boxstyle="round,pad=0.4,rounding_size=1.2",
                                facecolor=fc, edgecolor=(YEDGE if fc == YEL else FEDGE), lw=1.3))
    ax.text(3, yy + h - 4.6, name, fontsize=9.4, fontweight="bold", color=tc if fc == NAVY else NAVY)
    ax.text(97, yy + h - 4.6, price, fontsize=8.8, fontweight="bold",
            color=tc if fc == NAVY else "#1F4A2A", ha="right")
    ax.text(3, yy + 4.0, inside, fontsize=7.9, color=(tc if fc == NAVY else "#333333"))

# arrows between rungs, labelled with the trigger
for i in range(3):
    y0 = y + i * (h + gap) + h
    ax.add_patch(FancyArrowPatch((13, y0 + 0.2), (13, y0 + gap - 0.2), arrowstyle="-|>",
                                 mutation_scale=9, lw=1.2, color=GREY))
lab = ["pay after one assessment", "second team asks in", "agency wants a licence"]
for i, t in enumerate(lab):
    y0 = y + i * (h + gap) + h
    ax.text(16.5, y0 + gap / 2, t, fontsize=7.2, color=GREY, va="center")

# ---------------------------------------------------------------- right: build
ax2 = fig.add_axes([0.51, 0.05, 0.47, 0.88])
ax2.set_xlim(0, 100); ax2.set_ylim(0, 100); ax2.axis("off")
ax2.text(0, 97, "WHAT TO BUILD   ·  4 weeks  ·  31 hours", fontsize=12.5, fontweight="bold", color=NAVY)
ax2.text(0, 92.5, "Astro static + Cloudflare Pages Functions. No auth, no DB, no checkout.",
         fontsize=8.6, color=GREY, style="italic")

# week header
WW = 15.5
for w in range(4):
    ax2.text(35 + w * WW + 6.8, 86, f"WEEK {w+1}", fontsize=7.6, fontweight="bold",
             color=BLUE, ha="center")
    ax2.plot([35 + w * WW, 35 + w * WW], [8, 84], color="#E2E8EE", lw=0.9, zorder=0)
ax2.plot([35 + 4 * WW, 35 + 4 * WW], [8, 84], color="#E2E8EE", lw=0.9, zorder=0)

items = [
    ("B1  Registry claim pages", 5, 0, "the free layer · 15 pages now"),
    ("B2  Claim sheet (PDF/XLSX)", 4, 0, "the artefact a TTO forwards"),
    ("B3  Engine API  /band", 6, 1, "the paid verbs, server-side"),
    ("B4  Licence tokens, by hand", 3, 1, "invoice → token · no signup"),
    ("B5  The workspace (a project)", 8, 2, "my numbers, not the demo's"),
    ("B6  Stress table + /start", 5, 3, "three tiers · invoice me"),
]
row_h = 10.4
top = 80
for i, (name, hrs, wk, note) in enumerate(items):
    yy = top - (i + 1) * row_h
    ax2.add_patch(FancyBboxPatch((0, yy), 100, row_h - 2.6, boxstyle="round,pad=0.25,rounding_size=0.9",
                                 facecolor=FIG, edgecolor=FEDGE, lw=0.8, zorder=1))
    ax2.text(2, yy + 5.6, name, fontsize=8.8, fontweight="bold", color=INK, va="center")
    ax2.text(2, yy + 2.1, note, fontsize=7.2, color=GREY, va="center")
    # bar
    bx = 35 + wk * WW + 1.0
    ax2.add_patch(FancyBboxPatch((bx, yy + 3.4), 13.0, 4.4, boxstyle="round,pad=0.2,rounding_size=0.8",
                                 facecolor=YEL, edgecolor=YEDGE, lw=1.0, zorder=3))
    ax2.text(bx + 6.5, yy + 5.6, f"{hrs} h", fontsize=8.0, fontweight="bold", color="#6A4E07",
             ha="center", va="center", zorder=4)

note = ("DO NOT BUILD YET:  checkout · accounts/passwords · a database · a crawler · a chat box · "
        "a marketplace · the network layer (needs 200 claims + 10 seats + 5 inbound asks a month)")
ax2.add_patch(FancyBboxPatch((0, 0), 100, 6.6, boxstyle="round,pad=0.3,rounding_size=1.0",
                             facecolor="#FBF1F1", edgecolor="#D9A3A3", lw=1.0))
ax2.text(2, 3.4, note.replace(" · a marketplace", "\n· a marketplace"), fontsize=7.2, color="#8C3030", va="center")

fig.savefig("/workspace/cetalabs/toc/open-engine.png", facecolor="white", bbox_inches="tight")
print("ok")
