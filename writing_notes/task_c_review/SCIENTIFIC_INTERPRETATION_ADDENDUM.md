# Interpretation addendum — what the retrieval controls mean

**2026-11-25.** Results of the two authorised bounded checks, the four interpretive
questions, and proposed wording. **The manuscript has not been revised**; the committed
chapter stands as the reproducible baseline until this is reviewed.

Pre-specification: `FOLLOWUP_PRESPECIFICATION.md`, written before any estimate.
Code and outputs: `followup/`. Exploratory, not confirmatory. No model retrained, no
producer file modified, no distance matrix read — every quantity is a function of AUCs
already saved in `C06_per_query_auc.tsv`.

**Gate passed.** The validated population reproduced at 1,520 queries in 109 genus
blocks, and all **147** published `same_genus` cells of `C06_retrieval_auc.tsv` —
both `auc` and `auc_by_rt_unit` — were reproduced to 1e-4 before anything new was
computed.

---

## 0 · Resolution of the conditional-table discrepancy (review point 1)

**The reviewer is right, and the cause is a labelling error of mine, not a numerical one.**
In the first version of the conditional table the three AUC columns were **query-weighted**
while the contrast column was **RT-unit-weighted**, so the columns did not subtract. Each
number was correct for its own estimator; the table was not.

Both weightings are now given, and within a weighting the columns subtract exactly:

| stratum | queries | RT units | | centroid | random | congruence | contrast | 95 % CI |
|---|---:|---:|---|---:|---:|---:|---:|---|
| **C-low** | 744 | 461 | query-wt | 0.2266 | 0.4739 | 0.3761 | **−0.0978** | [−0.1288, −0.0665] |
| | | | unit-wt | 0.2320 | 0.4666 | 0.3968 | −0.0698 | [−0.1065, −0.0324] |
| **C-mid** | 259 | 187 | query-wt | 0.6387 | 0.5104 | 0.6271 | **+0.1167** | [+0.0621, +0.1702] |
| | | | unit-wt | 0.6383 | 0.5171 | 0.6319 | +0.1148 | [+0.0544, +0.1764] |
| **C-high** | 517 | 295 | query-wt | 0.9167 | 0.5028 | 0.7727 | **+0.2699** | [+0.2356, +0.3040] |
| | | | unit-wt | 0.9023 | 0.5192 | 0.7590 | +0.2398 | [+0.1983, +0.2814] |

The reviewer's arithmetic (−0.0978, +0.1167, +0.2699) is the query-weighted contrast and
is now the headline column. Verified in code: within each weighting,
`AUC(congruence) − AUC(random)` equals the bootstrapped mean contrast to 1e-9.

### The 943 memberships across 772 units

461 + 187 + 295 = 943 stratum-level RT-unit memberships, over 772 distinct units. The
excess is real and matters: **137 units (18 %) straddle strata**, because one RT's
several queries can fall on different sides of a centroid cut-point — 103 units appear in
two strata and 34 in all three.

**Consequence.** The per-stratum bootstrap blocks are (stratum × RT unit) cells, not whole
RT units. Blocking is valid *within* a stratum, but **the three strata are not independent
of one another** and must not be read as three separate samples.

### The negative control failed where it mattered (review point 2)

The pre-specification fixed the rule in advance: *"random must stay near 0.5 within every
stratum. If it does not, the stratification is inducing an artefact and the stratified
result is void."*

| stratum | random (query-wt) | SE | z | verdict |
|---|---:|---:|---:|---|
| **C-low** | 0.4739 | 0.0120 | **−2.18** | **fails the pre-specified check** |
| C-mid | 0.5104 | 0.0217 | +0.48 | passes |
| C-high | 0.5028 | 0.0147 | +0.19 | passes |

**C-low fails.** I honour the rule I wrote rather than argue around it: subtracting the
randomised score does **not** eliminate the selection, and my earlier phrasing that the
contrast "absorbs" it was too confident. The C-low comparison is reported as **descriptive
only** and is not evidence about residual partner-specific information. C-mid and C-high
pass, but they are the strata in which the centroid control already succeeds, so they
cannot answer the question either.

Accordingly, throughout what follows: the conditional analysis is **descriptive**, it is
**not** equivalent to score-level residualization, and **no claim is made that the RT
supplies no information beyond family typicality.**

---

---

## 1 · The headline: the two checks disagree about which result is fragile

I expected unit weighting to shrink the retrieval margin and the centroid comparison to
be robust. **Both expectations were wrong, in opposite directions.**

| | query-weighted | RT-unit-weighted |
|---|---:|---:|
| random baseline | 0.4900 | **0.4840** |
| congruence margin | **+0.0638** | **+0.0631** |
| centroid margin | +0.0416 | +0.0203 |
| centroid as a share of congruence | **65 %** | **32 %** |
| length-only margin | +0.0868 | **+0.1219** |
| length as a share of congruence | 136 % | **193 %** |

**O-1 is resolved and it is not a problem.** 1,520 queries span **772 RT units**
(1.97 queries per unit; the unit is a 50 %-identity RT cluster, 1:1 with `rt_rep_hash`,
*not* the 30 % cluster used elsewhere in the chapter). Weighting each RT unit once
leaves the congruence margin essentially unchanged: **+0.0631 against +0.0638**. The
chapter's open caution that the decline "must not be called halved" can be retired —
there is no decline. The unit-weighted random baseline is 0.4840, not 0.4900, and must
be recomputed rather than carried over.

**But the control ladder is weighting-dependent, and my "65 %" was not labelled.** Under
the producer's own unit weighting the centroid share falls to **32 %**, while the
length share rises to **193 %**. The *number* 65 % is correct and the *claim* built on
it was under-specified. The length finding, by contrast, strengthens under unit
weighting.

---

## 2 · Does any association information survive the centroid control?

**From the congruence score: no. It is not that congruence adds little beyond
typicality — it has no ranking ability at all where typicality fails.**

Stratifying the 1,520 validated queries by how well the family centroid does, and
comparing congruence to `random` **within** each stratum (so the stratum selection
affects both equally):

**See §0 for the corrected, consistently weighted table.** Query-weighted contrasts are
−0.0978 (C-low), +0.1167 (C-mid) and +0.2699 (C-high).

On the 49 % of queries where the true partner is atypical for its family, the
co-evolution score does not exceed chance. **This is descriptive, not a test**: the strata
are cut on an observed score, the scores share a candidate set, and C-low fails the
pre-specified negative control (§0). It bounds how confidently the margin can be called
partner-specific; it does **not** show that the RT carries no information beyond family
typicality.

**The mechanism is visible in the score definition and confirmed in the data.**
`knn_congruence` is the mean ncRNA distance to the true partners of the *k nearest RTs*;
`centroid` is the mean ncRNA distance to *all* family members. The first is a
locally-weighted version of the second. Across queries they correlate at
**Pearson r = +0.606** (Spearman +0.600). The RT only chooses *which* family members to
average over; if that choice is uninformative, the score degenerates to typicality.

**Caveat, reported rather than buried.** In C-low the `random` score sits at 0.4739,
z = −2.18 against 0.5, so that stratum is mildly selected; C-mid and C-high are clean
(z = +0.48, +0.19). The within-stratum congruence-minus-random contrast is what absorbs
this, which is why it, and not the raw congruence AUC, is the reported statistic.

### The paired contrast is not robust, and should not carry weight

| blocking | blocks | mean Δ(congruence − centroid) | 95 % CI |
|---|---:|---:|---|
| RT unit | 772 | +0.0427 | [+0.0224, +0.0636] |
| connected component | 78 | +0.0726 | [+0.0028, +0.1446] |
| **RNA family** | 20 | **+0.0022** | **[−0.0495, +0.0570]** |

Query-level mean +0.0222, with congruence better on 34.7 % of queries, centroid better
on 31.0 %, tied on 34.3 % — close to symmetric. Under the coarsest and most
generalisation-relevant blocking the contrast is indistinguishable from zero. **The
paired contrast should not be reported as a result.** Its point estimate is also
arithmetically the difference of the two pooled AUCs, so it adds uncertainty and a
distribution, not a new estimate. The stratified analysis in the table above is the
informative one.

---

## 3 · What *does* survive: length, which is not partner information either

The same correlations that condemn congruence exonerate length as a *separate* effect:

| pair | Pearson r |
|---|---:|
| congruence ↔ centroid | **+0.606** |
| congruence ↔ length | **+0.032** |
| centroid ↔ length | **−0.031** |

Length is **statistically orthogonal** to both congruence and typicality, and under unit
weighting its margin (+0.1219) is nearly **double** congruence's (+0.0631).

So the retrieval experiment contains at least two nearly independent sources of ranking
information: **family typicality**, which the congruence score largely re-expresses, and
**ncRNA length**, which is independent of it and larger. Neither is partner-specific.
Length is a gross molecular property that tracks family and subfamily structure.

**The defensible statement is therefore sharper than the one now in the chapter:** after
accounting for family typicality, what remains in this experiment is RNA length, not
sequence congruence. This does not show that RT and ncRNA sequences carry no
partner-specific information. It shows that *this retrieval design, on this population,
does not isolate any.*

---

## 4 · The four interpretive questions

### 4.1 Genus validation: label correction or population selection?

**Entirely population selection.** Validation removes queries; it never recomputes a
score, so every retained query's AUC is bit-identical before and after. The pooled
change is a change of population by construction.

| score | shipped (2,973) | retained (1,520) | removed (1,453) |
|---|---:|---:|---:|
| knn_congruence | 0.6139 | 0.5538 | **0.6768** |
| knn_gc | 0.5542 | 0.5242 | 0.5855 |
| knn_kmer | 0.5884 | 0.5661 | 0.6118 |
| knn_length | 0.5626 | 0.5768 | 0.5478 |
| centroid | 0.5338 | 0.5315 | 0.5361 |
| random | 0.4988 | 0.4900 | 0.5081 |

The removed queries score far higher on congruence (0.6768). The reason is not that
their labels were "corrected" but that their decoy pools were never genus-controlled:
a query whose recorded genus was `uncultured` drew its "same-genus" decoys from the
`uncultured` block, which is not a genus. **The correct description is: the reduction
removes queries for which the stated taxonomic control was not in force.** The `random`
baseline also differs between the two sets (0.4900 vs 0.5081), independent evidence that
they are different populations rather than the same population re-scored.

### 4.2 Can the centroid advantage be called a "contribution"?

**No.** Three reasons, and the chapter's current phrasing should change:

1. **AUC margins are not additive.** Two scores each beating chance by 0.04 do not
   jointly beat it by 0.08; nothing licenses treating one margin as a portion of
   another.
2. **The ratio is weighting-dependent** — 65 % query-weighted, 32 % unit-weighted (§1).
   A quantity that moves by a factor of two with an arbitrary weighting choice cannot
   be an information share.
3. **The ratio is not the finding anyway.** The finding is conditional and scale-free:
   congruence does not exceed chance where the centroid control fails.

Proposed replacement in §5 below.

### 4.3 Is the outside-operon reversal comparable to the in-operon result?

**No — and the chapter currently overstates it.**

| | in-operon | outside / partly outside |
|---|---|---|
| groups / representatives | 15 / 792 | **4 / 139** |
| Δr (the primary scale) | −0.1102 [−0.1627, −0.0659] | **+0.0584 [−0.0090, +0.1525]** |
| Δρ (rank scale) | −0.0904 [−0.1402, −0.0400] | +0.1553 [+0.0548, +0.3489] |
| interval width, rank scale | 0.100 | **0.294** |

On the **correlation scale — the scale on which the primary result is reported — the
outside-operon interval includes zero.** Only on the rank scale does it exclude zero,
from 4 groups and 139 representatives, with an interval three times wider. The honest
claim is a sign change in the point estimate plus a rank-scale interval excluding zero
in a small stratum, supported by the fact that both of the only two RT-favouring
verdicts in the whole analysis fall there — not a demonstrated reversal of equal
standing to the main result.

### 4.4 Are the MI ladder and the operon comparison independent?

**No. They share most of their material.**

The MI null ladder covers 5 groups; the operon comparison's in-operon stratum covers
9 RNA families. **Four of the five MI groups — `TypeIA_IIAI`, `TypeIB1`, `TypeIIIA2`,
`TypeXIIIB_Ne144` — are among those nine.** Only `OutgroupA` is not.

They are genuinely distinct in *question* (site-level column dependence vs
whole-molecule distance congruence), in *method* (constrained permutation vs a
comparator correlation), and in *unit* (alignment columns vs comparator groups). Their
agreement therefore bounds the risk that either result is a **method-specific**
artefact. It does **not** bound the risk that both reflect a property of the same
sequences. "Converging evidence" should become "methodologically distinct tests on
substantially overlapping populations."

---

## 5 · Proposed wording changes

Not yet applied. Each is keyed to the chapter text as committed at `cb7d65b`.

### W1 · §2.2 — replace the margin-share claim with the conditional result

> **Now:** "…and the family-centroid control, which carries no pairing information
> whatsoever … reached 0.5315, or 65 % of the full-sequence margin."

> **Proposed:** "…and the family-centroid control, which carries no pairing information
> whatsoever because it ranks each candidate only by its distance to the typical RNA of
> its family, reached 0.5315. The comparison that matters is not the size of that
> margin, which depends on how queries are weighted, but what happens when the two
> scores disagree. Splitting the queries by how well the centroid control performs,
> the co-evolution score beats chance only where the centroid control already succeeds:
> on the 744 queries — nearly half — whose true partner is atypical for its family, it
> ranks that partner *below* chance (0.376 against a randomised 0.474, interval
> excluding zero). The two scores correlate at r = 0.61 across queries, which the score
> definitions explain: the co-evolution score is the mean distance to the partners of
> the nearest RTs, a locally weighted version of the distance to the whole family. The
> RT chooses which family members are averaged; it does not supply information the
> family average lacks."

### W2 · §2.2 — state that unit weighting leaves the margin intact, and say what it moves

> **Proposed addition:** "Weighting each RT 50 %-identity cluster once rather than each
> query leaves the co-evolution margin essentially unchanged (+0.063 against +0.064 on
> a recomputed randomised baseline of 0.484, over 772 clusters). What unit weighting
> does change is the standing of the controls: the family-centroid margin falls to a
> third of the co-evolution margin, while the length-only margin rises to nearly twice
> it."

### W3 · §2.2 — the surviving effect is length, and it is independent

> **Proposed addition:** "Length and typicality are not the same effect: the length
> score is statistically orthogonal to both the centroid control and the co-evolution
> score (r = 0.03 and −0.03). The experiment therefore carries at least two nearly
> independent sources of ranking information — how typical the RNA is of its family, and
> how long it is — and the co-evolution score largely re-expresses the first. Neither is
> partner-specific."

### W4 · §3.3 — temper the operon reversal

> **Now:** "…the pattern did not merely weaken but reversed: on the rank-based measure
> their mean difference was +0.155 … favouring the RT…"

> **Proposed:** "…the pattern weakened and its point estimate changed sign. On the
> correlation scale the interval still includes zero (+0.058, −0.009 to +0.153); on the
> rank scale it excludes it (+0.155, +0.055 to +0.349). This stratum holds 4 groups and
> 139 representatives against 15 and 792, and its interval is three times wider, so it
> does not stand on the same footing as the primary comparison. What can be said is that
> the neighbour's advantage is not detectable outside the predicted operon, and that
> both of the only two comparisons in the whole analysis favouring the RT fall here."

### W5 · §6 — the MI and operon results are not independent replication

> **Now:** "Two results narrow this interpretation rather than merely illustrating it."

> **Proposed:** "Two results narrow this interpretation, though they are not independent
> confirmations of one another: four of the five groups in the site-level analysis are
> among the nine RNA families of the comparator analysis, so their agreement bounds the
> risk of a method-specific artefact but not of a property peculiar to these sequences."

### W6 · §2.2 — the genus-validation effect is selection, stated as such

> **Proposed addition:** "No score was recomputed in this validation; the change is a
> change of population. The queries removed scored markedly *higher* (0.677 against
> 0.554), because a query whose recorded genus was a placeholder drew its 'same-genus'
> decoys from a block that is not a genus. The reduction removes queries for which the
> stated taxonomic control was never in force."

### W7 · figure 1 caption — label the weighting

Add: "Margins are query-weighted; the centroid share falls to a third and the
length share rises to nearly twice the co-evolution margin when each RT 50 %-identity
cluster is weighted once."

---

## 6 · Embedding resources — framing, per the instruction

Three separations to hold, none of which the current text violates but all of which
should be explicit:

1. **Historically explored, distinct population.** The embedding work is keyed to
   `PAIR-ELIG`. No crosswalk to the accepted 43,255-combination resource exists anywhere
   in the layer — the three apparent matches found when searching for it are substrings
   inside sha256 digests. **Exact canonical sequence correspondence is therefore not
   demonstrated**, and the population must be described as separately explored, not as a
   subset or sample of the accepted resource.
2. **Reusable resources ≠ model-performance claims.** Reusable and verifiable: the
   caches themselves (file counts, byte integrity and checksums verified; 61,000+ files,
   0 integrity failures), the producing scripts (58 of 66 git-verified), the region
   definitions, and the governance records. Exploratory and **not** reusable as evidence:
   every retrieval, likelihood and specificity estimate, because `PAIR-ELIG` is
   registered `EXHAUSTED`, `reusable: NO - PERMANENTLY`. Array *contents* were never
   verified — `content_verified = NO` in every manifest.
3. **A successful calculation is not a biological result.** That an embedding was
   produced, or that retrieval ran, establishes nothing about molecular compatibility,
   binding, cognacy or orthogonality. The chapter's current subsection already says this;
   it should not be softened.

---

## 7 · What remains unresolved

1. **Strict score-level residualization is still not possible** from saved data
   (pre-spec §4): the per-candidate score vectors are discarded at
   `c06_retrieval.py:363`. The conditional analysis above is a weaker substitute. If the
   strict version is wanted it is a bounded producer-session job — re-run `c06` with the
   per-candidate vectors retained, then residualize within each query.
2. **The C-low selection effect** (`random` z = −2.18) is absorbed but not eliminated.
3. **Why RNA length is informative while RT length is near chance** remains unexplained,
   and §3 above makes it the leading open question about this experiment rather than a
   footnote: length is now the largest surviving effect in the retrieval design.


---

## 8 · Disposition of W1–W7 after review

| | review ruling | what was applied |
|---|---|---|
| **W1** | modify substantially | The "65 % of the margin" claim is **removed everywhere**, in text and figure. The centroid AUC (0.5315) is retained with a plain statement that the control never consults the RT. The conditional result is kept as explicitly exploratory, with the weighting named and the failed negative control stated. No claim that RT-specific information is absent, or that congruence "merely reproduces" the centroid. |
| **W2** | adopt | Applied: 1,520 queries = 772 RT 50 %-identity clusters; query-weighted +0.0638, cluster-weighted +0.0631 on a separately recalculated baseline of 0.4840; the central estimate is stable to the counting unit while the controls' relative standing is not. No margin ratios presented as information fractions. |
| **W3** | reject as written | Rejected and rewritten. The orthogonality claim is gone. The text now states that RNA length is the strongest single descriptor under either weighting, that the score **still selects its evidence through the RT's sequence neighbourhood** so length is not shown to be free of partner-level information, and that the RNA-length / RT-length asymmetry is unresolved and is the central open question about the design. |
| **W4** | adopt with qualifications | Applied: the correlation-scale interval includes zero (+0.058, −0.009 to +0.153); the rank-scale interval excludes it; 4 groups and 139 representatives against 15 and 792, interval three times wider. Framed as an exploratory difference associated with predicted operon position, explicitly not a demonstrated reversal or mechanism. The M4 caption now carries the same qualification. |
| **W5** | adopt with clarification | Applied in the weaker form. Exact molecular overlap **cannot be computed**: neither `P08_triangulation.tsv` nor `O09_block_structure.tsv` retains group membership, only group sizes. The text therefore reports shared RNA-**family labels** (four of five), says the underlying observations cannot be settled from the retained tables, and avoids calling the analyses independent confirmations. |
| **W6** | adopt | Applied: validation removes queries and recomputes nothing; removed queries scored higher (0.677 vs 0.554) because a placeholder genus drew decoys from a block that is not a genus, so the stated control was never in force for them. |
| **W7** | modify | Applied: both panels labelled query-weighted; the margin-ratio annotation replaced with "ranks by typicality alone: the RT is never consulted"; the caption now explains what the centroid and length controls mean biologically instead of quoting ratios, and points to the text for the cluster-weighted sensitivity. |

### Additional safeguards applied

- The retrieval procedure is described as a descriptive comparison of ranking performance,
  **not a validated predictor of molecular coevolution**.
- The embedding work keeps its separate historical status, with the **absence of a verified
  crosswalk** to the accepted resource stated in the chapter itself.
- Its effective sample size (~12.5) is explicitly confined to that population and **must not
  be carried over** to the genomic associations.
- The conditional analysis is nowhere presented as confirmatory or as residualization.
- The M4 comparison and the ancestry-aware MI ladder remain central, with their population
  and evolutionary limitations intact.
