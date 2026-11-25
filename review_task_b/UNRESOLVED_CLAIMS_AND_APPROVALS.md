# Task B — unresolved scientific claims and required approvals

Branch `task-b/ncrna-review-2026-11-25` · 2026-11-25

**Nothing in the revised chapter may be treated as approved.** All 41 reconciled claims
carry `AWAITING_APPROVAL` in `CLAIMS_FOR_MANUSCRIPT.tsv`. This file lists what must be
decided, and what is genuinely open as science.

---

## 1 · Approvals required before this chapter can be considered final

| # | What needs approving | Why it cannot be assumed |
|---|---|---|
| A1 | **The 41-claim manuscript register** | Every quantitative statement in the chapter derives from it. It has never been signed off. |
| A2 | **The six-section chapter blueprint** | The revision implements it; the structure itself is a proposal. |
| A3 | **The figure/table shortlist** (F-1, F-3, F-4, F-6; T-1, T-4, T-5, T-7) | All four figures are marked DRAFT on their faces and in their captions. |
| A4 | **Re-render of F-1 and F-6 at thesis column width** | Typographic only; no scientific value changes. See `figures_task_b/README.md`. |
| A5 | **Placement decision: F-1 and F-6 in `landscape`** | Chosen for legibility; a thesis-wide formatting convention may override it. |
| A6 | **Whether the Se72 literature exception is stated in the Results chapter at all** | It is a correct and bounded exception to a blanket project statement, but it rests on primary literature this repository does not yet cite. |

---

## 2 · Scientific claims that remain genuinely unresolved

These are not pending approvals. They are open questions, each open for a stated reason.

### U-1 · Retron-specificity of sequence discrimination — `UNRESOLVED AND UNDERPOWERED`

The pre-committed gate fires on the point estimate (Δ = 0.1119) while its interval
(0.0355–0.1961) straddles the gate. Compounding this, the only available
provenance-matched negatives are **themselves detected by retron covariance models**
(all 74; 12 by the outgroup models). Settling it needs a negative set that is
simultaneously provenance-matched, biologically comparable **and unambiguously
labelled**. **No such set was found in the data surveyed here**, and the investigation
showed why within that scope: non-retron RT families yield roughly one ncRNA per
7,000–18,000 records, and the one large available pool is retron-model-detected.
*Status: not resolved by the data surveyed. This is a statement about what was
examined, not a proof that no valid control can be built — a suitable set may be
constructible from sources this project did not survey, such as experimentally
characterized non-retron RT-associated RNAs or designed sequences. What is
established meanwhile is improved predictive ranking, not retron-specific
discrimination.* (C-08)

### U-2 · The msr/msd boundary — `NOT MEASURED`, not undefined

No msr coordinate exists for any molecule, in any family, anywhere in the project
(21 of 21 families), and the only previously proposed derivation route was withdrawn.
The branch site **is** the junction and has now been seen in two systems — but as a
**modelled covalent 2′–5′ linkage** (1.44–1.49 Å) in Ec67 and only as a **nonbonded
close contact** (3.16–3.34 Å) in Ec86. These are different grades of evidence for the
same landmark and must never be pooled. So this is an unmeasured quantity rather than
an unobservable one — and in Ec86 it is not yet a measurement of the bond at all. (C-27)

### U-3 · Native transcript boundaries — `UNAVAILABLE BY CONSTRUCTION`

0 of 23,133 accepted RNAs and 0 of 175 panel references. Closing this requires
transcript-boundary mapping (5′RACE, term-seq or dRNA-seq), which is outside this
programme. One bounded literature exception exists for Se72 with explicit prohibitions
attached — in particular the transcript span **may not** be reconstructed by subtracting
the two mapped landmarks. (C-28)

### U-4 · Retron-specificity of the structural agreement — `OPEN`

The non-retron comparison arm is **context, never a matched control**: its chains are
111–829 nt against the retrons' 38–63 nt and the ranges do not overlap at a single
value, while prediction accuracy falls with length. The F-6 falsification criterion
remains live until a length-matched non-retron set is folded and scored identically.
(C-41)

### U-5 · The matched non-homologous covariation control — `NEVER RUN`

A depth-, diversity-, gap- and power-matched non-homologous control for the covariation
result does not exist. This matters because R-scape's own phylogeny-preserving null
returned **one significant helix** despite zero significant pairs, and because aligner
choice demonstrably inflates helix significance. Stated on the face of F-4. A matched
control reaching o/e ≥ 1.0 would downgrade C-33 to `INCONCLUSIVE`. (C-33)

### U-6 · Template transfer to homologues — `WITHDRAWN`

Not unresolved but **closed**, by its own pre-registered criterion: it failed to beat a
fixed fractional-position baseline (0.9296 vs 0.8986, p = 0.076) and under a
leave-one-genus-out split the baseline was ahead. Recorded as withdrawn rather than
quietly dropped, so it is not re-attempted without a new design. (C-24)

### U-7 · The branch-site sequence rule — `EXPLORATORY`

60.0% (21 of 35) against a 24.9% shuffle expectation, exact in all three structurally
observable cases — but the intended negative control is **not clean**: the same
enrichment appears at the a2 arm boundary where no branch exists and survives
multiple-testing correction there. Usable as a hypothesis generator, not as a caller.
(C-19)

### U-8 · Why 168 of 175 published systems have no anchored locus — `UNEXPLAINED`

Corrected at r6. The mapping evidence previously cited for this does **not**
discriminate: `genome_substitution = SUPPLEMENTARY_ACCESSION` holds for 100% of both
anchored and unanchored systems, and `pipeline_stage` runs the wrong way — all 7
anchored systems are `STEP4_CRASHED_ig_rna` against 44 of 160 unanchored that reached
`STEP5_DONE`. The 7/175 headline and its case-series disposition are unaffected; only
the explanation was withdrawn. (C-06)

---

## 3 · Provenance gaps carried forward (not scientific defects)

| gap | effect |
|---|---|
| `p5_phase4_precision_at_recall.tsv` has **no producing script** anywhere in the source tree | The headline P@R series is recorded in a dated primary result document but is not re-derivable. The frozen-threshold precisions in `p5_phase4_detection.tsv` **are** script-produced. |
| The F-1 panel b/c **bootstrap intervals** have no producing script | Point estimates (0.7436 / 0.6878 / 0.1119) are reproducible; the intervals [0.6594, 0.8200] and [0.0355, 0.1961] exist only as narrative in `PHASE34_RESULT.md:43-44`. This bears directly on F-1 panel c, whose entire content is that the interval straddles the gate. Panel a's intervals **are** script-produced. |
| The TEST-split positive count (254) | Derived, not recorded: uniquely determined by `round(177349/p) = 698`. |

---

## 4 · Citation gaps

The chapter cites only keys already present in `References.bib`, verified to resolve.
The following tools are named with versions in the text but **have no bibliography entry
in this repository**, and citations for them must be added by the thesis coordinator
rather than invented here:

**ViennaRNA / RNAfold · R-scape · CaCoFold · MAFFT · LocARNA · RiNALMo · mmseqs2 · CMfinder**

Separately, and independent of Task B: `References.bib` contains **20 duplicate entry
keys**, among them `mestre2020` (6 copies) and `khan2025` (5 copies). BibTeX resolves
these silently to one entry. Four keys cited by this chapter are affected
(`carabias2024`, `crawford2025`, `khan2025`, `mestre2020`). **Reported, not modified** —
`References.bib` is not a Task B file.
