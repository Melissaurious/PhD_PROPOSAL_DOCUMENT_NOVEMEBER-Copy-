# Pre-specification — centroid-adjusted and RT-unit-weighted retrieval

**Written before any estimate was computed.** 2026-11-25.
Branch `task-c/native-correspondence-review-2026-11-25`. Exploratory, not confirmatory.
No model is retrained, no producer file is modified, no new population-scale computation
is run. Every quantity below is a function of scores already saved on disk.

---

## 0 · What is on disk, and the limit it imposes

`rt_ncrna_coevolution_2026-11-04/data/C06_per_query_auc.tsv` — 11,198 rows, one per
query, with one AUC per score. Columns: `nc_detection_model`, `pool`, `rt_unit`,
`ncrna_unit`, `n_decoys_total`, and `auc_{random, taxonomy, knn_congruence, knn_length,
knn_gc, centroid, knn_kmer}`.

**The candidate-level score vectors were not saved.** `c06_retrieval.py` builds, for each
query, a vector of scores over the true partner plus its decoys, converts it immediately
to a single AUC (line 356–363), and discards the vector. Nothing on disk holds a
per-candidate `knn_congruence` or `centroid` value.

### Consequence, stated plainly

**Score-level residualization is not possible from saved data.** The strict operation —
regress each candidate's congruence score on its centroid score *within a query*,
re-rank the candidates on the residuals, recompute the AUC — requires the per-candidate
score vectors, and therefore requires re-running retrieval over the distance matrices
`D_nc`, `D_rt`, `D_len`, `D_gc`, `D_km`. That is a population-scale recomputation and is
outside what has been authorised.

What follows is therefore **not** called residualization. It is a per-query conditional
analysis, which answers a related but weaker question, and the difference is stated in
every result. Section 4 below records exactly what a strict residualization would need,
as a bounded request to put to the producer session if it is wanted.

---

## 1 · Population, fixed before estimation

The validated same-genus population, reproduced exactly as
`v61_coevolution_genus_controls.py` defines it, not re-derived:

1. take `pool == "same_genus"` rows of `C06_per_query_auc.tsv` (2,973 queries);
2. join to `pairs_rt50_nc80_annotated.tsv` on
   `(nc_detection_model, ncrna_unit -> ncrna_rep_sha)`, keeping the **first** row per
   key in file order, which is what `c06` itself does;
3. a genus is invalid if it is a placeholder, appears in `V59_rankshift_labels.tsv` with
   `n_cross_row > 0`, or appears in this file at a rank above genus without also
   appearing at genus;
4. retain queries whose genus is valid.

Expected: **1,520 retained** of 2,973, in **109** genus blocks. This is a **gate**: if
the reproduction does not return 1,520/109 and does not reproduce every published
`auc` and `auc_by_rt_unit` cell of `C06_retrieval_auc.tsv` for `pool == same_genus`, the
analysis stops and reports the failure rather than its results.

**The scores themselves are never recomputed.** Validation removes queries; it does not
alter any retained query's AUC. This is relied on in §3.1.

---

## 2 · Estimator A — paired per-query contrast against the centroid control

For each retained query $q$:

$$\Delta_{\text{cong}-\text{cent}}(q) = \mathrm{AUC}_{\text{knn\_congruence}}(q) - \mathrm{AUC}_{\text{centroid}}(q)$$

Both AUCs are computed on the **identical candidate set** — same true partner, same
decoys, same query — so this is a within-query paired contrast.

**Reported:** mean $\Delta$; the sign distribution (wins / losses / ties, ties being
common because an AUC over few decoys is discrete); and interval estimates per §5.

**Stated in advance, because it would otherwise look like a result.** The mean of the
per-query differences is arithmetically identical to the difference of the two pooled
AUCs, since the random baseline cancels. The paired framing adds **an uncertainty
estimate and a per-query distribution**, which the pooled difference does not have. It
adds no new point estimate, and it is not a decomposition.

**It is not an explained-variance fraction, and no ratio of margins is interpreted as
one.** AUC margins are not additive: two scores each beating chance by 0.04 do not
"together" beat it by 0.08, and a score reproducing 65 % of another's margin has not
been shown to supply 65 % of its information.

---

## 3 · Estimator B — the conditional test, which is the question actually asked

"Does any association information remain once the no-pairing-information control is
accounted for?" is answered by asking whether congruence works **where the centroid
control fails**.

Retained queries are stratified by $\mathrm{AUC}_{\text{centroid}}(q)$ into:

| stratum | definition | meaning |
|---|---|---|
| **C-low** | $\mathrm{AUC}_{\text{centroid}} \leq 0.5$ | the true partner is *not* typical of its family relative to the decoys |
| **C-mid** | $0.5 < \mathrm{AUC}_{\text{centroid}} < 0.75$ | |
| **C-high** | $\mathrm{AUC}_{\text{centroid}} \geq 0.75$ | the true partner is typical; centroid alone nearly solves the query |

Cut-points are fixed here, before estimation, on the interpretable scale of the AUC
itself rather than on quantiles of the observed data.

Within each stratum, the comparison is $\mathrm{AUC}_{\text{knn\_congruence}}$ against
$\mathrm{AUC}_{\text{random}}$ **on the same queries**.

**Decision reading, fixed in advance.** If congruence exceeds random in **C-low** with
an interval excluding zero, then some ranking information survives that the family
centroid does not supply. If it does not, then on this evidence the retrieval margin is
not separable from family typicality.

**Built-in negative control.** `random` is measured on the same queries and must stay
near 0.5 within every stratum. If it does not, the stratification is inducing an
artefact and the stratified result is void; this is reported either way.

**Known dependence, not hidden.** All scores for a query share one decoy draw, so
`centroid` and `knn_congruence` are correlated through the sampling as well as through
the biology. Conditioning on one and reading the other is descriptive. The `random`
control is what makes it interpretable: it is subject to the same shared draw.

---

## 4 · What a strict residualization would require

Recorded so the gap is a bounded request rather than a vague wish. It needs
`c06_retrieval.py` re-run with one added output: for each query, the per-candidate
vectors of `knn_congruence` and `centroid` plus the index of the true partner. Then,
within each query, fit $s_{\text{cong}} = \alpha + \beta\, s_{\text{cent}} + \varepsilon$
across that query's candidates, re-rank on $\hat\varepsilon$, and recompute the AUC. A
per-query fit avoids pooling across families, which would leak family identity. This is
a producer-session job because it re-reads the distance matrices.

---

## 5 · Uncertainty and blocking, fixed in advance

Queries are not independent: one RT contributes many, and RT and ncRNA relatedness
chains across families.

| | resampling unit | why |
|---|---|---|
| **Primary** | **RT unit** (`rt_unit` in the per-query file, which holds `rt_rep_hash`) | the producer's own CI convention (`c06_retrieval.py:48`) |
| Sensitivity 1 | **connected component** of `C03_components.tsv`, blocking `blk_seq_both` | the strongest available independence unit; the project's own $n_{\text{eff}}$ is 22.6 over all families |
| Sensitivity 2 | **RNA family** | coarsest; only 7 blocks, so wide by construction |

Procedure, identical for every estimator: average the per-query statistic **within**
each block, then resample blocks with replacement, $B = 10{,}000$, and report the
2.5th and 97.5th percentiles of the block-mean. Seed fixed at 20261125.

**Unit semantics, verified before use.** `rt_unit` and `rt_rep_hash` are 1:1 in
`pairs_rt50_nc80_annotated.tsv` (2,406 each, no one-to-many in either direction), and
the clustering level is `rt50_nc80` — so the RT unit is a **50 %-identity RT cluster**,
not the 30 % cluster used elsewhere in this chapter. The two must not be conflated.

---

## 6 · Estimator C — the RT-unit-weighted retrieval estimate

The producer already defines this estimator and publishes it for the as-shipped
population as `auc_by_rt_unit`. It has never been computed on the validated population.

$$\mathrm{AUC}^{\text{unit}} = \frac{1}{|U|}\sum_{u \in U}\ \frac{1}{|Q_u|}\sum_{q \in Q_u} \mathrm{AUC}(q)$$

$U$ = distinct RT units among retained queries; $Q_u$ = that unit's retained queries.
Each RT unit contributes once regardless of how many queries it carries.

**Gate before reporting:** the same code must reproduce every published `auc` and
`auc_by_rt_unit` value for `pool == same_genus` in `C06_retrieval_auc.tsv` to 1e-4.

**Reported:** unit-weighted AUC for every score; $|U|$; the margin against the
unit-weighted `random` baseline, which is itself recomputed under unit weighting and
need not be 0.4900; and the query-weighted figures **beside, never replacing**, them.

---

## 7 · Leakage, checked rather than assumed

| route | status |
|---|---|
| query identity into its own neighbourhood | barred by `c06`: the query RT, and every RT sharing a true partner with it, are excluded (`barred` set) |
| true partner into the evidence set | barred by the same set |
| RT information into the centroid score | none: `centroid = nanmean(D_nc, axis=1)` uses no RT at all, which is why it carries no pairing information |
| **true partner into its own centroid** | **present and symmetric**: the family mean includes every ncRNA, so each candidate's own zero self-distance lowers its mean by $1/n$ — it applies to decoys and true partner alike, so it is not differential, but it is recorded |
| family label into the stratification | none: strata are cut on the centroid AUC, not on family; family-level results are reported separately |

---

## 8 · What these results may and may not be used for

They are **exploratory**. They may qualify the interpretation of an existing published
retrieval result. They may **not** be reported as a confirmatory test, used to claim
molecular compatibility, binding or specificity, or used to revise any producer table.
The manuscript is not edited until the findings and proposed wording have been reviewed.
