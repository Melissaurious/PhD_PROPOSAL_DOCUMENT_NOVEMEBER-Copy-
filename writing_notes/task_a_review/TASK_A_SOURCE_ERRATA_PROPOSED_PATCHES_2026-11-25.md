# Proposed patches to frozen Task A sources — NOT APPLIED

**2026-11-25.** Exact replacement text for the three items in
`TASK_A_SOURCE_ERRATA_2026-11-25.md`. **Nothing here has been applied.** These files live
outside this repository, in the accepted research estate, and are frozen.

Each patch changes **interpretive note text only**. No measured value, column, row, row
order or file schema is touched, so no downstream join, count or checksum-verified figure
input changes meaning. Applying all three would alter 2 files and 3 lines of prose.

---

## `P-S1` — `N.STR.6` note

**File.** `/home/borg/retron-rt-ncrna-compatibility-FINAL/REVIEW/OVERLEAF_TASK_A/03_TASK_A_WRITING_AUTHORITY/TASK_A_THESIS_NUMBER_REGISTER.tsv`
**Location.** line 75, row `N.STR.6`, final column (`note`). Tab-separated; only the last
field changes.

**Remove:**

```
THE CENTRAL NEGATIVE RESULT: every RT family tested shares the core fold at TM >= 0.65, retroviral included. The core establishes REVERSE TRANSCRIPTASE and cannot establish RETRON.
```

**Insert:**

```
THE CENTRAL NEGATIVE RESULT: median query-normalised TM across the six family comparisons spans a narrow band from 0.6491 (retron-retroviral, the most distant tested) to 0.8391 (retron-retron). Every family tested shares the RT core fold at closely comparable similarity. The core establishes REVERSE TRANSCRIPTASE and cannot establish RETRON. Bounds: 6 chain pairs and a single retroviral reference for this row; 20 deposited chains, 19 molecules, 6 families overall; medians over deposited structures, not population rates; no independence count is defined (n_clusters_030 = -). CORRECTED 2026-11-25, erratum E-S1: the previous note claimed TM >= 0.65 for every comparison, which this row's own value of 0.6491 contradicts.
```

**Risk.** None to data. The `value` field stays `0.6491` and `status` stays `VERIFIED`.
No script parses the `note` column for a value. One consumer *displays* it: the playground
notebook's `show_register_row()` helper prints register rows verbatim, so after the patch it
would simply print the corrected text. Checked by searching the Task A tooling for reads of
this register.

---

## `P-S2` — `FD19` header, lines 12–13

**File.** `/home/borg/retron-rt-ncrna-compatibility-FINAL/REVIEW/OVERLEAF_TASK_A/05_VISUALS_AND_FEATURES/figure_data_thesis_FD/FD19_p1_monophyly_support.tsv`
**Location.** header comment lines 12–13. All readers skip `#` lines, so no parser is
affected.

**Remove:**

```
# SO THE LIMIT IS THE RESOLUTION OF ~150 RT-CORE COLUMNS, not anything specific to retrons,
#         and the retron result must NOT be read as stronger than its own control.
```

**Insert:**

```
# SO THE LIMITATION IS NOT SPECIFIC TO RETRONS: the method control, with independently
#         curated labels, is recovered LESS reliably than the subject. Limited information
#         in the ~150 reliably homologous RT-core columns is a PLAUSIBLE explanation, but
#         this design does not isolate it from reference composition, alignment and masking
#         uncertainty, the small number of reference units (46), or substitution-model fit.
#         Unpruned, the retron arm is a clade in 4/5 RC_A trees and 0/5 RC_B trees at the
#         SAME column counts, so composition alone changes the outcome. The retron result
#         must NOT be read as stronger than its own control.
# CORRECTED 2026-11-25, erratum E-S2.
```

**Risk.** None. Comment-only; the 20 data rows are untouched.

---

## `P-S3` — clarify the unpruned counterpart in two headers

Optional. Both pointers are correct; they simply name different tables.

**File A.** `FD19_p1_monophyly_support.tsv`, header line 5.
Replace `P1_FAMILY_MONOPHYLY.tsv and must be reported alongside.` with:

```
#         P1_MONOPHYLY_OBSTRUCTION.tsv (schema-matched to the pruned table) and, in a
#         different schema, P1_FAMILY_MONOPHYLY.tsv. The two agree on all 20 paired rows.
#         The unpruned result must be reported alongside this one.
```

**File B.** `/home/borg/retron-rt-ncrna-compatibility-FINAL/REVIEW/mi_rt_2026-11-18/derived/TASK_A_P1_PHYLOGENY_v1/tables/P1_MONOPHYLY_RETROVIRAL_PRUNED.tsv`,
header line 6. Replace `The unpruned result in P1_MONOPHYLY_OBSTRUCTION.tsv stands alongside this one.` with:

```
# The unpruned result stands alongside this one: P1_MONOPHYLY_OBSTRUCTION.tsv
# (schema-matched) and P1_FAMILY_MONOPHYLY.tsv (is_clade schema). Verified to agree on
# all 20 paired rows, 2026-11-25.
```

**Risk.** None. Comment-only.

---

## If you approve

Say which of `P-S1`, `P-S2`, `P-S3` to apply. Each is a single-field or comment-only edit.
I would, in this order: re-verify the target file's current checksum, apply the edit, record
before/after checksums in `08_validation/`, and add the correction to the workspace erratum
`01_evidence_inventory/ERRATUM_2026-11-25_v1.md` as entries `E-04`–`E-06` so the chain
stays complete.

**Until then the frozen sources remain exactly as produced**, and the manuscript is already
consistent with the corrected interpretations.
