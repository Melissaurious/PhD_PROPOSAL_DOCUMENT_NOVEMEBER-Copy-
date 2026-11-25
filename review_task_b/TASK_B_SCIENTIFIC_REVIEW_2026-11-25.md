# Task B — scientific review of `ncRNA_MOLECULAR_CHARACTERIZATION.tex`

Task B thesis scientific coordinator · 2026-11-25 · branch `task-b/ncrna-review-2026-11-25`

**Reviewed file:** `ncRNA_MOLECULAR_CHARACTERIZATION.tex` (249 lines, untouched).
**Revised file produced:** `ncRNA_MOLECULAR_CHARACTERIZATION_REVIEW.tex`.
**Evidence base:** `TASK_B_WRITING_HANDOFF_2026-11-25.zip` and
`TASK_B_FIGURES_TABLES_HANDOFF_2026-11-25.zip` (r6), claims C-01–C-41,
`SCIENTIFIC_ANALYSIS_REGISTER.tsv`, `ARCHITECTURE_FEATURE_EVIDENCE_MATRIX.tsv`,
`COUNTING_UNITS_AND_COORDINATE_FRAMES.md`, and the producing tables each cites.

Severity: **CRITICAL** = stated value or interpretation is not supported by the producing
evidence · **MAJOR** = load-bearing science missing or materially misleading ·
**MODERATE** = accurate but unusable by the intended reader · **MINOR** = mechanical.

---

## 0 · Summary judgement

The existing draft is **honest and careful, and that is not the problem.** Its arithmetic is
almost entirely right and its hedging is almost always earned. The problem is that it is a
**chapter about an instrument's limitations wearing the title of a chapter about RNA molecules.**

Two numbers are wrong (F-01, F-02). One is wrong in a way that inverts an argument.

But the governing finding is structural: **the chapter contains no molecular characterization.**
Across 249 lines, in a chapter titled *Molecular characterization of retron-associated non-coding
RNAs*, the strings `a1`, `a2`, `branch`, `guanosine`, `template`, `secondary structure`, `RNAfold`,
`R-scape` and `RiNALMo` **do not appear once**. `msr`/`msd` appears twice, both times as a passing
reference to someone else's classification. Sections S3–S6 — which carry 26 of the 41 reconciled
claims, including every directly observed nucleotide-level feature the project has — exist only as
a commented skeleton.

What the project actually established, and the draft does not say:

- The branching guanosine is **directly observed as a modelled covalent 2′–5′ linkage at
  1.44–1.49 Å** in Retron-Eco2 (Ec67), at published ncRNA position 14 (C-18).
- The a1/a2 inverted repeat is **observed in deposited coordinates** in both structurally testable
  molecules, and falls inside the window the CM predicts (C-17).
- **Eighty-one** references carry a wet-lab-measured reverse-transcription template interval, and
  in two systems an observed RNA:DNA hybrid **reproduces a measured boundary to the nucleotide**
  (C-21).
- A free-RNA thermodynamic prediction **recovers most observed intramolecular pairs** in
  native-context deposits (C-31), and predicted structure **tracks a measured function** across
  4,196 Eco1 variants (C-32).
- The CM consensus structures **covary at the rate their own measured power predicts** in all four
  families tested — and in two of them are **demonstrably incomplete** (C-20, C-40).

A reader of the current draft would conclude Task B established that retron ncRNA cannot be
identified. A reader of the evidence would conclude Task B **established what a retron ncRNA is
made of, at nucleotide resolution, in the handful of molecules where that is knowable, and
measured exactly how far that knowledge transfers.** The revision restructures the chapter around
the second reading without weakening a single caveat.

---

## 1 · Line-level findings

### F-01 · CRITICAL · lines 146–149 — the prevalence denominator conflates two populations

> "Across 354{,}240 distinct extended RT-locus regions, with 513 positive occurrences arising from
> 58 distinct reachable reference molecules, the measured positive prevalence was approximately
> 1:698."

354,240 / 513 = 690.5 = **1:691**, and the producing document prints exactly that
(`PHASE34_RESULT.md:160`). **1:698 is the molecule-disjoint TEST half only**, and so is the
precision the next sentence quotes.

| quantity | value | population |
|---|---|---|
| regions scanned / positives | 354,240 / 513 | whole scan — **1:691** |
| DEV half | 176,891 / 259 | 1:683 |
| **TEST half — where 0.0114 is measured** | **177,349 / 254** | **1:698** |

`n_dev` and `n_test` are recorded in `tables/p5_phase4_detection.tsv` and sum to 354,240 exactly.
The TEST positive count is not printed anywhere but is uniquely determined: `round(177349/p)=698`
holds only for p = 254. **The sentence as written attaches the scan's numerator and denominator to
the evaluation's prevalence, overstating the evaluation denominator by a factor of two.**

*Correction applied in the revision, and upstream in C-09, PH3-PROVENANCE and the F-1 caption (r6).*

### F-02 · CRITICAL · lines 138–140 — the matched negatives are not clean negatives

> "Moreover, these negatives contain many RNAs associated with other retroelements and are
> consequently biologically harder than the original comparison."

True, understated, and **the understatement conceals the finding**:

1. **All 74 negatives were themselves detected by retron covariance models.** `source = infernal`
   and `detection_model` is a retron-family CM on every row (`TypeIIIA2` 8, `TypeIA_IIAI` 8,
   `OutgroupA` 8, `TypeIIA2` 7, …), E-values to 9.7 × 10⁻³.
2. **12 of 74 were found by `OutgroupA`/`OutgroupB`** — models this project classifies as
   non-defence retrons, *not* biological negatives (C-03). Those 12 are ambiguous by the project's
   own standing rule.
3. **2 of 74 carry `family = MULTI`**: conflicting RT-family assignment, so the negative label is
   itself unresolved.
4. The "non-retron" label is an annotation of the **adjacent RT gene**, never a property of the RNA.
5. Composition **within the 74 actually scored** is **77.0 %** group II intron + DGR (41 + 16).
   The 75 % figure on earlier record describes the unmatched **112**-sequence pool.

Source: `cache/g1_ncrna_flagged.parquet` joined to `cache/p5_prov/p5_prov_manifest.tsv` through the
recorded caliper (`p5_3_provenance.py:203-207`), which reproduces n = 74 exactly.

**Why it matters scientifically:** the collapse from +0.345 to +0.056 is not a retron/non-retron
measurement. It is the margin against RNA that the same instrument also calls retron ncRNA. That
makes the unresolved verdict *stronger and better founded*, not weaker — and it is the reason a
clean replacement negative set is **unobtainable** rather than merely not yet obtained.

### F-03 · CRITICAL (structural) · lines 216–249 — the molecular characterization is absent

S3–S6 are commented placeholders. 26 of 41 reconciled claims (C-16–C-41) appear nowhere. In a
chapter of this title, the following never appear in prose: **a1/a2 arms; the branching guanosine;
the msr/msd junction; the reverse-transcription template interval; predicted secondary structure;
covariation support; observed base pairs; the molecular annotation and representation assets.**

This is not an omission of detail. It is the omission of the chapter's subject.

### F-04 · MAJOR · whole document — limitation-to-finding ratio

Both written section headings name a limit (*"limits of covariance-model annotation"*,
*"the unresolved specificity confound"*). The draft runs to roughly **34 hedging or limitation
clauses against 8 positive molecular statements.** Every hedge is individually defensible; their
aggregate tells the reader that nothing was established.

**Fix applied:** each section now leads with what was established, in its own units, and closes
with the bound on it. No caveat was deleted — several were sharpened (F-02 is now *more*
restrictive than the original text).

### F-05 · MAJOR · lines 122–130 — the method is never named, and the decisive control is missing

"sequence representations" is **RiNALMo giga-v1**, masked mean-pool, 1,280-d, with
`StandardScaler + LogisticRegression(max_iter=2000, class_weight=balanced)` under pooled
leave-one-positive-subtype-out. None of this is stated, so the reader cannot tell what was measured
or reproduce it.

Omitted control: the **whole-Rfam-family hold-out**, AUROC **0.8439 [0.7960, 0.8873]** — the arm
that rules out family memorisation, and whose lower bound sits *below* the pre-registered 0.80. It
is both the strongest control and an honest weakness, and the draft reports neither.

### F-06 · MAJOR · lines 100–102 and 169–176 — a positive finding is filed as a limitation

The draft reports the 5.7-Mb calibration (89 → 81) and the 13 permissive-setting hits as
limitations. The reconciled evidence supports a stronger, *positive* statement (C-12, with G-40 and
G-41 as corroboration): **the recognition failure on the 69 unrecognised references is substantially
a sensitivity and search-space effect rather than an absence of detectable homology.** With HMM
filters off and a one-sequence search space, 13 of 69 reach 20–49 bits and 21 of 69 reach E ≤ 0.01;
and an element overlapping the RT start codon improves from **E = 0.0228 to 5.77 × 10⁻¹³ once 22 nt
of RT coding sequence is included** (G-41).

That last number is a statement about **where retron ncRNAs sit relative to their RT** — a
molecular finding, not a software complaint. The pipeline's own genome-scale calibration still
gives 0 of 69 reportable, so the release's `NO_REPORTED_HIT` remains sound; both halves belong.

### F-07 · MAJOR · lines 183–191 — RF00170 is reported without its third arm or its selection rule

Omitted: **`TypeIIA3_proteo` 4/286 = 1.4 %**, the third staged family. Omitted: why these three
families. The selection is purposive and documented in advance
(`v51_stage_taskB_inputs.py:50-62`, mirrored into `B1_family_selection.tsv`), **not preregistered**,
and verifiably **not by size** — `TypeIIA3_proteo` ranks 19th of 21 by distinct exact RNA (286).
Without this the reader cannot judge extrapolation: the three families are **4,766 of 23,133
accepted RNAs (~20 %)**, and the result is a *dissociation* (60.4 % vs 0 %), so no pooled rate is
meaningful.

Also understated: "the reference seeds are not fully independent" — **5 of RF00170's 7 seed
sequences are in an exact containment relation with our RNA inventory and the other 2 share an
exact 20-mer.**

The sharpest point is absent entirely: **`TypeIC1_IC2`, the family benchmarked end to end, has no
detectable RF00170 homology at all.**

### F-08 · MAJOR · tools are never introduced by the biological question they answer

`RNAfold`, `MAFFT`, `LocARNA`, `RNAalifold`, `R-scape`, `CaCoFold` and `RiNALMo` are absent or
unnamed. A thesis chapter must say which question each answers. The revision introduces each at the
point of use: thermodynamic prediction (RNAfold, four parameter sets) for structure in the absence
of a measured boundary; two independent aligners (MAFFT, LocARNA) because alignment choice is a
known confound; R-scape for covariation **against measured statistical power**; CaCoFold as the
re-folding control that shows what the CM structure omits; RiNALMo as a sequence representation
**that never sees structure**, which is what makes it an independent probe of identity.

### F-09 · MODERATE · lines 55–60 — the governing rule is stated but not drawn

"Ten of 25 declared retron types have no corresponding CM" is correct (C-02). The inference that
makes it usable is missing: **for those types a non-detection is NOT_TESTABLE, never
NOT_DETECTED.** It is the single rule that licenses every identity claim in the chapter and it
should be stated once, explicitly, and then used by name.

### F-10 · MODERATE · lines 62–68 — the outgroup stratum is correct but buried

The handling matches C-03 and the partition check (16,197 + 6,936 = 23,133, no RNA called by both).
But 6,936 is **30 % of the population** and a *separately identifiable retron subgroup*; it reads
here as a footnote.

### F-11 · MODERATE · populations, denominators and coordinate frames are never defined

The chapter uses 23,133 · 175 · 171 · 354,240 · 513 · 346,455 without one place defining what each
counts. More seriously, the whole argument depends on not conflating **five distinct molecular
objects** — CM-detected interval, published predicted extent, reverse-transcription template
region, observed RT-DNA endpoints, expressed transcript boundary — and the draft never introduces
them. A reader outside the computational history cannot follow it. **T-1 is required, not optional.**

### F-12 · MODERATE · MINERVA

Correctly excluded from results: MINERVA is **deliberately `EXCLUDED` by the accepted release's
`SOURCE_MANIFEST.tsv`**, so reopening it is a provenance decision, not an analysis decision. But
its two transferable findings are already carried as method evidence (G-40, G-41) and **G-41 is
load-bearing for F-06.** The revision cites both as methodological evidence and states in one
sentence why the arm itself is not reported.

### F-13 · MODERATE · line 171 — "13 reached bit scores of 20–49" needs its denominator

Of **69**, with the companion figure 21 of 69 at E ≤ 0.01, and the scale control that makes the
numbers interpretable (recognised references: median 89.2 bits, max 249.8; CM-gap references:
median 11.7, max 16.4).

### F-14 · MINOR · line 94 and throughout — duplicate BibTeX keys (pre-existing, not a Task B defect)

`References.bib` contains **20 duplicate entry keys**, including `mestre2020` (**6 copies**) and
`khan2025` (**5 copies**). BibTeX resolves silently to one of them. This is a repository-level
defect in a file Task B does not own; **reported, not modified.** Full list: `carabias2024`,
`crawford2025`, `gao2020`, `jasnauskaite2026`, `khan2025`, `lampson1989`, `lopez2022`,
`mestre2020`, `millman2020`, `palka2022`, `sharifi2022`, `sharon2018`, `shimamoto1993`, `simon2008`,
`simon2019`, `toro2014`, `toro2018`, `toro2019`, `wang2022`, `wang2025quart`.

### F-15 · MINOR · all figures and tables are commented placeholders

Four verified figures and four verified table sources existed at the time of writing and none is
included. Integrated in the revision as draft-marked floats.

---

## 2 · Findings that required **no** change

Recorded so the next reviewer does not re-litigate them.

| line(s) | statement | verdict |
|---|---|---|
| 95–96 | 89 retron-family / 17 outgroup-only / 69 no hit | **correct** (C-04); sums to 175 |
| 104–109 | 7 of 175 anchored genomic cases, 5/1/1, none a verified native isolate | **correct** (C-06) |
| 108–109 | "the remaining 168 … must not be counted as misses" | **correct, and correctly reasoned.** The draft does *not* repeat the mechanism for the 168 that was withdrawn at r6 |
| 111–117 | 94 of 95 vs 12 of 80, framed as consistency not validation | **correct** (C-05), and the circularity is stated properly |
| 124–128 | 68 vs 340, 0.8555 [0.8063, 0.8994] vs 0.5103 | **correct** (C-07) |
| 132–135 | 74 negatives, 0.7436 [0.6594, 0.8200], ruler 0.6878 | **correct** (C-08) |
| 152–153 | 0.0114 vs 0.0078 geometry-only | **correct** (C-09) |
| 174–176 | de novo CM 1 of 14 vs 13 of 23 control | **correct** (C-10) |
| 193–198 | TypeIIA2: 2,373 of 2,385 overlap; 2,321 inside the RT interval | **correct** (C-14; 2,321 = 97.3 %) |
| 199–207 | TypeXIIIA_firmi 273 sequences, 18/18 covarying, 14/17 CM-free | **correct** (C-15), and the shuffled-control reasoning is right |
| 70–79 | 25 features, 12/5/4/3/1 | **correct** (C-39) |

---

## 3 · Change register

| # | change | severity | evidence | status |
|---|---|---|---|---|
| 1 | Prevalence split into scan (1:691) and TEST evaluation (177,349 / 254 at 1:698) | CRITICAL | `p5_phase4_detection.tsv`; `PHASE34_RESULT.md:160,183` | applied |
| 2 | Matched negatives restated: 77.0 %, all retron-CM-detected, 12 outgroup-detected, 2 MULTI | CRITICAL | `g1_ncrna_flagged.parquet`; `p5_prov_manifest.tsv` | applied |
| 3 | S3 written — observed architecture at nucleotide level | CRITICAL | C-16–C-29, C-40, T-4, T-5 | applied |
| 4 | S4 written — predicted structure and its worth | CRITICAL | C-30–C-34, C-41, F-6 | applied |
| 5 | S5 written — annotation and representation assets | CRITICAL | C-35, C-36, C-39, T-7 | applied |
| 6 | S6 written — the four separable supports | CRITICAL | C-37, C-38 | applied |
| 7 | RiNALMo, classifier and CV named; family-holdout arm added | MAJOR | EXP5-DISCRIM register | applied |
| 8 | Search-space effect promoted from limitation to finding | MAJOR | C-12, G-40, G-41 | applied |
| 9 | RF00170 third arm, selection rule and seed-overlap magnitude added | MAJOR | C-13, B07, `v51_stage_taskB_inputs.py` | applied |
| 10 | Tools introduced by biological question | MAJOR | `METHODS_AND_LITERATURE_PRECEDENTS.tsv` | applied |
| 11 | NOT_TESTABLE rule stated and used by name | MODERATE | C-02 | applied |
| 12 | T-1 added: units, denominators, five objects, five frames | MODERATE | `COUNTING_UNITS_AND_COORDINATE_FRAMES.md` | applied |
| 13 | F-1, F-3, F-4, F-6 integrated as draft floats with corrected captions | MODERATE | figures handoff r6 | applied |
| 14 | T-4, T-5, T-7 integrated | MODERATE | table source handoff | applied |
| 15 | MINERVA: excluded from results, G-40/G-41 cited as method evidence | MODERATE | `OPEN_SCIENTIFIC_DECISIONS.md` | applied |
| 16 | Duplicate BibTeX keys | MINOR | `References.bib` | **reported, not fixed** |

---

## 4 · What the revision deliberately does **not** do

- **No new computation, no re-rendering of scientific content.** The four figures are the verified
  r6 PDFs, byte-identical to the handoff.
- **No new citations invented.** Only keys already present in `References.bib` are cited. Where the
  evidence needs a reference the repository does not carry, the revision names the source in text
  and leaves an explicit `\todo`-free prose marker rather than fabricating a key.
- **No numerical value, coordinate or conclusion introduced that is not in a producing table.**
- **`References.bib` is not modified**, so the duplicate-key defect is reported upward rather than
  patched inside a Task B branch.
- **The original chapter is untouched.**

---

## 5 · Targeted corrections, round 2 (r7, 2026-11-25)

Five issues raised on review of the working draft. All five were valid. Each is an
**overclaim correction**: in every case the underlying measurement was right and the
inference drawn from it reached further than the evidence does. Only
`ncRNA_MOLECULAR_CHARACTERIZATION_REVIEW.tex` was edited; the original chapter, the
branch, the source data and the corrected evidence registers are untouched.

### R7-1 · CRITICAL · AUROC and prevalence do not establish an impossibility

**Was:** *"The binding constraint is prevalence, not representation quality. A ranker
with an area under the curve of 0.87 operating at 1:698 cannot produce 10\% precision."*

**Defect.** Area under the ROC curve is an average over the entire curve; precision at
a fixed recall depends on the curve's **shape at that one operating point**. Two
classifiers with identical AUROC can have very different precision at recall 0.50. So
AUROC 0.87 plus prevalence 1:698 does **not** entail that 10\% precision is
unreachable. The sentence converted a measured shortfall into a claimed impossibility.

**Now:** the observed result is reported, with the operating point made explicit by
arithmetic from values already on the record (254 positives and 177{,}095 negatives in
the test half, recall 0.50, the 0.10 target):

| | true positives | false positives admitted | false-positive rate |
|---|---|---|---|
| target precision 0.10 | 127 | ~1{,}143 | **0.65\%** |
| observed precision 0.0114 | 127 | ~11{,}013 | **6.22\%** |

about ten-fold too high. The chapter now states the measured shortfall and adds
explicitly that *"an area under the curve of 0.87 does not by itself make 10\%
precision unreachable \ldots a differently shaped curve of the same area could in
principle clear the bar. What is established here is the measured shortfall, not an
impossibility."* No new analysis: this is arithmetic on the recorded operating point.

### R7-2 · CRITICAL · ranking improvement is not demonstrated retron-specificity

**Was:** *"\ldots cannot be separated with any data that exists --- which is why a clean
replacement negative set is unobtainable rather than merely unavailable."* Section~6
echoed this with *"not resolvable with any negative set that exists"*.

**Defect.** Two overclaims in one sentence. First, the investigation surveyed the
negatives available in this project; it did not and could not establish that no valid
control exists anywhere. Second, the passage let an improvement in ranking stand in for
a demonstration of retron-specific discrimination.

**Now:** the two are separated explicitly. The representation **improves predictive
ranking** over a length-and-GC ruler on every comparison attempted, and that
improvement is real; it has **not** been shown to discriminate retron RNAs
specifically, because no control set evaluated so far carries an unambiguous negative
label. The scope claim is narrowed to *"within the data examined here"*, and the
chapter now notes that a suitable set may well be constructible from sources not
surveyed --- experimentally characterized non-retron RT-associated RNAs, or designed
sequences. The S6 support is retitled **"Improved predictive ranking from sequence."**

### R7-3 · MAJOR · reference-level evidence vs accepted-sequence annotation — **verified**

**Question:** do the two systems with observed a1/a2 pairing have sequence-exact,
coordinate-verified representations among the 23{,}133 accepted M3 sequences?

**Verified against `T5_B2_template_label_per_rna.tsv`. The answer is yes, with a caveat
that changes how it must be written.**

| reference | retron | accepted RNA | length | correspondence | projection | template published $\rightarrow$ accepted |
|---|---|---|---|---|---|---|
| 1036 | Eco2 (Ec67) | `RNA_ae5c3b8e…` | 131 | `EXACT_SAME_ORIENTATION` | **IDENTICAL_FRAMES** | 51--117 $\rightarrow$ 51--117 |
| 1550; 1550.1 | Eco1 (Ec86) | `RNA_af4df287…` | 167 | `ACCEPTED_IS_SUBSTRING_OF_PUBLISHED` | **ACCEPTED_INSIDE_PUBLISHED** | 72--156 $\rightarrow$ 71--155 |

Both carry `VERIFIED_CORRESPONDENCE_COMPLETE_CONTAINMENT`; the two Ec86 references
agree (`multiple_references_disagree = no`). Ec67 needs no coordinate shift. Ec86 is
offset by one, so published position $p$ reads as accepted $p-1$, and the observed
pairs become 6:162 to 11:157. **A consequence previously unstated:** the Ec86 accepted
sequence spans published positions 2--168, so it omits the first nucleotide of the
predicted a1 window and the last of the predicted a2 window. Every *observed* pair is
contained; the *predicted* arms are not.

**The caveat.** A verified correspondence means the observation **could** be projected,
not that it was. The resource carries **zero accepted RNAs annotated from any deposit**,
and **four** accepted sequences are merely *eligible* (those whose reference has any
resolved ncRNA structure) against the **two** where a1/a2 pairs are actually observed.
Section~\ref{ncrnamol:sec:architecture} now states all of this, and the T-4 cell reads
*"2 verified, 0 annotated"* rather than *"2"*.

### R7-4 · MAJOR · branch chemistry was pooled at the msr/msd junction

**Was:** *"The branch site **is** the msr/msd junction, and it is now observed in two
systems."* The same pooling appeared in the unresolved-claims list.

**Defect.** The chapter is careful to separate Ec67's **modelled covalent 2$'$--5$'$
linkage** (1.44--1.49\,\AA{}) from Ec86's **nonbonded close contact**
(3.16--3.34\,\AA{}) where it discusses the branching guanosine --- and then silently
merges them one section later, where the junction is the subject. "Observed in two
systems" is exactly the formulation the branch-chemistry section forbids.

**Now:** the distinction is carried wherever the junction is described, in the chapter
and in `UNRESOLVED_CLAIMS_AND_APPROVALS.md`. The junction has been *seen* in two
systems in two different senses, and a junction localized by a modelled bond is a
different grade of evidence from one inferred from proximity. The chapter adds: *"in
Ec86 what exists is not yet a measurement of the bond."*

### R7-5 · MAJOR · sampled results were generalized to the whole collection

**Defect.** Two results stated without their scope:

1. *"A boundary-insensitive structural core therefore exists"* --- measured on **1{,}086
   molecules, 4.7\% of the population, from 3 of 21 families.**
2. *"Predicted folds recover most observed intramolecular pairs in native-context
   deposits"* --- measured on **6 systems with deposited structures.**

Both read as population statements in Section~6, which is where a reader looks for what
was established.

**Now:** every occurrence is scoped at the point of claim. The folding result is stated
*"in the three families sampled"*, with the explicit addition that robustness is
unmeasured for the other families and for the outgroup subgroup entirely; the recovery
result is stated *"in the six retron systems with native-context deposits"*, adding that
nothing is established about folding accuracy for systems without a deposited structure.
Three T-4 cells were scoped to match.

### What did **not** change

No numerical value, coordinate, source table, figure or citation. All five corrections
are to inference and scope, not to measurement. The chapter's structural validation
re-runs clean (0 problems).

---

## 6 · Visual-preparation phase (r8, 2026-11-25)

Four bounded tasks. Items 1 and 2 are text; items 3 and 4 are figure work.

### R8-1 · "real and independent information" narrowed

**Was:** *"\ldots so the representation carries real and independent information."*
Read alongside the ablation, that invites exactly the inference R7-2 removed.

**Now:** the sentence reports the incremental gain and bounds it — *"an incremental
gain in ranking performance on this task, measured against this geometry baseline on
this split, and it is the whole of what the comparison establishes: it does not show
that the representation captures retron-specific sequence properties, and it would be
consistent with the representation encoding any correlate of the positives that
geometry does not already carry."*

### R8-2 · provenance of the derived TEST positive count preserved

The chapter now states in the text that the split sizes and test prevalence are
recorded but the positive count is not, and carries a footnote giving the derivation:
`round(177,349/p) = 698` holds only at $p = 254$, which also leaves $513-254 = 259$
development positives at 1:683, *"reported here as a derived quantity rather than a
recorded one."*

### R8-3 · F-1 and F-6 re-rendered at thesis dimensions

**Root cause found.** Each figure carried a long prose footer placed outside the axes.
With `bbox_inches="tight"` that footer expanded the saved canvas far beyond the
declared `figsize` — F-1 by 1.83× — and LaTeX then scaled the image down to the text
block, shrinking the panels with it. The footer was caption material rendered as
pixels at 6.2 pt.

Fixes, all typographic: prose routed to the caption and body text (no wording lost);
`figsize` set toward final display size; F-6's legend anchor and row spacing
re-tightened; F-6's panel-a title shortened where it collided with panel b's; F-6's
suptitle wrapped. Essential in-axes annotations were kept throughout — including the
Ec67 *modelled covalent* and Ec86 *nonbonded contact* branch labels.

Measured result at the new 200 mm include width: panel titles **4.6 → 6.6 pt** (F-1)
and **5.1 → 6.6 pt** (F-6). The original verified renders are preserved in
`figures_task_b/review_scale_verified/`.

**A reproducibility defect was found and fixed in F-6.** Row order came from
`sorted({set}, key=...)` with three systems tied at 100 %. Set iteration order is
hash-randomised per process, so the script produced a **different row order on every
run**. A deterministic tie-break on system name was added; three consecutive renders
now give a byte-identical PNG. No plotted value was ever affected.

### R8-4 · F-3 and F-4 inspected; left unchanged, and why

Inspection found the **same defect and worse** — F-3 sets its panel titles at 3.6 pt
and F-4 at 4.2 pt — but the remedy is a re-layout, not a rescale, so both were left
alone pending a compiled PDF:

- **F-3** is two stacked panels, 251 mm tall at its canvas aspect. A landscape page is
  145 mm high; portrait forces 0.56× scaling.
- **F-4**'s three note blocks must stay on the figure face — they carry the CM-relative
  FP definition and the missing-matched-control warning — and they are what makes the
  canvas 220 mm tall.

Recorded as the remaining figure blocker in `figures_task_b/README.md`.

### Caption trimming

F-1's and F-6's captions were shortened so figure plus caption fit a landscape page.
Every value, denominator, control and falsification criterion removed from those two
captions is stated in the body of Sections 2 and 4; nothing was lost.
