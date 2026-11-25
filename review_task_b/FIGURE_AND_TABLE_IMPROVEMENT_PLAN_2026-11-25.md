# Task B — figure and table improvement plan (first deliverable)

Task B thesis scientific coordinator · 2026-11-25 · branch `task-b/ncrna-review-2026-11-25`
Base commit `23c1289`. **PROPOSAL ONLY — nothing in this round changes a figure, a
chapter line, a source table or a numerical result.** No figure was re-rendered.

The compiled PDF has not been supplied yet, so every geometric statement below is
*computed* from the actual PDF canvas sizes, the actual `\includegraphics` widths and
the actual page geometry, not observed on a page. Items that genuinely need the PDF
are marked **[PDF]** and deferred.

---

## 0. Measured starting state

Page geometry, from `Thesis.tex` lines 70–75 (`lmargin=40mm, rmargin=25mm, vmargin=25mm`)
on A4: **portrait text block 145 mm wide**, ~235 mm of usable height for a float.
`lscape` swaps the dimensions, so inside `\begin{landscape}` the block is
**247 mm wide × 145 mm tall**. The document is `report`, `12pt`, and the chapter body is
single-spaced (`onehalfspacing` wraps only the TOC and the back matter, `Thesis.tex`
232–270 and 341–355).

| Fig | canvas on disk | include directive | rendered width | **scale** | panel title | in-plot annot |
|---|---|---|---|---|---|---|
| F-1 | 257.8 × 149.8 mm | `width=200mm` (landscape) | 200.0 mm | **0.776** | 6.6 pt | 5.3 pt |
| F-3 | 313.0 × 250.7 mm | `width=0.92\linewidth` (portrait) | 133.4 mm | **0.426** | **3.6 pt** | **2.9 pt** |
| F-4 | 256.4 × 220.4 mm | `width=0.88\linewidth` (portrait) | 127.6 mm | **0.498** | **4.2 pt** | **3.4 pt** |
| F-6 | 259.0 × 141.2 mm | `width=200mm` (landscape) | 200.0 mm | **0.772** | 6.6 pt | 5.2 pt |

Base type sizes are `FS_PANEL = 8.5`, `FS_ANNOT = 6.8`, `FS_LABEL = 7.6`, `FS_FOOT = 6.2`
(`04_figures/thesis_render/figstyle.py`). The rendered column is those values × scale.

**So the defect is not overflow and not a wrong figure size — it is downscaling.**
F-3 and F-4 are reduced to 0.43 and 0.50, which is why their panel titles land at
3.6 pt and 4.2 pt. F-1 and F-6 survive at 0.78 because they are given a landscape page.

### Root cause, quantified

Every script exports through `figstyle.export()`, which uses
`fig.savefig(..., bbox_inches="tight", pad_inches=0.06)`. With `bbox_inches="tight"`,
any text placed *outside* the axes — a long `suptitle`, a legend anchored well below the
axes, a prose footer — enlarges the saved canvas. A bigger canvas forced into a fixed
`\includegraphics` width is then scaled down further, shrinking the panels.

F-3 declares `figsize=(8.9, 6.45)` in = 226 × 164 mm but lands on disk at
**313 × 251 mm**: 1.38× wider and 1.53× taller than requested. Its inflator is a
**single unwrapped 150-character `suptitle`** (`fig_f3_architecture_map.py:173`).
F-4 declares `figsize=(8.55, 3.55)` in = 217 × 90 mm and lands at **256 × 220 mm**;
its inflators are the `suptitle` (`:170`) plus `fig.legend(..., bbox_to_anchor=(0.5, -0.66))`
(`:167`), which sits two-thirds of a figure height below the axes.

Verified directly, same interpreter and matplotlib as the shipped renders:

```
target canvas:   145.0 × 120.0 mm
bbox_inches=tight → 217.4 × 115.8 mm     (1.50× wider than asked)
no bbox_inches    → 145.0 × 120.0 mm     (exact)
```

This is the same mechanism already fixed for F-1 and F-6 at r8 by routing their prose
footers into the LaTeX captions. **For F-3 and F-4 that fix was applied in
`04_figures/thesis_render/` but never reached the chapter**, and on its own it would not
have helped much: with the footer commented out, F-3's canvas drops from 251 mm to
561 pt (190 mm) in *height* but stays ~900 pt (317 mm) *wide*, and since the portrait
include is width-constrained the scale only moves 0.426 → 0.420. The height was never the
binding constraint. **The width — i.e. the suptitle — is.**

### A second, independent problem: caption height

No `caption` package and no `\captionsetup` are loaded, so **figure captions set at the
document size, 12 pt**, while all four tables switch to `\scriptsize`/`\footnotesize`
*before* `\caption` and so get 8–10 pt captions. Figure captions are therefore the
largest text in the float, and two of them are very long:

| | caption | est. height @12 pt | est. height @`\footnotesize` |
|---|---|---|---|
| F-1 | 882 ch | 37 mm | 26 mm |
| F-3 | 1,559 ch | **112 mm** | 78 mm (portrait) / 46 mm (landscape) |
| F-4 | 1,546 ch | **111 mm** | 77 mm (portrait) / 45 mm (landscape) |
| F-6 | 925 ch | 39 mm | 27 mm |

Estimated at ~0.48 em average character width for the 12 pt roman and a 14.5 pt baseline;
**[PDF]** will settle it. On that arithmetic there is a problem in the two figures
already treated as finished:

- **F-1**: 116.2 mm of graphic + ~37 mm of caption = **153 mm into a 145 mm landscape block — over by ~8 mm.**
- **F-6**: 109.1 mm + ~39 mm = **148 mm — over by ~3 mm.**

Adding `\footnotesize` to those two captions brings them to 142 mm and 136 mm, inside the
block, and makes figure captions consistent with the table captions. This is the single
highest-value change in this plan and it is typographic only. I have **not** applied it.

---

## 1. F-3 — recommended: landscape page, rendered at final size, scale 1.000

F-3 is a five-track linear map of two molecules in published-reference coordinates. The
content is intrinsically wide and short, so a portrait page is the wrong frame for it: a
near-square 313 × 251 mm canvas squeezed into 133 mm is what produces 2.9 pt annotations.

**Proposal**

1. Give F-3 a landscape page, as F-1 and F-6 already have.
2. Re-render the canvas at **exactly 200 × 95 mm** and include it with `width=200mm`, so
   the scale is **1.000** and every declared point size is the delivered point size:
   panel titles **8.5 pt** (from 3.6), in-plot annotations **6.8 pt** (from 2.9).
3. Drop `bbox_inches="tight"` for this figure and set the margins explicitly with
   `subplots_adjust`, so the canvas cannot drift from 200 × 95 mm again.
4. **Delete the canvas `suptitle`.** It is a 150-character restatement of the caption's
   bold lead sentence; it is the width inflator and it is redundant in a thesis where
   every float is captioned. This removes the cause rather than working around it.
5. Move the legend from `bbox_to_anchor=(0.5, -0.185)` to a reserved in-canvas strip at
   the bottom of the figure, so it occupies planned space instead of growing the bbox.
6. Keep the two panels stacked (Ec67 above Ec86), each ~200 × 40 mm with a ~10 mm track
   gutter — about 5.5 mm per track, against roughly 2.4 mm today.

Height budget: 95 mm of graphic + 46 mm of `\footnotesize` caption = 141 mm against the
145 mm landscape block. That is only 4 mm of slack, so I would also trim the caption from
1,559 to ≤ 1,200 characters by moving the geometric pair rule and the deposit-level
provenance into the main text, where they are argued anyway. That yields ~130 mm and a
comfortable 15 mm margin. **The trimming is a prose edit and needs your approval; the
scientific content moves, none of it is dropped.**

Nothing in this touches a coordinate, a pair, an evidence class or a track definition.

## 2. F-4 — recommended: landscape page, rendered at final size, scale 1.000

Same remedy, same reasoning. Three panels side by side cannot work at 145 mm portrait
(~45 mm per panel, before axis labels).

**Proposal**

1. Landscape page; canvas **exactly 200 × 92 mm**; `width=200mm`; scale **1.000** →
   panel titles **8.5 pt** (from 4.2), annotations **6.8 pt** (from 3.4).
2. Keep the 1 × 3 arrangement and the `width_ratios=[1.18, 1.0, 1.0]`; each panel gets
   ~58 mm of plot width, enough for the identity line in (a) and the ranked bars in (b)/(c).
3. Drop `bbox_inches="tight"`; move the legend from `bbox_to_anchor=(0.5, -0.66)` into a
   reserved in-canvas strip.
4. Delete the canvas `suptitle` (redundant with the caption, and an inflator).
5. **The two load-bearing notes stay on the figure face**, as your §4 figure spec requires —
   but as short in-axes annotations rather than an out-of-axes prose footer, so they no
   longer inflate the canvas and they render at true 6.2–6.8 pt:
   - the **CM-relative FP definition** ("FP = significant and not in the proposed
     structure") inside panel (b), beside the PPV axis it qualifies;
   - the **missing depth-, diversity-, gap- and power-matched non-homologous control**
     (pending research request B) inside panel (a).
   These two are the reason F-4 was left alone at r8. In-axes placement satisfies the
   requirement and fixes the geometry at the same time.
6. Leave the `INSUFFICIENT_POWER` open grey point, its zero, and the observed/expected
   identity framing exactly as they are.

Height budget: 92 + 45 = 137 mm into 145 mm. Fits without caption trimming.

## 3. F-1 and F-6 — caption fix now; exact-size re-render optional

Both are legible at 6.6 pt and were verified at r8, and their originals are preserved in
`figures_task_b/review_scale_verified/`. Two items:

- **Recommended now (typographic):** add `\footnotesize` to both captions. This is what
  brings F-1 from ~153 mm to ~142 mm and F-6 from ~148 mm to ~136 mm, inside the 145 mm
  landscape block, and aligns them with the table captions. **[PDF]** confirms whether the
  overflow is real; the arithmetic says F-1 is the one at risk.
- **Optional:** re-render both at exactly 200 × 116 mm and 200 × 109 mm for scale 1.000,
  lifting panel titles 6.6 → 8.5 pt. This is within the typographic-only authorisation you
  gave at r8, but since both are accepted I would rather do it in the same pass as F-3/F-4,
  or not at all, than touch them twice.

## 4. Are real 2D RNA secondary-structure representations needed?

**My answer: add a 2D arc representation to F-3; do not add a conventional 2D layout
cartoon; and a predicted-vs-observed 2D pair is not available without a forbidden re-run.**

What the stored data actually supports — all read-only, no recomputation:

- `taskB_ncrna_architecture_followup_2026-11-24/tables/P02_observed_basepairs.tsv` holds
  **137 intramolecular RNA–RNA pairs already expressed in the published-reference ncRNA
  frame** — the same frame as F-3's axis and as the measured template intervals — across
  six deposits: 9I2F 32, 7V9U 30, 7XJG 28, 9S1F 22, 36HT 19, 9E8Z 6. By kind: 120 WC,
  11 wobble, 6 other.
- These are **nested helices, not a lone duplex**. 7V9U, for instance, carries a helix at
  16:42 → 20:38 and a closed hairpin at 43:61 → 50:54 alongside the long-range 15:64. A
  genuine 2D topology is therefore drawable from data already on disk.
- **F-3 currently draws about a tenth of it.** Its own source table is filtered to
  long-range pairs only: 3 for Ec67 (all 9I2F chain D) and 9 for Ec86 — which decompose as
  **6 canonical-register pairs plus 3 register variants**, so T-4's "Ec86 6 pairs" is
  correct and consistent, not a discrepancy.

Why an **arc** diagram and not a cartoon:

1. An arc over the existing linear axis keeps every pair at its coordinate, so each pair
   keeps its deposit, chain, WC/wobble/other kind and canonical-vs-variant register. A
   conventional 2D layout discards all of that.
2. The pairs differ between deposits of the same system — 7V9U 30 against 7XJG 28 — so a
   cartoon would have to commit to one consensus fold. Choosing it would be a new,
   unstated inference, and the chapter's whole architecture is that these evidence classes
   are never pooled.
3. It adds no new evidence class: same table, same geometric rule, same E1 grade.

Why **not** a predicted-vs-observed 2D comparison, which is the scientifically more
interesting version: the predicted counterpart is not stored. `B06_chain_comparison.tsv`
keeps only `n_predicted_pairs`, `predicted_mfe` and TP/FN/FP — no structure string. The
only stored `mfe_structure` strings are the 11 rows of `B05_eco1_wt_structures.tsv`, and
those are engineered Eco1 sublibrary construct regions, **different molecules from the
deposits**. Drawing the predicted fold would mean re-running RNAfold, which the operating
rules forbid. I am not proposing it.

Caveats that must sit on the face of any such panel: the deposited RNA entity is 81 nt
(Ec86) and 132 nt (Ec67) against published reference lengths of 169 and 131; the modelled
span is 38–63 nt; every retron deposit is a protein-bound post-synthesis complex; and
**0 of the 23,133 accepted RNAs is annotated from any deposit.**

## 5. Tables — density, typography, captions, placement

All four are single-page-safe. Measured:

| | rows | size | column spec | longest row | note |
|---|---|---|---|---|---|
| T-1 | 13 | `\footnotesize` | `l r X` | 156 ch | fine |
| T-4 | 17 | `\scriptsize` | `l c X c` | **314 ch** | densest; smallest type |
| T-5 | 17 | `\footnotesize` | `X r l` | 106 ch | fine |
| T-7 | 16 | `\footnotesize` | `X r r X` | 145 ch | worst wrapping |

Proposals, in priority order:

1. **T-4 is the one real density problem.** `\scriptsize` is 8 pt in a 12 pt document —
   below what most examiners accept for a body table — and it carries a 314-character row.
   Split it at the evidence boundary into **T-4a** (E1/E2 — observed and
   homology-transferred, 8 rows) and **T-4b** (E3/E4/E5 — comparative, predicted and not
   testable, 9 rows), and raise both to `\footnotesize`. The split falls along the grading
   axis the table already uses, so no cell content changes.
2. **T-7**: two `X` columns at ~55 mm each wrap to roughly 32 characters a line. Change
   the final `X` to a fixed `p{36mm}`, or demote the last column to a per-row note, so the
   numeric columns stop being squeezed.
3. **Float placement**: all four tables and all four figures are pinned with `[H]`. With
   124–165 mm blocks, `[H]` forbids migration and will leave large white gaps on the
   preceding page. Recommend `[htbp]` for the four tables. **Keep `[H]` on the figures** —
   inside `landscape` a `[p]` or `[t]` float can be flushed out of the rotated page, which
   is why they were set to `[H]` in the first place.
4. **Caption consistency**: figure captions at 12 pt against table captions at 8–10 pt is
   the most visible typographic inconsistency in the chapter. `\footnotesize` on the four
   figure captions fixes it and resolves the F-1/F-6 height problem at the same time.
5. `\caption[short]{long}` is already used throughout, so the List of Figures and List of
   Tables will be clean. No change.

## 6. Two scientific points the figures raise, for your decision

Neither is a layout matter and I have not acted on either.

**(a) F-3 and F-6 name different Ec67 deposits.** F-3's panel-a observed pairs come from
**9I2F** (`FIG_F3_SRC_…tsv`, `source_deposit` = 9I2F, chains D; plus 9S1F). F-6 uses
**9I2G** and 9S1F, and the F-6 caption states that "9I2G and 9S1F are the only Eco2/Ec67
deposits". The two IDs sit in disjoint tables — 9I2F appears in `P01`/`P02` of the
architecture follow-up and never in `B06`; 9I2G appears in `B06_chain_comparison.tsv` and
`B06_observed_pairs.tsv` and never in `P01`/`P02`. Either one is a transcription error for
the other, or there are three Ec67 deposits and F-6's "only" is wrong. I cannot resolve it
without a PDB lookup, which the operating rules exclude. **Flagged, not changed.**

**(b) Ec83/Eco4 may qualify for a third F-3 panel.** `T5_B1_template_label_per_reference.tsv`
reference 64, Retron-Eco4 (Ec83), carries `is_an_observed_measurement = yes`,
`has_resolved_structure = yes`, `p03_a1a2_transfer = yes` and a published template interval
of 76–154, and 9E8Z contributes 6 observed RNA–RNA pairs plus 2 observed RNA:DNA pairs in
published coordinates. So prediction, observation and measurement all exist for it.
**F-3's n = 2 is nonetheless correct as stated**, because its criterion is an observed
*long-range a1/a2* pair and Ec83's observed pairs are local (longest span 16 nt). Ec83
would make a scientifically useful third panel — the case where the a1/a2 window is
predicted and the template measured but **no** long-range pair is observed — but adding it
changes the figure's headline claim, so it is your call, not a correction.

## 7. Proposed order of work, on your approval

| # | Change | Type | Risk |
|---|---|---|---|
| 1 | `\footnotesize` on the four figure captions | typographic | none; fixes F-1/F-6 height |
| 2 | `[htbp]` on the four tables | placement | none |
| 3 | F-3 re-render: 200 × 95 mm exact, landscape, no suptitle, in-canvas legend | layout | re-render required |
| 4 | F-4 re-render: 200 × 92 mm exact, landscape, notes moved in-axes | layout | re-render required |
| 5 | T-4 split into T-4a/T-4b at `\footnotesize` | layout | no cell content changes |
| 6 | T-7 final column to `p{36mm}` | typographic | none |
| 7 | F-3 arc panel from `P02` observed pairs | **new content** | needs approval; no recomputation |
| 8 | F-3/F-4 caption trimming (prose to main text) | **prose** | needs approval |
| 9 | F-1/F-6 exact-size re-render to scale 1.000 | optional | they are already accepted |

Items 1, 2 and 6 are safe to do immediately. Items 3–5 are mechanical but should be
checked against **[PDF]**. Items 7 and 8 need your scientific sign-off. Item 9 I would
skip unless you want all four figures on one rendering convention.

## 8. Environment and preserved assets

- **Renderer**: `/home/borg/retron-rt-ncrna-compatibility-NOVEMBER/envs/rpi-P1206-prorb/bin/python`
  — Python 3.12.16, matplotlib 3.11.2. This is the interpreter that produced the shipped
  renders (it matches `figstyle.cpython-312.pyc`). The default `python3`, miniconda base and
  the `RNAformer` venv all **cannot** render: the first two have no matplotlib, and the
  third pairs matplotlib 3.7.2 with numpy 2.3.1, which fails on
  `numpy.core.multiarray failed to import`. Recorded so the renderer is not rediscovered
  each round.
- **Editable scripts**: `04_figures/thesis_render/` (thesis dimensions; F-3/F-4 footers
  already commented out) with `04_figures/drafts/` untouched as the originals. There is no
  separate "figure playground" directory; `thesis_render/` has been serving that role, and
  I would keep using it rather than create a third copy.
- **Preserved**: `figures_task_b/review_scale_verified/` (the r6-verified F-1/F-6),
  `04_figures/drafts/out/` (all four originals), and the four `FIG_*_SRC_*.tsv` source
  tables with their `SHA256SUMS`. No proposal in this document alters any of them.

## 9. Blockers

1. **No TeX engine on this machine** (`pdflatex`, `xelatex`, `lualatex`, `latexmk`,
   `tectonic`, `bibtex` all absent). Every geometric claim above is arithmetic. The
   caption-height estimates in particular rest on an assumed average character width, and
   the F-1 overflow margin is only ~8 mm, so **[PDF]** is what settles items 1, 3, 4 and 9.
2. **20 duplicate BibTeX keys** in `References.bib` (`mestre2020` ×6, `khan2025` ×5), four
   cited by this chapter. Unchanged and still reported rather than patched — it is not a
   Task B file.
3. The Ec67 deposit-ID conflict in §6(a) cannot be resolved inside the operating rules.

---

## 10. Regression found while integrating the remote branch (fixed)

The remote `task-b/ncrna-review-2026-11-25` had moved: commit `a789701` merged `main`
into it, bringing Task A's revision and an Overleaf round-trip (`8c47e09`
"Updates from Overleaf"). Integrated here by merge — no rebase, no force-push. All Task B
deliverables are byte-identical to `23c1289` across the merge
(`ncRNA_MOLECULAR_CHARACTERIZATION_REVIEW.tex`, `figures_task_b/`, `tables_task_b/`), and
`ncRNA_MOLECULAR_CHARACTERIZATION.tex` remains byte-identical to `origin/main`.

**The Overleaf sync re-enabled the original Task B chapter alongside the review chapter.**
`Thesis.tex` had gained an uncommented `\include{ncRNA_MOLECULAR_CHARACTERIZATION}`
immediately below the commented one that warns against exactly that. Compiling it would
have produced two ncRNA chapters in the PDF and **multiply defined all 7 shared labels** —
`ncrnamol:chapter` plus all six section labels (`:scope`, `:identity`, `:architecture`,
`:folding`, `:resources`, `:conclusions`) — so every `\ref{ncrnamol:…}` in the review
chapter would have resolved to the *original* chapter's numbering. Re-disabled, with the
reason recorded inline. This was the one change I made outside the plan, because it
contradicts a standing instruction and would have invalidated the PDF review it precedes.

Two further Overleaf changes are **left alone** as outside Task B, and noted only so they
are not a surprise in the compiled PDF: `\include{YARA_6x6_refined}` (renamed from
`YARA_6x6_chatGPT_refined`) and `\include{NOVEMBER_25_DL_PART}` were both un-commented and
will now compile.
