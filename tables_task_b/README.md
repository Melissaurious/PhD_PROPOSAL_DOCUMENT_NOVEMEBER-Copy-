# Task B tables — provenance

Branch `task-b/ncrna-review-2026-11-25`. **Source data, verified; the LaTeX tables are DRAFT.**

`drafts/` holds the *verified source tables* from the accepted handoff. The readable
LaTeX tables were generated from them and are typeset inline in
`ncRNA_MOLECULAR_CHARACTERIZATION_REVIEW.tex` so the chapter stays self-contained and
includable.

The four figure source tables match their **render-time** SHA-256 values recorded in
`SHA256SUMS.as_verified_at_render`, i.e. the figures and the chapter quote the same numbers.

| table | chapter float | generated from |
|---|---|---|
| **T-1** RNA population, counting units, molecular objects and coordinate frames | `ncrnamol:tab:units` | `T1_COUNTING_UNITS_AND_COORDINATE_FRAMES.md`, `T1_CANONICAL_FILTERS.tsv`, `T1_SCHEMA.tsv` |
| **T-4** Molecular architecture evidence matrix (E1–E5) | `ncrnamol:tab:architecture` | `T4_ARCHITECTURE_FEATURE_EVIDENCE_MATRIX.tsv` (25 features; abridged in the chapter to those discussed) |
| **T-5** Measured template intervals and coordinate containment | `ncrnamol:tab:template` | `T5_B1_template_label_per_reference.tsv`, `T5_B2_template_label_per_rna.tsv`, `T5_T02_reference_level_containment.tsv` |
| **T-7** Representation coverage and the supervision ceiling | `ncrnamol:tab:resources` | `T7_RNA_FEATURE_READINESS.tsv`, `T7_A3_pooled_store_registry.tsv`, `T7_D1_evidence_class_separation.tsv` |

Also present: `FIG_F*_SRC_*.tsv`, the four figure source tables, for cross-checking any
value quoted in a caption.

## Placeholders deliberately preserved

No table cell was invented. Where a measurement does not exist the table says so in the
resource's own vocabulary rather than leaving a blank:

- **msr region and the msr/msd boundary** — `E5`, 0 of 23,133 and 0 of 175. No coordinate
  exists anywhere in the project.
- **Native transcript 5′ and 3′ ends** — `E5`, 0 of 23,133 and 0 of 175. These read an
  explicit sentinel on every RNA, not a blank.
- **Functional validation of a model-positive RNA** — `E5`, 0 of 23,133 by construction.
- **Template transfer to homologues** — recorded as a **closed route**, not as a missing
  number: it failed its own pre-registered baseline.
