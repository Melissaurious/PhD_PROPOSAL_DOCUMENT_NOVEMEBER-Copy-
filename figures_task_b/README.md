# Task B figures — provenance

Branch `task-b/ncrna-review-2026-11-25`. **All figures are DRAFT and not yet approved.**

## Two sets, deliberately

| directory | what it holds |
|---|---|
| `review_scale_verified/` | the **original verified r6 renders** of F-1 and F-6, byte-identical to the accepted handoff. Preserved unchanged for provenance. |
| `drafts/` | what the chapter includes. F-1 and F-6 are **thesis-dimension re-renders**; F-3 and F-4 are still the verified r6 assets, byte-identical to the handoff. |

Source of the verified assets:
`/home/borg/retron-rt-ncrna-compatibility-FINAL/REVIEW/TASK_B_THESIS_WORKSPACE_2026-11-25/09_handoffs/TASK_B_FIGURES_TABLES_HANDOFF_2026-11-25.zip` (r6).

**No scientific analysis was rerun and no source table changed.** The F-1 and F-6
source tables still match their render-time SHA-256 values.

## Why F-1 and F-6 were re-rendered (typographic only)

Every figure declared a sensible `figsize`, but each also carried a long prose footer
placed *outside* the axes. With `bbox_inches="tight"` that footer expanded the saved
canvas far beyond the declared size — F-1 by 1.8× — and LaTeX then scaled the whole
image down to fit the text block, taking the panels with it. Measured effect at the
original include widths:

| figure | panel title | axis labels | in-plot notes |
|---|---|---|---|
| F-1 (before) | 4.6 pt | 4.1 pt | 3.4 pt |
| F-6 (before) | 5.1 pt | 4.5 pt | 3.7 pt |
| **F-1 (now, at 200 mm)** | **6.6 pt** | **5.9 pt** | 5.3 pt |
| **F-6 (now, at 200 mm)** | **6.6 pt** | **5.9 pt** | 5.3 pt |

Changes made, all typographic:

1. The prose footer and, in F-6, three further prose blocks were routed to a no-op and
   now live in the LaTeX caption and the body text. **No wording was lost** — it moved
   from a 6.8 pt bitmap into the thesis body font.
2. `figsize` set toward the final display size; F-6's legend anchor and row spacing
   re-tightened for the shorter canvas; F-6's panel-a title shortened (it had been
   colliding with panel b's title); F-6's suptitle wrapped to two lines.
3. **A reproducibility defect was found and fixed in F-6.** Its row order came from
   `sorted({set}, key=...)` where three systems tie at 100 %. Set iteration order is
   hash-randomised per process, so the same script produced a *different row order on
   every run*. A deterministic tie-break on the system name was added; three
   consecutive renders now produce a byte-identical PNG. Values were never affected.

Re-render scripts: `…/TASK_B_THESIS_WORKSPACE_2026-11-25/04_figures/thesis_render/`.
The original scripts in `04_figures/drafts/` are untouched.

## Remaining blocker — F-3 and F-4

Inspection shows the **same defect, worse**, but the remedy is not typographic:

| figure | panel title | axis labels | in-plot notes |
|---|---|---|---|
| F-3 | **3.6 pt** | 3.3 pt | 2.7 pt |
| F-4 | **4.2 pt** | 3.8 pt | 3.1 pt |

They were left unchanged because fixing them properly is a re-layout, not a rescale:

- **F-3** is two stacked panels. At its canvas aspect it is 251 mm tall; in landscape
  the page is only 145 mm high, and in portrait it must shrink to 0.56× to fit.
- **F-4**'s three note blocks are *required on the figure face* — they carry the
  CM-relative FP definition and the missing-matched-control warning. They cannot be
  moved to the caption, and they are what makes the canvas 220 mm tall.

Both need their text re-wrapped for a narrower column, which changes layout and should
be reviewed against a compiled PDF rather than done blind.

## Caption lengths

F-1's and F-6's captions were trimmed so figure plus caption fit a landscape page
(figure 110 mm and 104 mm, leaving 35 mm and 41 mm). Nothing was lost: every value,
denominator, control and falsification criterion removed from those two captions is
stated in Sections~\ref{ncrnamol:sec:identity} and~\ref{ncrnamol:sec:folding}.

`approved/` is intentionally empty: no figure has been approved.
