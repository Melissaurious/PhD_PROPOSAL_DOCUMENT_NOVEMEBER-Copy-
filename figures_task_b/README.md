# Task B figures — provenance

Branch `task-b/ncrna-review-2026-11-25`. **All figures are DRAFT and not yet approved.**

## Source

Copied byte-identical (SHA-256 verified) from the accepted figures handoff:

`/home/borg/retron-rt-ncrna-compatibility-FINAL/REVIEW/TASK_B_THESIS_WORKSPACE_2026-11-25/09_handoffs/TASK_B_FIGURES_TABLES_HANDOFF_2026-11-25.zip`
(revision r6, sha256 `a5a6d547…`)

Nothing was redesigned and no scientific analysis was rerun. The PDFs are the
typeset assets; the PNGs are previews for review only.

| figure | file | what it carries | chapter float |
|---|---|---|---|
| **F-1** | `drafts/F1_discrimination_vs_deployability.{pdf,png}` | RiNALMo discrimination, the provenance-matched collapse, the gate interval, and genome-scale precision | `ncrnamol:fig:discrimination` |
| **F-3** | `drafts/F3_Ec67_Ec86_architecture_map.{pdf,png}` | Prediction / observation / measurement on five tracks in Ec67 and Ec86 | `ncrnamol:fig:architecture` |
| **F-4** | `drafts/F4_covariation_vs_power.{pdf,png}` | Covariation against measured power, PPV with the FP reference defined on the panel, power | `ncrnamol:fig:covariation` |
| **F-6** | `drafts/F6_deposit_level_fold_recovery.{pdf,png}` | Deposit-unit fold recovery, the within-Eco1 state control, the non-retron context arm | `ncrnamol:fig:foldrecovery` |

`approved/` is intentionally empty: no figure has been approved.

## Caption requirements carried into the chapter

- **F-1** — the caption states RiNALMo as the measurement, **not** covariance-model bit
  score, and gives the 0.8555 / 0.5103 source values. Panel d separates the 354,240-region
  scan (1:691) from the 177,349-region TEST half (1:698) on which 0.0114 is measured.
- **F-3** — observed base pairs, the **modelled covalent** 2′–5′ branch linkage
  (1.44–1.49 Å, Ec67) and the **nonbonded close contact** (3.16–3.34 Å, Ec86) are
  distinguished by glyph and in words, and are never pooled.
- **F-4** — FP is defined on the panel as *significant and not in the proposed structure*,
  explicitly not an experimentally labelled error, and the **missing matched
  non-homologous control** is preserved on the figure face and in the caption.
- **F-6** — deposit unit; the within-Eco1 52.27 % → 0.00 % state control. The superseded
  92.86 % vs 0 % native/engineered contrast is **not** revived, and the caption says why.

## Known layout issue for final approval

The four figures were rendered at review scale (F-1 is 1240 × 585 pt). At the thesis
text width of ~412 pt, F-1 and F-6 are set in `landscape` to stay legible; even so,
their smallest annotations fall near 4–5 pt. **Before approval these two should be
re-rendered at thesis column width** rather than scaled down. This is a typographic
change only — no scientific value, source table or analysis would change.
