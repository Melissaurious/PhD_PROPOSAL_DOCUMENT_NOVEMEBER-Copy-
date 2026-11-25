# Build and compile status — Task C review branch

**Date:** 2026-11-25 · **Branch:** `task-c/native-correspondence-review-2026-11-25`

## The compile could not be run, and the cause is the host, not the thesis

The request asks for the document to be compiled and the PDF inspected "where the
necessary environment and dependencies are available." They are not available here.

```
pdflatex   not installed        latexmk    not installed
bibtex     not installed        biber      not installed
makeindex  not installed
TEXMF trees (/usr/share/texmf*, /usr/local/texlive):  none
```

There is **no TeX distribution on this machine at all** — not a missing package, not a
broken path. `kpsewhich` reports every required package absent (`glossaries`,
`academicons`, `subfigure`, `arabtex`, `todonotes`, `threeparttable`, `siunitx`,
`cleveref`, `tabularx`) for the same reason. No conda environment carries one either.

Installing a TeX distribution is outside the authorised scope of this work, so the
compile is **reported, not worked around**. No accepted chapter was altered to make a
build succeed.

## What was verified instead

Everything checkable without a TeX run was checked mechanically on the edited chapter.

| check | result |
|---|---|
| `\begin` / `\end` environment balance | all balanced |
| net brace depth | 0 |
| labels defined in this chapter | 26, **no duplicates** |
| internal `\cref` / `\ref` targets | 7, all resolve locally |
| external reference targets | 6, all defined in chapters `Thesis.tex` includes |
| citation keys | 5, all present in `References.bib` |
| `\includegraphics` targets | 3, all present as PDF on disk |
| packages used by new content | `graphicx`, `booktabs`, `cleveref` — all loaded by `Thesis.tex` |
| banned superseded identifiers in prose | 0 (`30,886`, `PAIR-ELIG`, `16,458`, `17,325`, `30,924`) |
| internal project vocabulary in prose | 0 ("Task C", "producer", "vacuous", "HIGH-labelled") |

### Page-fit arithmetic, done by hand because no renderer was available

Text block is 145 × 247 mm. `\baselinestretch` is 1.75 at 12 pt, so a caption line
costs ≈ 7.4 mm — captions are expensive in this template, and two figures overflowed
the text block on the first attempt. Figures and captions were cut until each fits:

| figure | graphic | caption | total | limit 237 mm |
|---|---:|---:|---:|---|
| `fig1_retrieval_controls` | 138 mm | 10 lines | 220 mm | fits |
| `fig2_congruence_comparator` | 152 mm | 9 lines | 227 mm | fits |
| `fig3_mi_null_ladder` | 132 mm | 11 lines | 222 mm | fits |

This is an estimate, not a render. **The float placement still needs to be checked
against a real PDF**, and it is the first thing to look at when a build is possible.

## Correction: the "duplicate label" I previously reported does not exist

An earlier version of this note reported `rt-mining-characterization` as defined in two
included chapters. **That was wrong.** The occurrence in
`RT_MOLECULAR_CHARACTERIZATION.tex:8` is inside a LaTeX comment, so the only active
definition is `DATABASE_CHAPTER_FINAL_NON23_refined.tex:2`, and the cross-reference
resolves unambiguously. No change to any accepted chapter is needed for it.

A label-wide sweep of the compiled include set, with comments stripped, returns:

| check | result |
|---|---|
| duplicate **active** labels | **0** (8 further apparent duplicates are also commented-out lines) |
| undefined references | **0** (the only candidate, `tab:units`, sits inside a comment in `Conclusion.tex:28`) |
| missing graphics | **0** of 18 referenced |
| missing citation keys | **0** of 36 used |

## To build, when a TeX distribution is available

```bash
cd /home/borg/PhD_THESIS_TASK_C_WORKTREE
pdflatex -interaction=nonstopmode Thesis.tex
makeindex -s Thesis.ist -t Thesis.alg -o Thesis.acr Thesis.acn
makeindex -s Thesis.ist -t Thesis.slg -o Thesis.syi Thesis.sbl
makeindex -s Thesis.ist -t Thesis.glg -o Thesis.gls Thesis.glo
bibtex Thesis
pdflatex -interaction=nonstopmode Thesis.tex
pdflatex -interaction=nonstopmode Thesis.tex
```

Then inspect, in this order: the three new floats' placement and whether any is pushed
to a page of its own; the multiply-defined-label warning above; `\cref` output for the
six external targets; and `Overfull \hbox` warnings on the new table, whose widest
column is the RNA-family name.

## Figures

Built with `matplotlib 3.10.5` from `/home/borg/miniconda3/envs/retron_tradicional`
(no plotting stack exists in the default interpreter). Each figure writes a vector PDF
master, a 300 dpi PNG preview and a `*.sources.tsv` provenance sidecar recording the
source tables with their SHA-256, the build time, the commit, the plotting script and
the rendered size in millimetres.

```
figures_task_c/src/style_taskc.py                 house style, palette, save helper
figures_task_c/src/fig1_retrieval_controls.py
figures_task_c/src/fig2_congruence_comparator.py
figures_task_c/src/fig3_mi_null_ladder.py
figures_task_c/drafts/*.pdf  *.png  *.sources.tsv
```

Rebuild all three:

```bash
cd /home/borg/PhD_THESIS_TASK_C_WORKTREE/figures_task_c
for f in src/fig*.py; do /home/borg/miniconda3/envs/retron_tradicional/bin/python "$f"; done
```

**No new biological computation.** Every plotted value is a stored cell of a source
table, or a difference of two stored cells. The source tables were confirmed
byte-identical to the producing originals before use.

The categorical palette is Okabe-Ito-derived, re-stepped so that no adjacent pair falls
in the colour-vision-deficiency floor band, and validated rather than eyeballed:
lightness, chroma, CVD separation (worst adjacent deutan ΔE 11.0) and normal-vision
separation all pass; one hue sits below 3:1 contrast against white and is therefore
always accompanied by a direct value label. Marker shapes differ between series, so the
figures survive greyscale printing.
