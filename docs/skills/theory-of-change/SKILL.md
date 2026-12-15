name: theory-of-change
description: Build, compare or revise a Theory of Change in the Effective Thesis idiom — Outputs → three outcome tracks (problem area, career path, community) → a two-step Goal, with numbered confidence-tagged causal links, yellow leverage boxes, assumptions and kill criteria. Use when someone asks for a ToC, wants to choose between routes, or when a plan's logic needs testing. Living document — versioned, revisited on triggers.

---

# Theory of Change — the Effective Thesis canvas

A ToC is not a plan. It is **a set of claims about how what you make becomes what you want**, laid out so someone can argue with each arrow.

The template: **Outputs** (one column) → **Outcomes** in three parallel tracks with blue banner headers — *For the problem area*, *For my career path*, *For my community* — → a right-hand **collector line** → a **two-step Goal**. Every box is an outcome, every arrow is a claim, and every arrow carries a **numbered tag coloured by confidence** (Low / Medium / High). Yellow boxes mark the points **you directly control**. A yellow callout on the right carries the one rule: *"Recommendation: can you collaborate with key stakeholders whose decisions you hope to change right from the start?"* The subtitle states the design principle: *"Lay out pathway to impact across different dimensions + assumptions & uncertainty."*

It is a **dynamic document**: versioned, dated, revised when a gate is met or missed, an assumption falls, or the goal changes.

---

## When to use

- someone asks for a theory of change, logic model, pathway to impact, "route", or "which way should we go"
- 2+ candidate routes need a choice made on evidence
- a plan exists but nobody has named what must be true for it to work
- a checkpoint review (gate) is due

## When not to use

- financial modelling → canvas / spreadsheet
- a funder's mandatory logframe → use their format, cite this

---

## Rules

1. **Outputs are artefacts you control; outcomes are things other people do.** "Built a community" is not an output.
2. **The Goal is a state of the world, not an organisation**, and it comes in two steps: a near goal you can reach in 12 months and an ultimate goal that would still matter if you stopped.
3. **Three tracks, every time.** Problem area, career path, community. A ToC with only the first is a fundraising story.
4. **Three dominoes per track.** Each track is a chain A → B → C, each box ≤14 words, each a change a third party could notice.
5. **Every arrow is a claim and gets a confidence tag.** Number the arrows 1..N in reading order. Colour by how sure you are the link holds — **High** (evidence or direct experience), **Medium** (plausible, partly evidenced), **Low** (an assumption in disguise). Put the legend on the canvas.
6. **Yellow = leverage.** At most 3–4 yellow boxes per canvas: the outputs and first outcomes you directly control. Everything else is white.
7. **Cite or write "unknown".** No invented numbers, no false precision. One evidence line under the track, with dates.
8. **Assumptions are ranked.** Three per route, one marked ★ MOST FRAGILE, each falsifiable within 90 days (say what would show it false).
9. **Gates and kill criteria have dates and numbers.** A route that cannot fail cannot be chosen.
10. **Stakeholders on the canvas** — the callout is part of the diagram, not a footnote.
11. **Dynamic.** Version header (v0.1, date) + changelog; never delete an old version.
12. **Honest disagreement.** Where evidence cuts against the user's belief, state the number in the document.

---

## The process — six passes

### Pass 1 · Frame (5 min)
Goal in two steps: `Near` (≤12 words, 12 months) and `Ultimate` (≤12 words, a state of the world).
Logic in one sentence: **If** …, **then** …, **because** … . Two "ands" = two routes.

### Pass 2 · Outputs (10 min)
Exactly three countable artefacts in the Outputs column. The first is usually your leverage box (yellow). Give a number and a date where possible.

### Pass 3 · Outcomes — three tracks of three (20 min)
For each track write a chain of **three** boxes:
- **A** — the first change (often the one you can influence directly → yellow)
- **B** — the second change, one step removed
- **C** — the end state in that dimension
Keep each ≤14 words. A third party should be able to notice it happened.

### Pass 4 · Arrows, confidence and evidence (20 min)
- Draw one arrow per link: output → track A (three arrows), A → B, B → C in each track, C → the collector line (three), collector → near goal, near goal → ultimate goal.
- Number them 1..N in reading order, then assign H / M / L. Write the assignments as a list in the doc so they can be argued with.
- Build the evidence line: 3–5 facts, each with a number, a source and a date. Never more precise than the source.
- Write the three assumptions; mark ★ the one the route hangs on.

### Pass 5 · Gates and kill criteria (10 min)
One indicator per output; gates at 8 weeks / month 9 / month 12; conditional kill sentences (`If <observable> by <date>, then <stop or change>`). Name the single hinge assumption shared by all routes.

### Pass 6 · Render and validate (15 min)
Render the canvas. Then **read the PNG back and list every overlap, clipped label or dangling arrow, and fix it before sharing**. A diagram nobody can read is not a diagram.

---

## Canvas layout (the geometry that works)

Matplotlib, no browser. 16 × 10.6 in, axes 0–100 in both directions, `text.parse_math = False`.

| Element | Coordinates | Style |
|---|---|---|
| Title + logic sentence | y 96.4 / 93.1, left 2.2 | navy `#1C3D5A`, logic in italic grey |
| Column headers | y 88.3: OUTPUTS x 11 · OUTCOMES x 49.5 · GOAL x 89.5 | blue `#2F6FA8`, bold |
| Outputs boxes | x 2.2, w 17.4, h 9.4, centred on each track | white, or yellow for the leverage output |
| Track banners | x 24 → 74.2, h 2.9, at `track centre + 3` | banner blue `#2F6FA8`, white bold caps |
| Track centres | y 84.5 / 60.5 / 36.5 | |
| Outcome boxes | x 24.0, 41.8, 59.6; w 14.6; h 9.4; y = centre − 3.25 − h/2 | white; first box of track 1 yellow |
| Yellow | fill `#FBF0C4`, edge `#C9A227` | leverage only |
| Collector | vertical line x 77.6 from just below the last box to above the first | grey, 1.25 |
| Near goal | x 80 → 98.4, y 63, h 9.4 | white, bold |
| Ultimate goal | x 80 → 98.4, y 41, h 13 | navy fill, white bold |
| Arrow tags | centred on each arrow, offset +1.9 above; size 2.25 | Low `#F4E7A6` · Medium `#F7C79A` · High `#B7E2AE`, white edge |
| Recommendation | x 80 → 98.4, y 24, h 12.5 | yellow, 7.7pt |
| Legend | y 15, x 80: "CONFIDENCE IN THE LINK" + 3 swatches L/M/H | |
| Assumptions strip | x 2.2 → 75.2, y 2.6, h 19 | cream `#FBF8EC`, amber edge; ★ in red at right |
| Credit | bottom right, y 1.0 | "Template: Effective Thesis — effectivethesis.org" |

Checks learned the hard way: tags need ≥3 units of gap between boxes (w 14.6 leaves 3.2); the collector line must reach above the **first** track or arrow 10 dangles; extend it 1.3 below the last; keep headers clear of box borders by ≥1.4 units; put numbers in the gaps, never on box corners.

---

## Output shape (markdown)

```
# <n> · Theory of Change — <N> routes, one template
Version v0.1 · <date> · Status: options for <name>

## 1 · The template, restated
## 2 · What is true before we choose  (F1..Fn)
## 3 · Route A — "<name>"
   Near goal / Ultimate goal · logic sentence
   | Track | A | B | C |
   | For the problem area | … | … | … |
   | For my career path   | … | … | … |
   | For my community     | … | … | … |
   Arrow confidence: 1 H · 2 M · 3 L … (and why)
   Assumptions (★ most fragile) · Evidence · Kill criteria · Stakeholders
   ![route A](link)
## 4 · Comparison — scored, not argued
## 5 · The single assumption to test first
## 6 · What I will not pretend
## 7 · Sources
## 8 · Changelog
```

---

## Dynamic rules

| Trigger | Action |
|---|---|
| Gate met | move the gate, write what changed, bump version |
| Gate missed | never quietly move the gate: write why, then re-cut the route or kill it |
| Assumption falsified | mark ✗ with date; re-derive downstream boxes; re-score if the ★ one falls |
| Goal changes | update both goal boxes and every goal mention; log it |
| New route | add a canvas, a scored column, and re-number its arrows; never replace silently |
| Confidence change | if an arrow's tag moves H→L, that is a finding: note it in the changelog |
| 90 days idle | any box that has not moved is an assumption, not an outcome |

Changelog: `date | version | what changed | why`.

---

## Red flags

- an output without a number; an outcome that is the organisation doing something
- a goal that is a company, a product or a raise
- no community track; a track with fewer than three boxes (it is a hope, not a pathway)
- every arrow tagged High; no Low anywhere (you are not being honest)
- assumptions not falsifiable in 90 days; evidence without a link
- gates without dates; no kill criteria
- tags covering text, or a collector that never reaches the goal — check the PNG

---

## References

- Effective Thesis — ToC template. https://www.effectivethesis.org
- Brest, P. (2010). *The Power of Theories of Change*. SSIR 8(2), 47–51. https://ssir.org/articles/entry/the_power_of_theories_of_change
- Kania, J., Kramer, M. & Senge, P. (2018). *The Water of Systems Change*. FSG. https://www.fsg.org/resource/water_of_systems_change/
- Raffiee, J. & Feng, J. (2014). *Should I Quit My Day Job? A Hybrid Path to Entrepreneurship*. AMJ 57(4).
