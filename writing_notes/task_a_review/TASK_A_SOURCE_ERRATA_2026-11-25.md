# Task A — errata against accepted sources

**2026-11-25.** Two interpretations carried in accepted Task A sources are not supported by
the measurements those same sources record. Both were authorised for formal correction.

**No frozen register, extract or data file was modified by this document.** Every measured
value is preserved exactly. What is corrected is *interpretation attached to* those values.
Proposed textual patches to the frozen sources are held separately, unapplied, in
`TASK_A_SOURCE_ERRATA_PROPOSED_PATCHES_2026-11-25.md`.

| id | source | what is corrected | measured data |
|---|---|---|---|
| `E-S1` | `TASK_A_THESIS_NUMBER_REGISTER.tsv`, row `N.STR.6` | a threshold claim that one of its own values violates | unchanged |
| `E-S2` | `FD19_p1_monophyly_support.tsv`, header | a causal claim the design cannot isolate | unchanged |
| `E-S3` | pointer disagreement between two headers | no correction needed; verified consistent | unchanged |

---

## E-S1 · `N.STR.6` — "TM ≥ 0.65" is contradicted by the row's own value

**Source.** `OVERLEAF_TASK_A/03_TASK_A_WRITING_AUTHORITY/TASK_A_THESIS_NUMBER_REGISTER.tsv`,
line 75, row `N.STR.6`, column `note`.

**Original text, verbatim:**

> THE CENTRAL NEGATIVE RESULT: every RT family tested shares the core fold at TM >= 0.65,
> retroviral included. The core establishes REVERSE TRANSCRIPTASE and cannot establish
> RETRON.

**Measured values, preserved unchanged.** `N.STR.6` records **0.6491**, median
query-normalised TM for retron↔retroviral, over **6 chain pairs**, status `VERIFIED`. The
six family comparisons in `N.STR.1`–`N.STR.6` are:

| comparison | median TM | register row |
|---|---:|---|
| retron ↔ retron | 0.8391 | `N.STR.1` |
| retron ↔ diversity-generating retroelement | 0.7791 | `N.STR.3` |
| retron ↔ group II intron | 0.7487 | `N.STR.2` |
| retron ↔ G2L4 | 0.7355 | `N.STR.4` |
| retron ↔ defence-associated RT | 0.6869 | `N.STR.5` |
| retron ↔ retroviral | **0.6491** | `N.STR.6` |

**The problem.** 0.6491 is **below** 0.65, so the note's own row is a counter-example to
the note's claim. The statement is false as a strict threshold. It is not a rounding
artefact: the register stores four decimal places and the value is `VERIFIED`.

**Corrected interpretation.** State the observed band rather than a bound:

> THE CENTRAL NEGATIVE RESULT. Median query-normalised TM across the six family
> comparisons spans a narrow band, from 0.6491 for retron↔retroviral — the most distant
> comparison tested — to 0.8391 for retron↔retron. Every family tested shares the RT core
> fold at closely comparable similarity. The core therefore establishes REVERSE
> TRANSCRIPTASE and cannot establish RETRON.

**Evidence limitations that belong with it.** The retroviral comparison rests on **6 chain
pairs** and a **single** retroviral reference; the whole experimental reference set is 20
deposited chains, 19 distinct molecules, 6 families. These are medians over small numbers
of deposited structures, not population rates, and `n_clusters_030` is `-` for this row —
no independence count is defined for it.

**Why the conclusion is unaffected.** The scientific claim never depended on the threshold.
It depends on all six comparisons being close together with the most distant family still
highly similar, which the measurements show directly. Removing the bound removes a false
statement without weakening the inference.

**Downstream implications.**

- **Manuscript** — already corrected. `RT_MOLECULAR_CHARACTERIZATION.tex` §`rtmol:sub:four`
  now reads *"median query-normalised TM-scores spanning a narrow band from 0.649 to
  0.839 … and retron to retroviral 0.649, the most distant comparison tested."* No numeric
  value changed.
- **Figures** — none affected. No Task A figure plots these values.
- **Register** — the frozen row still carries the original note. Patch `P-S1` proposed,
  not applied.

---

## E-S2 · `FD19` header — the ~150-column cause is not isolated by this design

**Source.**
`OVERLEAF_TASK_A/05_VISUALS_AND_FEATURES/figure_data_thesis_FD/FD19_p1_monophyly_support.tsv`,
header lines 12–13.

**Original text, verbatim:**

> SO THE LIMIT IS THE RESOLUTION OF ~150 RT-CORE COLUMNS, not anything specific to retrons,
> and the retron result must NOT be read as stronger than its own control.

**Measured results, preserved unchanged.** The retron arm is a clade in 10 of 10 pruned
trees and meets the joint criterion (SH-aLRT ≥ 80 **and** UFBoot ≥ 95) in 2 of 10. The
group-II-intron method control — independently curated labels, 15 independent clusters, 50
genera — is a clade in 6 of 10 and meets the criterion in 0 of 10.

**What the control does and does not establish.** It **does** establish that the resolution
limitation is **not specific to retrons**: a comparator with independent labels is
recovered *less* reliably than the subject. It does **not** isolate alignment-column count
as the mechanism. The experiments vary alignment approach, mask and reference composition
together; they do not hold column count fixed while varying anything else, nor vary column
count while holding everything else fixed. At least four candidate contributors are not
separated: **reference composition**, **alignment and masking uncertainty**, the **small
number of reference units** (46), and **substitution-model fit**.

**Direct evidence from the accepted data that composition matters independently.** The
paired extract built for `FA-08_v3`
(`figures_task_a/drafts/FD19b_monophyly_pruned_vs_unpruned.tsv`) shows that, **unpruned**,
the retron arm is a clade in **4 of 5** `RC_A` trees and **0 of 5** `RC_B` trees — across
the *same* five alignment-and-mask configurations, therefore at the *same* column counts.
Reference composition alone changes the topological outcome completely. Column count
cannot be the sole operative factor.

**Corrected interpretation:**

> SO THE LIMITATION IS NOT SPECIFIC TO RETRONS: the method control, with independently
> curated labels, is recovered LESS reliably than the subject. Limited information in the
> ~150 reliably homologous RT-core columns is a PLAUSIBLE explanation, but this design does
> not isolate it from reference composition, alignment and masking uncertainty, the small
> number of reference units, or substitution-model fit. The retron result must NOT be read
> as stronger than its own control.

**Downstream implications.**

- **Manuscript** — already corrected (commit `9c46907`). §`rtmol:sub:holdout` names the four
  unseparated contributors explicitly.
- **`FA-08_v2`** — the figure's own footnote already carries the softened wording.
- **`FA-08_v3`** — carries it too, and its RC_A/RC_B split is the direct evidence above.
- **Extract** — the frozen `FD19` header still carries the original. Patch `P-S2` proposed,
  not applied.
- **No measured value anywhere changes.** The counts 10/10, 2/10, 6/10 and 0/10 stand.

---

## E-S3 · Two headers name different unpruned counterparts — verified consistent

Not an error, recorded because it is an ambiguity a later reader will hit.

- `FD19`'s header says the unpruned result is in **`P1_FAMILY_MONOPHYLY.tsv`**.
- `P1_MONOPHYLY_RETROVIRAL_PRUNED.tsv`'s own header says it is in
  **`P1_MONOPHYLY_OBSTRUCTION.tsv`**.

Both exist and both are legitimate. `P1_MONOPHYLY_OBSTRUCTION.tsv` is **schema-matched** to
the pruned table (`verdict`, `obstructing_taxa`, `meets_joint_support_criterion`);
`P1_FAMILY_MONOPHYLY.tsv` uses a different schema (`is_clade`,
`closest_split_supported_jointly`) and spans more families.

**They were checked against each other over all 20 paired rows: 0 disagreements** in
verdict, SH-aLRT or UFBoot. The `FD19b` extract therefore joins against the schema-matched
`OBSTRUCTION` table and carries `FAMILY_MONOPHYLY` as an independent confirmation.

**Proposed clarification, not applied:** have both headers name both tables and state which
is schema-matched. Patch `P-S3`.

---

## Status

| | |
|---|---|
| frozen registers modified | **none** |
| accepted extracts modified | **none** |
| measured values changed | **none** |
| manuscript already consistent with E-S1 and E-S2 | **yes**, commit `9c46907` |
| proposed register patches | `P-S1`, `P-S2`, `P-S3` — written, **not applied**, awaiting approval |
