# Change log — focused scientific-writing revision

**Baseline:** `67370af`. **Scope:** writing, two tables, three figure layouts, one
approved label. **No new analysis, no new numerical claim, no producing dataset touched.**
Every number below already existed in the chapter or in a verified source table.

---

## 1 · §2.2 compressed — from an audit to a result

**Biological purpose.** A reader should finish this subsection knowing what the retrieval
experiment tested and what it showed. Previously they finished it knowing how we weighted
queries.

**920 → 671 words (−27 %).** Secondary material moved to a new
`\section{Supplementary methods and sensitivity analyses}` at the end of the chapter:
the cluster-weighting arithmetic, the centroid-conditional analysis with its failed
negative control, and the genus-validation population figures.

**I did not reach 450 words, and the reason is substantive.** What remains is: the two
headline results with their denominators; the four control values; the interpretation;
the robustness check; the per-family heterogeneity, which is a real finding (only two of
seven families exceed chance, and the one below its own baseline is the outgroup); and the
required safeguard that this is not a coevolution predictor. Reaching 450 would mean
deleting either the interpretation or the heterogeneity result. Both are science, so I
stopped at 671 and am flagging the choice rather than making it silently.

**Related edit, §2.1.** Added one sentence saying what a decoy *is*: a real candidate ncRNA
observed beside another RT, not a shuffled sequence. Without it the reader cannot judge
the task's difficulty, and with it the test reads as what it is — picking the right RNA
out of a line-up of genuine retron RNAs.

**Conditional analysis, per instruction, is not overstated.** It now occupies four lines,
is labelled descriptive, and explicitly cannot show that the RT adds nothing beyond
family typicality.

---

## 2 · §4 architecture — the table now carries biology

**Biological purpose.** The previous table named four protein groups and then said the
names prove nothing. A reader learned no biology from it. It is retained because it can
be made informative, not because it was.

**Genomic geometry, now stated.** The Type XIII module is two protein-coding genes
recurring beside the RT *in a fixed order and on the same strand* — a ~930-residue
protein, then a SWIM-domain protein, then the RT — in 928 windows, with the candidate RNA
on the opposite strand. The Type V module is a four-gene interval in 216 windows across
three valid genera.

**Domain families introduced, with their limits.** SWIM domains are zinc-binding modules
(SWI2/SNF2, MuDR) mediating protein and nucleic-acid interaction elsewhere; WGR modules
bind nucleic acids in poly(ADP-ribose) polymerases and HEAT repeats form α-solenoid
scaffolds; cold-shock domains are OB-fold single-stranded nucleic-acid binders acting as
RNA chaperones; NikA-like proteins are the periplasmic component of nickel ABC
transporters. Cited to Pfam (`mistry2021pfam`, already in `References.bib` — **no
bibliography entry was added**). Every description is explicitly *in other systems*, and
the text states plainly that none has been shown to act in a retron. The observation that
several are nucleic-acid-binding modules is offered as suggestive and nothing more.

**Evidential standing separated, because the four differ.** SWIM is carried by the
occupants themselves (165 of 165 pass under every threshold convention). Cold-shock
likewise. The ~930-residue protein has *no* curated annotation — only reciprocal remote
homology — which is why it is called WGR–HEAT-*like* and not named for either domain.
NikA-like matches its occupants but none matches a retron profile.

**The table is now the six-rung evidence ladder**, replacing the two-row catalogue. Each
row is a stronger claim than the one above; the two modules fail at different rungs, and
neither reaches demonstrated co-transcription or function. This is what converts a list
of recurrent genes into a statement about how far the evidence reaches.

**A limitation added that was previously absent.** These two modules were **not** recovered
by the unbiased 90-group screen; they were carried in separately as prior candidates.
Their conservation was afterwards measured in an RNA-blind cohort, which is genuine
corroboration, but they are not a result of the systematic survey and the text now says so.

---

## 3 · §5 — mutual information explained before it is used

**Biological purpose.** The null-model ladder is the chapter's cleanest discrimination,
and it was preceded by one sentence of definition and 493 words of permutation schemes.

Four short paragraphs now precede it: a concrete example of what a dependence between two
alignment columns looks like; the statement that MI is symmetric and cannot distinguish
contact from common descent; why shared ancestry makes substantial MI the *expected* result
rather than a finding; and what each control preserves, including the consequence that a
control preserving close RT relatedness also absorbs any coupling confined to close
relatives. The abbreviation is defined at first use.

---

## 4 · §6 Discussion — rebuilt as a biological synthesis

**Biological purpose.** The discussion is where a reader learns what the chapter means.
It previously restated results, carried a sentence of table-provenance detail, and ended
with three generic future-work questions.

It is now organised on the four-level distinction, one paragraph each, each stating how
far the evidence goes:

1. **Molecular identity** — largely secure; its failures are specific (the accessory
   phosphoribosyltransferase anchor; covariance-model homology is not a transcript).
2. **Statistical correspondence** — real but not partner-specific.
3. **Shared inheritance** — the strongest evidence in the chapter, from two directions,
   with the explicit note that they examine overlapping families and are not independent
   replications.
4. **Molecular recognition** — neither demonstrated nor excluded, and the reason is
   instrumental: the one experimentally supported RNA-binding region of Ec86 lies outside
   the alignment every test here used.

Removed: the computational-audit sentence about what the retained tables record; the
numbered future-work list; the duplicated closing summary. Word count is essentially
unchanged (684 → 671) — this is a replacement, not a cut.

---

## 5 · Figures

| change | why |
|---|---|
| **Serif mathematics in all three** (`mathtext.fontset = dejavuserif`) | $\Delta r$ and $p$ were rendering in DejaVu Sans against a serif body |
| **M4 keeps panel (c)** | instructed: the point-estimate / support-verdict distinction is maintained |
| **M4 names its outliers** — the three most negative groups and the single positive one, with their RNA families and tip counts | instructed: outliers must stay identifiable. Labelling all 15 collided badly at legible type; a compact block does the same job |
| **MI figure: direction stated on the axis** ("lower = the preserved relationship explains more") | the y-axis needed one reading, not two |
| **MI figure: readable family names in the legend**, degenerate panel narrowed from 44 % to 30 % of the width | a methodological aside was taking a quarter of a main figure |
| **In-figure type floor raised to 8.0 pt** | some annotations were at 7.4 pt |

**One deviation to decide at PDF review.** The thesis figure guideline is ≥ 9 pt in-figure
type. Axis labels and ticks are 8.8–9.5 pt; annotation text is 8.0–8.4 pt. Holding 9 pt
throughout at 145 mm would mean dropping either M4's panel (c) or its outlier names, both
of which were explicitly required. I have kept the content and flagged the type size.

---

## 6 · Redundancy removed

- **Ec86 residues 255–320** is established in the protein chapter; §5.5 now cross-references
  `rtmol:sub:eco2` and keeps only this chapter's own contribution — that none of those 66
  residues lies within the 191-state core alignment.
- **Same-RT / different-RNA systems** are censused in the database chapter; §4.2 now cites
  `subsec:rt-rna-multiplicity` and states its own distinct question (whether the
  *neighbouring proteins* change too) instead of re-motivating the observation.

---

## 7 · The one accepted-chapter change

Committed separately as `0e36197`: a single `\label{subsec:rt-rna-multiplicity}` line below
the existing heading in `DATABASE_CHAPTER_FINAL_NON23_refined.tex`. Diff is +1/−0, no prose,
data or formatting touched, rendered output unchanged, label unique across the compiled set.

---

## 8 · Verification

| check | result |
|---|---|
| environments balanced / brace depth | balanced / 0 |
| labels in the chapter | 27, no duplicates |
| references across the compiled set | **0 unresolved** |
| citation keys | **0 missing**; no bibliography entry added |
| graphics resolving | 18 / 18 |
| figure + caption page fit (limit 237 mm) | 235 · 234 · 226 mm |
| chapter length | 8,300 words |
| producing datasets | untouched |
| Overleaf upload set | refreshed: 31 files, 10.2 MB; `assemble_overleaf.sh` retested |

Layout remains an estimate. The clearances are still narrow and only a compiled PDF can
settle them.
