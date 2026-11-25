# Illustrated chapter review — reading the chapter as a thesis

**Baseline:** commit `3403243`, branch `task-c/native-correspondence-review-2026-11-25`.
**Read as:** a molecular biologist meeting these analyses for the first time, with no
knowledge of the internal project history. **No new analysis was run.**

---

## 0 · The one-sentence verdict

The chapter is now scientifically careful to a fault: in the course of answering the
review it has acquired a **methodological audit layer that competes with its biology**,
and the clearest symptom is that the weakest result in the chapter occupies the most
space.

| section | words | share |
|---|---:|---:|
| §1 molecular evidence | 658 | 10 % |
| **§2 retrieval** (incl. §2.2 at **920 words**, the longest subsection) | **1,759** | **27 %** |
| **§3 evolutionary congruence — the central comparison** | 1,068 | 17 % |
| §4 genomic architecture | 859 | 13 % |
| §5 site-level coadaptation | 1,406 | 22 % |
| §6 discussion | 684 | 11 % |

§2 reports a modest, heavily qualified retrieval margin and takes **1.6×** the space of
§3, which carries the chapter's central finding. That ratio should be inverted.

---

## 1 · Essential scientific revisions

### R1 — §2.2 reads as an audit, not a result *(highest priority)*

Six consecutive paragraphs on weighting, margin ratios, score correlations and an
exploratory stratification that concludes it establishes nothing. Every sentence is
defensible; the cumulative effect is that a reader cannot tell what was learned. The
biological content is three facts:

1. coarse descriptions of the RNA (its length, its nucleotide composition) rank the
   co-observed partner as well as its full sequence, or better;
2. a control that never looks at the RT at all does nearly as well;
3. the effect survives changing the counting unit, so it is not a redundancy artefact.

**Proposal.** Restructure §2.2 into *what was measured → what the controls show → what
that means*, roughly 450 words. Move to the paragraph level: the weighting comparison
becomes two sentences (the margin is stable, the controls' ranking is not); the
centroid-conditional observation becomes **two sentences or a footnote**, since by our own
pre-specified rule it is descriptive and cannot support inference; the margin-ratio
caution becomes a single clause. Nothing is deleted from the record — the detail lives in
`SCIENTIFIC_INTERPRETATION_ADDENDUM.md`.

### R2 — the reader is never told what an ncRNA "decoy" biologically is

§2.1 introduces decoys as "alternative candidate RNAs" and the same-genus pool as
taxonomic control. A molecular biologist will ask the obvious question the text never
answers: *are the decoys real retron ncRNAs from other systems, or arbitrary sequences?*
They are other families' real candidates. One sentence fixes this, and it changes how the
whole section reads: the task is "pick the right retron RNA out of other genuine retron
RNAs," which is a far more meaningful test than the text currently conveys.

### R3 — §5 never says what mutual information *is* in molecular terms

§5.3 is 493 words of permutation schemes. The quantity itself gets one sentence in §5.1.
A reader needs, once and concretely: *if a particular amino acid at RT position i tends to
occur with a particular nucleotide at RNA position j across many systems, that is a
statistical dependence between the two positions, and it could arise from physical contact
or from the two systems simply being related.* Then the null ladder becomes obvious rather
than procedural.

### R4 — the discussion's spine is stated but not used

The chapter's real intellectual contribution is the four-level separation — **molecular
identity → statistical correspondence → shared inheritance → molecular recognition**. The
discussion opens by naming only two of the four and then proceeds associatively. Making
those four levels the explicit skeleton, one short paragraph each, would convert the
discussion from a summary into an argument.

### R5 — remove the audit detail from the discussion

The W5 clarification now sits mid-discussion: *"whether they rest on the same underlying
observations cannot be settled from the retained tables, which record group sizes but not
group membership."* That is a provenance fact about our own tables, not biology, and it
stops the paragraph dead. Keep the scientific statement (the two analyses overlap in
families and are not independent replication); move the table-provenance sentence to the
methods or a footnote.

### R6 — cut the future-work list

The three numbered unresolved questions (≈120 words) are generic and read as a to-do list.
One sentence naming the single sharpest gap — that the experimentally supported Ec86
RNA-binding region lies outside the alignment any of these tests could see — carries more
weight than all three.

### R7 — the closing summary paragraph restates the opening of the discussion

Both say "much of the evolutionary signal is shared with neighbouring proteins." Delete
one.

---

## 2 · Figure and table improvements

### Figure 1 — retrieval controls
**Message is now right**, after W7: it shows what each control measures rather than which
score won. Two changes remain.

- **The panel (a) title says what the population is, not what the panel shows.** "1,520
  genus-validated queries, query-weighted" is a caption fragment. Make it the finding:
  *"Coarse descriptions of the RNA rank it as well as its full sequence."*
- **Mathematical and italic text renders in DejaVu Sans** while everything else is DejaVu
  Serif (confirmed in the embedded font list of figs 2 and 3). Set matplotlib's
  `mathtext.fontset` to `dejavuserif` so $\Delta r$ and $p$ match the body type. A
  one-line fix in `style_taskc.py`; it affects all three figures.

### Figure 2 — congruence comparator *(keep prominent — this is the chapter's centre)*
- Panel (c)'s bars are a 4×3 contingency of small integers. A **table would be read more
  accurately**, and removing panel (c) would release ~35 mm, easing the page-fit margin.
  Recommend: keep (a) and (b) as the figure, move the support counts into the §3 text as
  a single sentence (they already are: "0 RT / 9 neighbour / 6 indeterminate").
- Panel (b) has no y-axis: the 15 groups are unlabelled. A reader cannot tell which RNA
  family the large negative outlier belongs to. Adding family labels on the y-axis would
  make the panel interpretable rather than decorative.

### Figure 3 — MI null ladder *(keep prominent)*
The strongest figure in the chapter: the genus-versus-RT dissociation is visible in two
seconds. One change: **panel (b) is 44 % of the figure width to show that four nulls are
degenerate.** That is a methodological aside occupying a quarter of a main figure. Shrink
it to a narrow strip, or move it to supplementary and keep the sentence in text.

### Table 1 — per-family retrieval
Fine as is. Consider dropping the `TypeIIIA3` / `TypeIB1` rows' spurious precision (4 d.p.
on 13 and 15 queries).

### Table 2 — recurrent neighbouring-protein configurations
**This is the table that needs the most work, and the user's question is the right one.**

As written it is closer to a catalogue than to biological understanding, for one specific
reason: **the recurrent components are named but never described.** "SWIM-domain",
"WGR–HEAT-like", "CSD-like", "NikA-like" are opaque strings to most readers. The table
asserts recurrence and then asserts that recurrence proves nothing — a legitimate bounding
result, but one that costs ~70 lines and leaves the reader with no biology.

Two routes, and I recommend the first:

- **Keep it and say what the domains do elsewhere.** One clause per group — a
  zinc-binding module found in chromatin remodellers and DNA-repair proteins; a
  PARP-associated module; a cold-shock-type nucleic-acid-binding fold; a periplasmic
  metal-binding protein — each explicitly tagged *"in other systems; no retron-specific
  evidence here."* This turns the table into a real observation (several recurrent
  neighbours are nucleic-acid-binding modules, which is interesting precisely because it
  is *not* evidence) at a cost of about four lines.
- Or demote to supplementary and keep one sentence in §4.1.

Also missing: **the geometry is never defined.** "Two-protein interval" and "four-protein
interval" — between the RT and the RNA, or flanking the cassette? And the selection rule
for these two examples out of the whole survey is not stated.

### No new figures
Agreed, and none is proposed. The chapter has three figures and two tables for six
sections, which is right for a comparative chapter whose main results are negative or
bounding.

---

## 3 · Redundant material

| material | where it already lives | recommendation |
|---|---|---|
| **Ec86 residues 255–320 as a purified RNA-binding fragment** | `RT_MOLECULAR_CHARACTERIZATION.tex` lines 388–389 and 755, in `\label{rtmol:sub:eco2}` | **Cross-reference, don't re-introduce.** Task C's contribution is that none of those 66 residues lies within the 191-state core alignment — keep that, cite the rest. The label already exists, so **no change to another chapter is needed**. |
| **Same exact RT with different candidate RNAs** | Database chapter, "Variation in candidate RNAs associated with identical RT sequences" (31,907 RTs; 913 across-locus; 630 strict) | Task C §4.2 re-motivates this from scratch. It should open by citing that census and then state its *own* question, which is genuinely different (do the **neighbouring proteins** change too?). **Blocked: that subsection carries no `\label`** — see §4 below. |
| **Gene arrangement and architectural diversity** | Database chapter §"Genomic organization of candidate retron systems" | Already cross-referenced at line 661. Tighten §4.1's first paragraph so it states the *difference* (homology of neighbours, not position) in one sentence rather than three. |
| **RT fusion domains** | `rtmol:sec:arch`, already cited | Correct as is. |
| §2.2's weighting and conditional detail | `SCIENTIFIC_INTERPRETATION_ADDENDUM.md` | Compress in chapter (R1); the record is preserved. |
| §4.2's attrition detail (19 / 12 / 2 blockings) | — | Keep the one sentence; it is load-bearing for independence. |

---

## 4 · Compilation and layout

### Corrected: the duplicate-label defect I previously reported does not exist

I re-checked with comments stripped. The `rt-mining-characterization` occurrence in
`RT_MOLECULAR_CHARACTERIZATION.tex:8` is **inside a comment**. So is each of eight further
apparent duplicates. **There is no multiply defined active label anywhere in the compiled
set.** My earlier report was wrong; the chapter comment and
`BUILD_AND_COMPILE_STATUS.md` have been corrected.

### Pre-flight status of the compiled include set

| check | result |
|---|---|
| duplicate **active** labels | **0** |
| undefined references | **0** (`tab:units` is inside a comment in `Conclusion.tex:28`) |
| `\includegraphics` targets resolving | **18 / 18** |
| citation keys present in `References.bib` | **36 / 36** |
| environments balanced / brace depth | balanced / 0 |
| fonts in the three new figure PDFs | **subset-embedded**, no substitution risk |

### Overleaf preparation

**Minimal upload: 30 files, 10.2 MB** — `Thesis.tex`, `References.bib`, the 11 included
`.tex` files, and 17 referenced graphics. Also present in the worktree but **not needed**:
**28.6 MB of unreferenced images** and **41 uncompiled `.tex` files**. Uploading only the
minimal set is the fastest route to a first compile and avoids `ec86_paper copy.tiff`,
whose **space in the filename** is an avoidable hazard (it is referenced by nothing).

Three settings to get right on the first run:

1. **Compiler must run the glossary step.** `Thesis.tex` calls `\makeglossaries` and three
   `\printglossary` blocks, including a custom `symbols` glossary. With plain pdfLaTeX the
   abbreviation and symbol lists come out **empty**, not broken — use latexmk, and expect
   two or three passes before cross-references settle.
2. `subfigure` is obsolete and will warn. Harmless; do not change it now.
3. `academicons` is needed for the ORCID mark on the title page and is present in current
   TeX Live.

### Layout risk — real, and only a compile can settle it

Figure-plus-caption heights are estimated at **235, 234 and 222 mm** against a 247 mm text
block. Two have **2–3 mm clearance**, which is not a margin. Mitigations in priority order,
none requiring new analysis:

1. drop figure 2's panel (c) to a text sentence (**releases ~35 mm**, §2 above);
2. shrink figure 3's degenerate-null panel (**~15 mm**);
3. if a figure still floats to its own page, that is acceptable for figures 2 and 3 — but
   it must be *seen*, not predicted.

### One request for approval — the only change outside this chapter

To cross-reference the database chapter's same-RT/different-RNA census (§3 above), that
subsection needs a label. The minimal change is **one line** added to
`DATABASE_CHAPTER_FINAL_NON23_refined.tex` at line 327:

```latex
\subsection{Variation in candidate RNAs associated with identical RT sequences}
\label{subsec:rt-rna-multiplicity}        % <- the only addition
```

It adds a label, changes no text, renders no differently, and cannot alter that chapter's
output. **I have not made it.** If you would rather not touch that file at all, Task C can
instead name the finding in prose without a cross-reference — slightly weaker, but it
keeps the accepted chapter untouched.

---

## 5 · Sections I consider ready for your scientific review

| section | status |
|---|---|
| **§3 Evolutionary correspondence and linked inheritance** | **Ready.** The question is clear, the comparator is correctly framed as linked-history rather than a negative control, the sign/support distinction is explicit, and the operon qualification is now proportionate. This is the strongest part of the chapter. |
| **§5.3 Alignment-column MI and ancestry-preserving controls** | **Ready, after R3.** The genus-versus-RT dissociation is the chapter's cleanest discrimination and the figure shows it directly. It needs only the one-paragraph explanation of what MI measures. |
| **§5.5 What the tested representations can resolve** | **Ready.** The Ec86 argument — that the instrument could not have seen the one experimentally supported binding region — is the best single paragraph in the chapter. Trim only the duplicated set-up (§3 above). |
| §1 Molecular evidence | **Nearly ready.** Sound; needs only R2's one sentence on what a decoy is, placed in §2.1. |
| §4 Genomic architecture | **Not ready.** Depends on the Table 2 decision; the section's conclusions are legitimate but currently cost more than they deliver. |
| §2 Retrieval | **Not ready.** Scientifically correct and over-explained. R1 is the main piece of writing work in this round. |
| §6 Discussion | **Not ready.** Needs R4–R7: the four-level spine made explicit, the audit sentence removed, the future-work list cut, the duplicated summary deleted. |

**Nothing here requires new computation, and nothing requires reopening the evidence.**
The remaining work is writing, two figure adjustments, one table decision, and one
one-line label addition that is yours to approve.
