# Task A — scientific review and revision log

**2026-11-25.** Branch `task-a/png-previews-2026-11-25`, baseline commit `0fa616e`.
Chapter reviewed and revised: `RT_MOLECULAR_CHARACTERIZATION.tex` (919 → 1,155 lines).
Unchanged baseline: `RT_MOLECULAR_CHARACTERIZATION__BASELINE_2026-11-25__0fa616e.tex`.

Every number below was checked against the authoritative Task A sources on Borg:
the frozen register `TASK_A_THESIS_NUMBER_REGISTER.tsv` (157 rows), the corrected
addendum `PROPOSED_NUMBER_REGISTER_ADDENDUM_v2.tsv` (33 rows: 21 ACCEPTED, 7
CORRECTED, 5 PROVISIONAL), `SCIENTIFIC_CLAIM_AND_CORRECTION_LEDGER.tsv` (42 rows),
`ERRATUM_2026-11-25_v1.md`, `TASK_A_COMPLETION_ASSESSMENT.md`,
`METHODS_DATABASES_REGISTER.tsv`, `MOLECULAR_ATLAS_FEATURE_REGISTER.tsv` and the
accepted `FDA*`/`FD*` figure-data extracts.

**No accepted research source, extract, register, plotting script or figure export was
modified.** No new analysis was run. The chapter was revised in place rather than
rewritten; no section was restructured.

---

## Starting position

The baseline chapter was already careful and well qualified. A full numeric audit
extracted 112 distinct numeric tokens from its prose and resolved 104 of them directly
to a register or addendum row. The eight that did not resolve are each dealt with
below. The problems found are therefore mostly **precision of counting unit**,
**omitted required qualifiers** and **accepted findings left out**, not fabricated
claims.

---

## PART 1 — Applied corrections

### R-01 · Catalytic conservation was quoted against the wrong denominator

- **Original.** *"Among proteins with assessable positions, these residues are conserved
  at frequencies of 0.9992 and 0.9953. Of 67,821 assessable proteins…"*
- **Source checked.** `N.RT.1` (67,821, unit `rt_sequence`), `N.RT.6` (0.999190, unit
  **`rvt1_state`**, denominator **67,891**), `N.RT.7` (0.995297, denominator **67,826**).
- **Problem.** The two frequencies are **per-match-state** measures, each with its own
  denominator. The sentence attributed both to the 67,821 proteins assessable at *both*
  positions — a different counting unit. This is precisely the unit collapse the
  chapter's own rules forbid.
- **Correction.** Each frequency now carries its own denominator, and the paired
  measurement (67,821 → 67,451 intact / 370 variant) is stated separately as the
  narrower quantity it is.
- **Remaining limitation.** None. Both values reproduce exactly.

### R-02 · The catalytic-variant record audit was missing

- **Original.** The 370 `DD_VARIANT` proteins were reported, with no statement about
  whether they are real sequence features or translation artefacts.
- **Source checked.** `N.P2.19` — *audited DD_VARIANT clusters showing any record defect:
  **0 of 10***. `TASK_A_COMPLETION_ASSESSMENT.md` §A.
- **Problem.** An accepted analysis bearing directly on whether a reported result is
  biological or technical was absent, leaving the 370 ambiguous.
- **Correction.** Added, with the binding qualifier from the standing language rules:
  ten of the 150 clusters were examined, so this does not establish that all 370 are
  free of artefacts.
- **Remaining limitation.** 140 of 150 clusters remain unaudited.

### R-03 · The conserved non-catalytic aspartate had no value

- **Source checked.** `N.RT.8` — D at state 74, 0.999015 over 66,991 assessable.
- **Correction.** Value and denominator added; explicitly flagged as **not** part of the
  catalytic pair, since a third conserved D invites exactly that misreading.

### R-04 · "Clade in all ten" omitted that this is the *pruned* sensitivity test

**This is the most consequential correction in the review.**

- **Original.** *"Across ten phylogenetic analyses… the retron references formed a clade
  in all ten but passed the prespecified joint support criterion in only two."*
- **Source checked.** `N.P1.5` — *"Retron reference monophyly, **declared sensitivity
  test with the single retroviral reference pruned**: clade in 10 of 10 trees… **The
  unpruned result (clade in 4/5 RC_A and 0/5 RC_B, obstructed by the lone MMLV sequence
  in 5/5) must be reported alongside.**"*
- **Problem.** The 10-of-10 clade recovery holds only after pruning one reference
  sequence. Unpruned, the retron arm is **not** recovered as a clade in six of the ten
  trees. The register makes reporting the unpruned result mandatory, and it was absent.
  As written, the chapter overstated topological robustness.
- **Correction.** Both results are now reported together, with the cause named: the lone
  MMLV sequence falls inside the retron group in five of five unpruned trees. The text
  now states that topology is robust to alignment and masking but **not** to that one
  reference, and that an orientation *set* is needed.
- **Remaining limitation.** Unresolved until additional outgroup references are acquired.
  This is a reference-acquisition problem, not an analysis problem.

### R-05 · Support values and the control's calibrating role were under-reported

- **Source checked.** `N.P1.6` (2 of 10; UFBoot median 92.0, range 74–98), `N.P1.7`
  (control: clade 6 of 10, criterion 0 of 10, UFBoot median 65.5).
- **Correction.** Both medians added, and the control's role made explicit: because the
  group-II-intron control has independently curated labels, 15 clusters and 50 genera
  and is still recovered *less* reliably than the subject, the limit is the information
  content of ~150 RT-core columns, not anything specific to retrons.

### R-06 · The reference arm's own Gate-0 defect was in a comment, not the text

- **Original.** Prose said the analysis "therefore used 19 retron and 15
  group-II-intron clusters" without saying why a population-free composition was needed.
- **Source checked.** `N.P1.3` — 158 of 184 (85.87%) of independent-tier retron
  references are exact substrings of our own accepted population, against 0.0000 for
  every comparator arm. `N.P1.4` — the composition is 22 of 26 single-source.
- **Problem.** A reader could not tell that the reference arm initially carried the same
  circularity defect that had disqualified an external alignment, nor that the repaired
  composition is single-source-dominated. Both bear directly on how strongly the lineage
  result may be read.
- **Correction.** Both stated in prose.
- **Remaining limitation.** Single-source dominance is unresolved.

### R-07 · The holdout result was not identified as the strongest positive statement

- **Source checked.** `N.P1.8` (28 of 31 recovered; **0 of 31** placed inside group II
  intron, DRT, DGR or G2L4; two non-recoveries sister to the lone retroviral reference),
  `N.P1.9` (control 14 of 15).
- **Correction.** The design is now described (whole 30%-identity cluster removed and
  placed back), the 0-of-31 result named as the strongest positive statement available,
  the control added, and the existing caveat kept that these are reference-recovery
  rates over 46 units and not sensitivity, specificity, precision or FDR.

### R-08 · The TM ladder gave only its two endpoints

- **Original.** *"representative retron–retron TM-score 0.839; retron–retroviral 0.649"*.
- **Source checked.** `N.STR.1`–`N.STR.6` (0.8391 / 0.7791 / 0.7487 / 0.7355 / 0.6869 /
  0.6491), all recorded as **median** query-normalised TM. `N.STR.6` note: *"THE CENTRAL
  NEGATIVE RESULT: every RT family tested shares the core fold at TM ≥ 0.65… The core
  establishes REVERSE TRANSCRIPTASE and cannot establish RETRON."*
- **Problem.** Two endpoints do not show that *every* family tested clears 0.65, which is
  what makes the result decisive. "Representative" also misdescribes a median.
- **Correction.** All six values given, "representative" → "median", the 15-representative
  ESMFold range (0.804–0.873) added, and the central negative stated explicitly as a
  result rather than a gap.

### R-09 · EGxxD reported only one of three fusion-type medians

- **Original.** Only type I-C (111) against non-fusion (36–46).
- **Source checked.** `N.ARCH.3` I-C 111 (6,539/7,898, 109 clusters); `N.ARCH.4` XII 109
  (356/1,879, 30 clusters); `N.ARCH.5` XI **211** (229/5,967, 53 clusters); `N.ARCH.6`
  non-fusion 36–46 for the five best-populated.
- **Problem.** The claim is that *position separates the fusion types*. With only one
  type shown the claim is unsupported by its own figure, and the strikingly late type-XI
  median was omitted.
- **Correction.** All three medians with their numerators, denominators and cluster
  counts; plus an explicit statement that detection rate (0.5–82.8% across types, for a
  five-residue regular expression) is not a sensitivity.
- **Remaining limitation.** No composition- and length-matched null exists; the contrast
  remains within-population and descriptive. Unchanged.

### R-10 · DUF3800 bounds were incomplete

- **Source checked.** `TASK_A_COMPLETION_ASSESSMENT.md` §D — *"56 of 221 VII-A1 modules
  (25%) are C-terminally incomplete; the diagnostic region is absent, so their family
  assignment is unresolved, not negative"*; *"the root cause identified: PF12686 has no
  experimental structure."*
- **Correction.** Both added. The structural non-assignment now carries its cause rather
  than only its database snapshot date.

### R-11 · Effector folds: type-associated, not lineage-associated

- **Source checked.** `TASK_A_COMPLETION_ASSESSMENT.md` §B — no non-retron deposited
  reference contains a retron effector fold, **but five of six retron references are
  equally negative because they are non-fusion types**.
- **Problem.** Without the second half, the absence of these folds from other RT families
  reads as retron specificity. It is not.
- **Correction.** Added as its own short paragraph before the section's summary.

### R-12 · ESM-C embedding count was flagged unverifiable — it is verifiable

- **Original.** 32,879 cited with the comment *"supplied by the author… underlying FDA09
  extract is NOT attached; verify its file/key provenance."*
- **Source checked.** The extract **is** on Borg:
  `OVERLEAF_TASK_A/05_VISUALS_AND_FEATURES/figure_data_atlas_FDA/FDA09_embedding_coverage.tsv`.
  The four eligibility views partition the canonical population exactly
  (50,653 + 24,931 + 2,699 + 4 = 78,287) and their embedded counts sum to
  23,950 + 7,916 + 1,009 + 4 = **32,879**.
- **Correction.** Caveat discharged and replaced with the verified provenance. Added the
  finding the extract's own header calls the point of the figure: coverage is markedly
  lower in cluster terms than protein terms (V1: 47.3% of proteins, 27.7% of its 1,824
  clusters), so any split built on embeddings must be cluster-aware.
- **Remaining limitation.** Cluster counts are **not** summed across views (6,411
  incidences against 5,598 distinct), so no pooled cluster coverage is quoted.

### R-13 · The 30%-identity clustering was attributed to the previous chapter

- **Original.** *"…established in the preceding chapter (§sec:gc:units), representing
  5,598 clusters at 30% sequence identity."*
- **Source checked.** `DATABASE_CHAPTER_FINAL_NON23_refined.tex` (the chapter actually
  `\include`d) establishes 78,287 distinct anchored protein sequences but contains **no
  30%-identity clustering at all** — zero mentions. The clustering is a Task A quantity:
  `N.POP.3`, produced by **MMseqs2 18.8cc5c `linclust --min-seq-id 0.30`**
  (`MOLECULAR_ATLAS_FEATURE_REGISTER.tsv`).
- **Problem.** Misattribution, and a reproducibility gap: the chapter's primary
  independence unit was used throughout without its method ever being stated.
- **Correction.** The population remains cross-referenced to the preceding chapter; the
  clustering is now introduced here with tool, version and threshold, and restated as a
  sequence-redundancy unit with no tree, ancestry or monophyly claimed.

### R-14 · Methods were too thin to reproduce

- **Original.** One sentence deferring all versions and thresholds to external registers.
- **Source checked.** `METHODS_DATABASES_REGISTER.tsv` instruments M-A-01, M-A-05,
  M-A-07, M-P-01, M-S-01, M-S-02, M-S-06, M-S-07.
- **Correction.** A methods paragraph naming the instruments actually used with versions
  and thresholds (HMMER 3.4 + Pfam-A 37.0, 21,979 profiles, `--cut_ga`; InterProScan
  5.70-102.0 at member defaults over 14 databases; HH-suite `hhblits`/`hhsearch`;
  IQ-TREE over 46 reference units and ~150 columns with the pre-declared SH-aLRT ≥ 80
  and UFBoot ≥ 95 bar; ESMFold v1 and AlphaFold3; Foldseek all-vs-all TM and TM-align).
  Plus a second paragraph on the two independence caveats: Pfam GA is only weakly
  independent of the detectors that produced the labels, and within InterProScan
  Gene3D (CATH) and SUPERFAMILY (SCOP) are structure-derived and independent while
  others share source alignments.

### R-15 · Two near-identical atlas columns, promoted from a comment

- **Source checked.** `TASK_A_COMPLETION_ASSESSMENT.md` §C — `axis_B_catalytic` and
  `catalytic_core_addressable` differ for **5,362** proteins (6.85%).
- **Correction.** Stated in prose: reporting a catalytic rate without naming which column
  produced it is a reproducibility defect, not a rounding difference.

### R-16 · Ec86 constructs conflated two different studies

- **Original.** *"…the experimentally tested chimera interval 230–320 and the purified
  RNA-binding fragment 255–320… \cite{inouye2004}."*
- **Source checked.** `FDA10_region_evidence_status.tsv` records 230–320 as the
  *C-terminal functional region (91 aa)*, delimited by **domain-exchange constructs**,
  attributed to **Inouye et al. 1999 JBC, 10.1074/jbc.274.44.31236** — a different study
  from the 2004 binding measurement. Both `inouye1999` and `inouye2004` exist, uniquely,
  in `References.bib`.
- **Correction.** The two constructs are now attributed to their own papers, and
  "chimera interval" replaced with the source's own description.

### R-17 · An unsourced substrate length removed

- **Original.** *"binds a synthetic **28-nucleotide** recognition-RNA fragment"*.
- **Source checked.** `N.EXP.8` records only the fragment interval (255–320) and the
  Kd (≈ 5 × 10⁻⁸ M). `CL-31` adds that this is a purified 66-aa fragment in a
  **non-fusion type II-A3** system. The length **28** appears in no register, extract or
  ledger row in the Task A estate.
- **Correction.** The unsourced length is removed rather than reproduced; the substance
  (branching G, recognition stem–loop, Kd) is kept. Two bounds added from `CL-31`: this
  is the *only* biochemical precursor-recognition measurement anywhere in the estate, and
  because Ec86 is a non-fusion system it says nothing about whether the fusion
  architectures that occupy much of this chapter alter precursor recognition.
- **Remaining limitation.** Open question **Q-3** below: verify the length against the
  primary paper and restore it if confirmed.

### R-18 · Fusion table gained its independence column

- **Source checked.** `N.ARCH.19` — I-C 468, XI 633, XII 247, VII-A1 45 clusters;
  **1,278 distinct** against 1,393 as a sum of per-label incidences. `N.ARCH.16` (XII
  hits in 17 clusters), `N.ARCH.17` (XI hits in 46 clusters).
- **Problem.** A protein count is not an independence count, and the table gave only
  protein counts per class while the caption discussed clusters.
- **Correction.** A per-class cluster column added, the total row carrying the **distinct
  union** 1,278 with "never a sum" stated in the row itself, and the XII hit-cluster
  count (17) added alongside the XI count (46) that was already there.

### R-19 · `mestre2020` is now cited

- **Original.** Prose said "Mestre et al. (2020)" with a comment refusing to insert the
  key until the six duplicate definitions were reconciled.
- **Source checked.** All six `@article{mestre2020,...}` records in `References.bib` are
  the **same work** — *Nucleic Acids Research* 48(22):12632–12647 (2020), doi
  `10.1093/nar/gkaa1149` — differing only in author-name formatting and in whether
  `number`/`doi` are present. BibTeX resolves `\cite{mestre2020}` to the first
  definition, which is the complete one.
- **Correction.** The key is now cited. The duplicates are **not** removed — see Q-4.

---

## PART 2 — Figures integrated

Six of seven developed figures replace the `\fbox{…}` "Approved scientific figure
pending" placeholders. **All existing labels and captions were preserved**; captions were
expanded to state what was measured, the counting unit, and what the evidence does not
establish. Every `\cref` continues to resolve.

| figure | label | why it earns main-text space |
|---|---|---|
| `FA-02` | `rtmol:fig:conservation` | conservation *and* its own assessability, with the 23 discordant columns drawn |
| `FA-08` | `rtmol:fig:lineage` | the only exhibit showing the subject beside its method control and the nine empty comparators |
| `FA-03` | `rtmol:fig:instruments` | five instruments, four counting units, each with the denominator it actually searched |
| `FA-17` | `rtmol:fig:folds` | representative-level fold assignment with its margin and its Eco2 control |
| `FA-18` | `rtmol:fig:egxxd` | position against an experimentally determined boundary — the chapter's sharpest architectural contrast |
| `FA-11` | `rtmol:fig:estate` | the five-unit collapse from 44,608 files to 877 clusters, plus the AF3 flag/model gap |

**`FA-01` was deliberately not placed.** Every number it draws is already in
`tab:rtmol:tiers-views`, which additionally carries the V1–V4 views. The asset is
shipped and a ready-to-paste block sits in a comment at the figure's intended location,
so the decision is one edit to reverse. See **Q-2**.

**PNG only**, per standing preference; no PDF conversion. The files are the validated
playground exports copied unchanged and renamed `<id>_v1.png`. At `width=\textwidth` on
the 145 mm text block every figure lands between **335 and 495 dpi**, all above the
300 dpi print floor. Full provenance in `figures_task_a/drafts/FIGURE_MANIFEST.tsv`.

### Three inherited rendering defects — reported, not patched

These exist identically in the Stage 4 previews and the playground exports. Repairing
them means editing the accepted plotting script, which this task does not authorise.

- **`FA-02`** — the state-154 and state-155 callouts are drawn at the same coordinates
  and overprint into unreadable glyphs. The curves, axes and all other text are
  unaffected, and **both values now appear in the prose and the caption**, so no
  information is lost. Still placed, because the figure's substance is intact.
- **`FA-08`** — panel B's tick label `other_bacterial_RT` overruns its axis into panel A;
  the "meets the declared joint criterion" callout sits on a data marker.
- **`FA-18`** — the red Eco2 callout overprints the `10³` x-axis tick label.

Each is a label-offset fix of a few lines. See **Q-1**.

---

## PART 3 — Tables reviewed

All four kept as editable LaTeX, as required. None converted to an image.

| table | verdict |
|---|---|
| `tab:rtmol:coverage` | **Sound.** Rows are explicitly non-exclusive and the caption says so. Arithmetic checks: 19,521 − 16,011 = 3,510 and 78,287 − 63,538 = 14,749. Unchanged. |
| `tab:rtmol:tiers-views` | **Sound.** Carries the non-additivity statement (6,411 incidences vs 5,598 distinct). Unchanged. |
| `tab:rtmol:regions` | **Sound and valuable.** Qualitative by design; it is the chapter's defence against transferring historical motif coordinates. Unchanged. |
| `tab:rtmol:fusions` | **Revised** — see R-18. Now 7 columns; column spec and every row verified at 7 fields. |

**Proposed additional table, not created** (would need your approval): a methods table of
one row per instrument — tool, version, database release, threshold, population searched,
counting unit, independence caveat — drawn straight from
`METHODS_DATABASES_REGISTER.tsv`. R-14 put the essentials in prose, but a table would
serve reproducibility better and would cost no new analysis.

---

## PART 4 — Bibliography

**Used and verified unique:** `inouye1999`, `inouye2004`, `wang2025`, `xiong1990`,
`blocker2005` — one definition each.

**Used with a known duplicate:** `mestre2020`, **six** identical definitions. Safe to
cite; the records agree on the work.

**Repository-wide:** 147 entries, **103 unique keys** — 21 keys are multiply defined.

| key | defs | key | defs | key | defs |
|---|---:|---|---:|---|---:|
| `simon2019` | 7 | `mestre2020` | 6 | `khan2025` | 5 |
| `millman2020` | 4 | `palka2022` | 4 | `wang2022` | 4 |
| `carabias2024` | 3 | `crawford2025` | 3 | `lampson1989` | 3 |
| `sharon2018` | 3 | `toro2019` | 3 | `gao2020` | 2 |
| `jasnauskaite2026` | 2 | `lopez2022` | 2 | `sharifi2022` | 2 |
| `shimamoto1993` | 2 | `simon2008` | 2 | `toro2014` | 2 |
| `toro2018` | 2 | `wang2025quart` | 2 | `yee1984` | 2 |

**Nothing was removed or edited in `References.bib`.** It is shared with chapters outside
this task's scope, and silent dedupe could change which record a different chapter
resolves to.

**Proposed correction for `mestre2020`, for your approval (Q-4):** keep the first
definition (`References.bib:443`-ish — full author names, `number`, `doi`) and delete the
other five. This is safe *only* because all six describe the same work; the other 20
duplicate keys were **not** examined for record agreement and must be checked
individually before any similar action.

**Citations the chapter still flags as needed but does not invent:** primary Eco2
structural and mutational references beyond `wang2025`, and independent retron-TIR
antiphage assays. No key was invented anywhere.

---

## PART 5 — Optional editorial suggestions, NOT applied

1. **The 0.9455 held-out family-profile recovery.** Worth stating explicitly in
   §`rtmol:sub:unresolved` as the measured quantity that a classifier would reproduce —
   agreement with the annotation system, not biology. Currently implied, not numbered.
2. **The LWR caveat** (`N.P1.10`/`N.P1.11`): median LWR is 1.000 for queries whose family
   is entirely absent from the reference, so LWR is not a membership confidence; pendant
   length over the reference-tree median branch separates (1.96× present vs 4.22–7.00×
   absent). Currently a comment; it bounds every placement claim in the programme.
3. **Record-quality rates in prose** — 95.92% back-translate correctly, 0.11% true
   mismatch, over a 665,332-record census. The table carries the counts; the rates read
   better.
4. **The `U`-bearing uncertainty** — 1,471 of 2,846 cannot be tested.
5. **A methods table** (see Part 3).

---

## PART 6 — Open questions requiring your decision

| # | question |
|---|---|
| **Q-1** | **The three label-collision defects (`FA-02`, `FA-08`, `FA-18`).** Each is a label-offset fix in the accepted plotting resources. May I edit `make_previews_v1.py` / the playground cells and re-export those three PNGs? No data, encoding or denominator would change. `FA-02` is the one that matters: the overprinted text is the conservation values themselves. |
| **Q-2** | **`FA-01`** — left out as redundant with `tab:rtmol:tiers-views`. Insert it anyway, drop the overlapping table rows in its favour, or leave as is? |
| **Q-3** | **The Ec86 substrate length.** "28-nucleotide" was removed as unsourced. If you have the primary Inouye 2004 details, it can be restored with a citation. |
| **Q-4** | **`mestre2020` dedupe** — proposed above. And: should the other 20 duplicate keys be audited for record *disagreement*? That is the dangerous case, and it has not been checked. |
| **Q-5** | **The 12 `[A.*]` numbers** in the chapter still depend on addendum rows that are proposed, not merged into the frozen register; five of those rows are `PROVISIONAL`. Merging the addendum would remove the qualifier burden from those sentences. |
| **Q-6** | **Optional additions 1–5 in Part 5** — which, if any, to apply? |
| **Q-7** | **`FA-16`** remains an unrun proposed experiment and is correctly absent. No action unless you want the proposal described in the text. |

---

## PART 7 — Validation

| check | result |
|---|---|
| figure files referenced exist | **6 of 6 OK** |
| labels | 32, **all unique**, all six figure labels preserved from the baseline |
| internal `\cref` targets | 4 resolve in-chapter |
| cross-chapter targets | `rt-mining-characterization`, `sec:gc:units` — both defined, uncommented, in `DATABASE_CHAPTER_FINAL_NON23_refined.tex`, the chapter actually `\include`d |
| duplicate labels across active chapters | none — only one file defining each target is included |
| citation keys | 6 used, **all defined**; `mestre2020` multiply defined but consistent |
| brace balance | depth 0, 0 stray closers |
| environments | figure 6/6, table 4/4, tabularx 4/4 |
| tabularx column counts | 4/4/3/7 spec vs rows — **all match** |
| required packages in `Thesis.tex` | `graphicx`, `tabularx`, `booktabs`, `cleveref` — all present |
| Task A already included | **yes**, `Thesis.tex:296` — **no edit to `Thesis.tex` was needed or made** |
| numeric audit | 112 distinct tokens; 104 resolve to a register/addendum row; 8 investigated individually and resolved above |
| overlap with the database chapter | **none** — it contains zero mentions of `RVT_1`, TOPRIM, trypsin, TIR, DUF3800, ESMFold, AlphaFold, monophyly, EGxxD or catalytic conservation. Shared ground is the 78,287 population, which is cross-referenced, not restated |

### Compilation limitation

**No LaTeX toolchain exists on Borg** — `pdflatex`, `xelatex`, `lualatex`, `latexmk` and
`tectonic` are all absent. The chapter was **not** compiled. Everything above is static
validation: path existence, label and reference resolution, citation-key definition,
brace and environment balance, column-count arithmetic, and package availability in the
preamble. First compilation should be done in Overleaf, where the figures will also be
visible at final size for the first time.

---
---

# Round 2 — PR #25 final refinement

**2026-11-25, same branch.** Author's instruction: fix the three label collisions from
versioned copies, soften the ~150-column causal claim, correct the "≥ 0.65" threshold,
keep `FA-01` out and `FA-16` absent, preserve the addendum's per-row statuses, check
captions against the corrected text, and revalidate.

## R2-1 · Label collisions repaired — `FA-02`, `FA-08`, `FA-18`

Repaired by **`make_figures_v2_labelfix.py`**, a versioned copy that imports
`make_previews_v1.py` **read-only**. The v1 script's sha256 is unchanged and identical to
the copy in the Stage 4 review package. **No data, arithmetic, encoding, colour or
denominator was touched**; every value is read from the same accepted extract. The
superseded `_v1.png` assets are kept in `figures_task_a/drafts/` for comparison.

| figure | defect | repair |
|---|---|---|
| `FA-02` | both catalytic callouts used `xytext=(s-46, 0.60)`, so states 154 and 155 were drawn one x-unit apart at identical height and overprinted | separate vertical offsets (0.78 / 0.44) plus a translucent backing box so all three callouts stay legible over the curve |
| `FA-08` | the "meets the declared joint criterion" text sat on two data markers; panel B's long tick labels overran into panel A | the criterion becomes a **legend key**; panel spacing `wspace` 0.42 → 0.62 |
| `FA-18` | the red Eco2 callout sat at `y=-1.05`, below the axes, overprinting the `10³` tick label | moved inside the axes to the empty top-left, with headroom added via `set_ylim` |

**A placement bug was found and fixed during the repair.** Moving `FA-08`'s criterion text
into the legend made the legend taller, and the legend then covered real measurements.
Rather than eyeball it, the script now computes the legend's bounding box, transforms every
plotted point into display coordinates and **asserts that none is covered**, searching the
corners in turn. Every in-axes corner was occupied — lower-left hides the control point at
(42.4, 28), upper-left hides four retron points — so the legend was moved to its own band
below the axes, and the footnote dropped to clear it. A legend that hides a data point is
silent data loss, so this is now checked rather than assumed.

The `RT_Ec107-like` row in `FA-18` shows a very thin interquartile box. That is **correct**:
its p25 and p75 are 41 and 43, a two-residue IQR. Not a defect.

## R2-2 · "At least 0.65" was false — corrected

- **Original (mine, round 1).** *"Every family tested shares the RT core fold at a median
  query-normalised TM-score of at least 0.65."*
- **Problem.** The retron–retroviral median is **0.6491**, which is below 0.65. The claim
  was false as a strict threshold.
- **Correction.** Restated without a threshold: *"with median query-normalised TM-scores
  spanning a narrow band from 0.649 to 0.839… and retron to retroviral 0.649, the most
  distant comparison tested."* The scientific interpretation — the core fold is generic and
  therefore cannot establish *retron* — is unchanged and now rests on the observed band
  rather than on a bound that does not hold.
- **Note for the registers.** `N.STR.6`'s own note carries the same loose wording, *"every
  RT family tested shares the core fold at TM >= 0.65, retroviral included."* The chapter no
  longer repeats it. **See S-1 below.**

## R2-3 · The ~150-column explanation is plausible, not demonstrated

- **Original (mine, round 1).** *"…the limitation is the resolution available in roughly 150
  RT-core alignment columns rather than anything specific to retrons."*
- **Problem.** The control being recovered *less* reliably than the subject demonstrates
  that the limitation is **not retron-specific**. It does not isolate column count as the
  cause. I over-claimed; the baseline chapter had been more careful, saying *"without
  uniquely attributing that limitation to the number of aligned columns."*
- **Correction.** *"…the limitation is not specific to retrons. Limited information in the
  roughly 150 reliably homologous RT-core columns is a plausible explanation for it, but
  this design does not isolate that cause: alignment and masking choices, the small number
  of reference units, and substitution-model fit are not separated from column count by the
  experiments performed."* The `FA-08` caption and the figure's own footnote were changed to
  match.
- **Note for the registers.** `FD19`'s header asserts *"SO THE LIMIT IS THE RESOLUTION OF
  ~150 RT-CORE COLUMNS."* Same over-attribution, in an accepted extract. **See S-2.**

## R2-4 · `FA-08` now states that its ten trees are the pruned set

Checked against the extract: `FD19_p1_monophyly_support.tsv` derives from
`P1_MONOPHYLY_RETROVIRAL_PRUNED.tsv` and its header says the unpruned result lives in a
different table and *"must be reported alongside."* **The figure contains only pruned
analyses and cannot distinguish the two** — the unpruned rows are not in it.

Both the caption and the figure footnote now say so explicitly, and the caption carries the
unpruned numbers from the text (4 of 5 under one composition, 0 of 5 under the other).

Those numbers were re-verified directly against the source table
`TASK_A_P1_PHYLOGENY_v1/tables/P1_FAMILY_MONOPHYLY.tsv`: unpruned retron `is_clade` is
**yes/yes/no/yes/yes** across RC_A (4 of 5) and **no** on all five RC_B trees (0 of 5).
Confirmed, not inferred.

## R2-5 · Items confirmed unchanged

- **`FA-01`** — still not placed; zero active `\includegraphics`, three mentions all inside
  comments, with the ready-to-paste block retained.
- **`FA-16`** — absent; one comment recording that it remains an unrun proposed experiment.
- **Addendum statuses** — all 13 `[A.*]` annotations retain their per-row evidence status
  (`ACCEPTED` / `CORRECTED` / `PROVISIONAL`), including the two carried on a continuation
  comment under `tab:rtmol:coverage`. Nothing was flattened to a single status.
- **`References.bib`**, `Thesis.tex` and all other chapters — untouched in this round.

## R2-6 · Final static validation

| check | result |
|---|---|
| PNG paths | 6 of 6 exist; **all PNG, zero PDF references** |
| figure environments | 6/6 each have graphic + caption + label |
| labels | 32, all unique; all six figure labels unchanged since the baseline |
| references | 0 unresolved in-chapter; both cross-chapter targets defined in the included database chapter |
| citations | 6 keys, all defined |
| structure | braces depth 0; figure 6/6, table 4/4, tabularx 4/4; **0 leftover placeholders** |
| corrected statements | false "≥ 0.65" **absent**; "0.649 to 0.839" present; "plausible explanation" present; pruned-set wording present in the `FA-08` caption |
| numeric audit | **165 distinct tokens, 0 unresolved** against register + addendum + verified derivations |
| resolution | every placed figure 338–495 dpi at `width=\textwidth` |

**Still no LaTeX toolchain on Borg.** Not compiled; first compile in Overleaf.

---

## Open items needing a scientific decision (round 2)

| # | item |
|---|---|
| **S-1** | **`N.STR.6`'s note says "TM ≥ 0.65, retroviral included", which is false for 0.6491.** The chapter no longer repeats it, but the accepted register still carries it. Correct the register note, or leave it and rely on the chapter's wording? |
| **S-2** | **`FD19`'s header asserts the ~150-column cause** that we have just softened in the chapter. Same question: amend the accepted extract header, or leave the divergence documented here? |
| **S-3** | **A pruned-vs-unpruned panel for `FA-08` is feasible with no new analysis.** `P1_FAMILY_MONOPHYLY.tsv` already holds the unpruned verdicts and support values. Showing both side by side would make the chapter's most important qualification visible rather than textual. It needs a **new figure-data extract** from that existing table — a data-extraction step, not a new computation — which this round did not authorise. |
| **S-4** | Carried from round 1 and still open: the Ec86 substrate length (**Q-3**), the `mestre2020` dedupe and the unaudited 20 other duplicate keys (**Q-4**), and whether to merge the addendum so the 12 `[A.*]` sentences lose their qualifier burden (**Q-5**). |

---
---

# Round 3 — source errata and FA-08_v3

**2026-11-25, same branch.** Authorised: record formal errata for S-1 and S-2 without
touching frozen registers, and build a pruned-vs-unpruned alternative for FA-08 from
existing measurements. **The manuscript was deliberately not edited in this round.**

## R3-1 · Source errata

`TASK_A_SOURCE_ERRATA_2026-11-25.md` records `E-S1` (`N.STR.6`'s "TM ≥ 0.65", contradicted
by its own value of 0.6491) and `E-S2` (`FD19`'s claim that ~150 columns explain the
resolution limit). Measured values are preserved in both cases; only interpretation is
corrected. A third entry, `E-S3`, records that `FD19` and the pruned table name *different*
unpruned counterparts — both correct, and verified to agree on all 20 paired rows.

Exact replacement text for the frozen sources is held, **unapplied**, in
`TASK_A_SOURCE_ERRATA_PROPOSED_PATCHES_2026-11-25.md` as `P-S1`, `P-S2`, `P-S3`. All three
are note- or comment-only; no value, column, row or schema would change.

**New evidence found while writing `E-S2`.** The paired extract shows that, unpruned, the
retron arm is a clade in **4 of 5 `RC_A`** trees and **0 of 5 `RC_B`** trees across the
*same five alignment-and-mask configurations* — therefore at the *same column counts*.
Reference composition alone flips the outcome, which is direct evidence from accepted data
that column count cannot be the sole operative factor. This strengthens the erratum beyond
a statement of principle.

## R3-2 · `FD19b` — the paired extract

`build_fd19b_extract.py` joins three existing accepted tables; **no new phylogenetics**.
Join key `(composition, alignment_approach, mask, family_group)`.

| check | result |
|---|---|
| pruned rows paired | **20 of 20** |
| `n_target_taxa` agreement | 20 of 20 |
| verdict agreement, `OBSTRUCTION` vs `FAMILY_MONOPHYLY` | 20 of 20 |
| SH-aLRT and UFBoot agreement between the two unpruned tables | 20 of 20 |
| **total correspondence problems** | **0** |
| unpruned rows with no pruned counterpart | 5, all `RC_C_RETRON_ONLY`, verdict `NOT_TESTABLE_FAMILY_IS_ALL_TAXA` — correctly excluded |

## R3-3 · `FA-08_v3`

Three panels on one shared row axis, keeping apart what must stay apart: **A** clade
recovery (topology only), **B** SH-aLRT, **C** UFBoot — the two support statistics are
never merged into one "support" axis. `RC_A` and `RC_B` are separate blocks, never pooled.
Retron and the group-II-intron control appear in every panel.

What the figure shows, all from the extract:

| | unpruned → pruned |
|---|---|
| retron clade, `RC_A` | 4/5 → 5/5 |
| retron clade, `RC_B` | **0/5 → 5/5** |
| retron joint criterion | 3/10 → **2/10** |
| group II intron clade | 6/10 → **6/10**, unchanged |
| group II intron joint criterion | 0/10 → 0/10 |

Two findings worth the author's attention:

1. **Pruning does not improve support.** In `RC_B` all five trees move from not-a-clade to
   a clade with **every support value identical**, and the joint criterion is still met in
   only one. Topology and support move independently, which is exactly why the figure
   separates them.
2. **The control is completely unaffected** by pruning, in all ten trees. The dependence is
   specific to this reference, not a general consequence of removing a distant taxon.

The figure footnote carries the governing caveat: **support was not re-estimated after
pruning** — the pruned table carries the full tree's support for whichever split is closest,
so a line between an open and a filled mark means the closest split *changed identity*. It
also states that the ten trees are **not independent biological replicates**, that `RC_C` is
excluded as `NOT_TESTABLE`, and that pruning an obstructing outgroup cannot establish
monophyly. The title is descriptive by design.

**`FA-08_v3` is not referenced by the manuscript.** `rtmol:fig:lineage` still points at
`FA-08_v2`; `FA-08_v1` and `FA-08_v2` are both retained unmodified. Awaiting approval.

## R3-4 · Decisions honoured

`FA-01` still out · `FA-16` still absent · Ec86 substrate length **not** restored · the
addendum **not** merged, all row-level `ACCEPTED`/`CORRECTED`/`PROVISIONAL` statuses intact ·
`References.bib` **not modified**; the 21 duplicate keys remain recorded in Part 4 for a
separate controlled audit.
