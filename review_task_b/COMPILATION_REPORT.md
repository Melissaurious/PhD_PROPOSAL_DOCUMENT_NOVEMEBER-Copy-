# Task B — compilation report

Branch `task-b/ncrna-review-2026-11-25` · 2026-11-25

## Outcome: **no PDF produced — the machine has no TeX engine**

This is a toolchain blocker, not a repository error and not a defect in the chapter.

```
pdflatex  NOT FOUND     xelatex   NOT FOUND     lualatex  NOT FOUND
latex     NOT FOUND     tectonic  NOT FOUND     latexmk   NOT FOUND
bibtex    NOT FOUND     biber     NOT FOUND
```

Searched `PATH`, `/usr/bin`, `/usr/local/bin`, `/opt/texlive*`, and the conda
installation. `dpkg -l | grep texlive` returns zero packages. Installing a TeX
distribution would be a large unrequested system change, so **no installation was
attempted**. Say the word and I will install TeX Live and produce the PDF, or you can
compile on Overleaf, where this repository already round-trips.

## What was done instead

Because the PDF could not be inspected, the chapter was validated **structurally**, which
covers most of what a first compilation would have caught. All checks pass.

| check | result |
|---|---|
| Brace balance (comments and `\{` excluded) | **0** net |
| Math-mode `$` balance, per line | no unbalanced lines |
| Environment balance (`figure`, `table`, `tabularx`, `landscape`, `enumerate`, `quote`) | all matched |
| `tabularx` column spec vs cells per row, brace-aware | 4 tables — **3, 4, 3, 4 columns, every row correct** |
| Every float has a caption, a short caption and a label | 8 of 8 |
| `\ref` targets resolve | 6 of 6, all local to the chapter — no cross-chapter dependency |
| `\cite` keys exist in `References.bib` | 8 of 8 resolve |
| `\includegraphics` files exist on disk | 4 of 4 |
| Includable-chapter hygiene (no `\documentclass`, `\usepackage`, `\begin{document}`, `\bibliography`) | clean |
| Preamble dependencies available in `Thesis.tex` | `graphicx`, `booktabs`, `tabularx`, `float`, `pdflscape` — all loaded |
| Every `\include` target in `Thesis.tex` exists | 11 of 11, plus `\input{Lists}` |

## Issues found and fixed during validation

1. **Landscape float placement.** F-1 and F-6 were initially `\begin{figure}[p]` inside
   `\begin{landscape}`. A deferred `[p]` float can be flushed *outside* the rotated page,
   putting a wide figure on a portrait page. Both switched to `[H]` (the `float` package
   is loaded), which pins each figure to its landscape page.

## Warnings to expect on first compilation

These are predictions from the source, not observed output.

1. **Duplicate BibTeX entries — pre-existing, repository-level.** `References.bib`
   contains **20 duplicate keys**; BibTeX will emit `Repeated entry` for each and resolve
   silently to one. Four are cited by this chapter: `carabias2024`, `crawford2025`,
   `khan2025`, `mestre2020`. **Not fixed here** — `References.bib` is not a Task B file,
   and editing it would change citations in every other chapter.
2. **`Overfull \hbox` in the four tables.** Likely in `ncrnamol:tab:architecture`
   (`\scriptsize`, four columns, long control descriptions). `tabularx` will wrap the `X`
   columns, so expect warnings rather than visible overflow.
3. **Float placement.** Four figures and four tables in one chapter; `[H]` is used
   throughout, so expect `float specifier changed` notices rather than drift.
4. **Undefined references on the first pass** — normal; resolves on the second run.
5. **Figure legibility, not a warning but a real defect.** F-1 and F-6 were rendered at
   review scale (F-1 is 1240 × 585 pt). Scaled into the thesis they set their smallest
   annotations near 4–5 pt. They should be re-rendered at thesis column width before
   approval. Typographic only — no scientific value would change.

## How to build the preview

`Thesis.tex` on this branch already includes the revised chapter between Task A
(`RT_MOLECULAR_CHARACTERIZATION`) and Task C (`TASK_C_NATIVE_RT_NCRNA_CORRESPONDENCE`).
The original chapter is left commented out immediately beside it, so the two can never
compile together.

```sh
pdflatex Thesis && bibtex Thesis && pdflatex Thesis && pdflatex Thesis
```

If the full thesis fails for reasons outside Task B, a Task B-only preview can be built
without touching any unrelated file by creating a wrapper that reuses the existing
preamble and includes only this chapter.
