# Scientific review — native retron RT–ncRNA correspondence chapter

**Reviewed file:** `TASK_C_NATIVE_RT_NCRNA_CORRESPONDENCE.tex` (956 lines, 5,426 words, one figure
placeholder, one table) · **Branch:** `task-c/native-correspondence-review-2026-11-25`
**Review date:** 2026-11-25 · **Method:** every quantitative claim re-derived from the producing
tables and scripts, not from the evidence register or the handoff summaries.

---

## 0 · Summary judgment

The chapter is scientifically sound in its structure, its hedging and its counting discipline. It
does not overclaim, it keeps co-location separate from partnership, and it states its comparator as
a linked-history comparator rather than a negative control. Every number I re-derived from the
producing tables matched the text. There is no claim in this chapter that the sources contradict.

**The deficit is not structure and not overstatement. It is reporting completeness.** In three
places the chapter describes a control in its methods and then omits that control's result; in two
places it reports the less informative of two available rungs of the same ladder; and in one place
it describes a weighting scheme that the source does not use. Every one of those omissions happens
to run in the direction that makes the evidence look *cleaner* than it is — not because anything was
hidden, but because the favourable summary was the one that reached the draft. Correcting them makes
the chapter both more honest and, in two cases, scientifically **stronger**, because the omitted
numbers are the ones that discriminate between the competing explanations the chapter sets out to
separate.

Findings are numbered **F1–F15** and carry a severity: **[correction]** = the text as written is
inaccurate; **[omission]** = a result exists, is verified, and materially changes interpretation;
**[addition]** = evidence outside the current source set that bears on the chapter's question;
**[defect]** = a build or reference problem.

---

## 1 · Strengths worth preserving

These are not courtesies; each is a thing the draft does that is easy to get wrong and expensive to
re-fix later.

1. **The five-way distinction is maintained throughout** — co-location, statistical correspondence,
   linked inheritance, molecular coadaptation, functional activity. §1.1's treatment of the
   accessory phosphoribosyltransferase anchor and of divergent-RT domain non-detection is exactly
   right, and it is placed *before* any comparison, where it governs.
2. **The neighbouring protein is correctly framed** as a linked-history comparator that "could itself
   participate in retron biology," not as a non-interacting negative. This is the single most
   important interpretive choice in the chapter and it is made correctly.
3. **Predicted operon membership is never upgraded to co-transcription.** Stated three times, each
   time where a reader might slip.
4. **CM non-detection is never read as RNA absence** (§1.2, §4.2), and the annotation-limitation
   reading of 70/169 is correct and correctly bounded to a published, recovered subset.
5. **Counting units are kept apart**, including the hardest case: "the 19 and 12 are alternative
   reductions of the same population, not sequential stages."
6. **The DCA section refuses a tempting negative claim.** "*No full DCA model was fitted*; this is a
   feasibility assessment ... not a failed prediction of molecular contacts" is the right sentence.
7. **The Ec86 region-Y argument is the best paragraph in the chapter.** Observing that the
   experimentally supported RNA-binding fragment (residues 255–320) lies entirely outside the
   191-state RT-core alignment converts a null result into a statement about what the instrument
   could have seen. Verified: 320 − 255 + 1 = 66 residues, and the 191 match states are the
   `RVT-Retrons` `#=GC RF` states from `a10_all_rts.pfam.sto`.
8. **No new retron type is proposed**, and the architecture table says so in its own caption.

---

## 2 · Corrections — the text as written is inaccurate

### F1 · [correction] The 274-query estimate is query-weighted, not one-per-unit

§2.1 states: *"The former result is weighted by query, whereas the latter uses one query per
retained identity-based unit."*

The second half is wrong. Both estimates are query-weighted. The +0.0935 is the query-weighted pool
of **seven RNA-family rows** of `P10_ablation_grid.tsv` (`pool=same_genus`, `query_repr=rt_full`,
`cand_repr=rna_full`, no `group`), whose `n_queries` sum to 274. There is no one-per-unit reduction
anywhere in that table.

This matters because the weighting is load-bearing:

| pooling of the same seven rows | AUC | random | margin |
|---|---:|---:|---:|
| **query-weighted** (the reported figure) | 0.6173 | 0.5238 | **+0.0935** |
| unweighted family mean | 0.6015 | 0.5227 | +0.0788 |

**Fix:** state that both margins are query-weighted, that the 274-query design differs from the
1,520-query design in its *representation ablation* rather than its weighting, and give the
family-mean alternative so the reader can see the weighting is a choice.

### F2 · [correction] The one-per-family sensitivity set is drawn from 19 groups, not 15

§3.1 introduces the one-group-per-family repeat immediately after the 15-group in-operon primary
comparison, implying it is nested within it. It is not. `p09_triangulation_meta.py:99–101` builds
`ALL_eligible_one_per_family` from **all 19 eligible groups**, keeping the largest-`n_tips` group per
family. Its 9 groups / 579 tips are therefore a reduction of the 19, not of the 15.

The direction and magnitude in the text (−0.093, [−0.128, −0.059]) are correct. Only the stated
population is wrong. Given that this chapter's whole method is counting-unit discipline, this one
should be exact.

### F3 · [defect] `rt-mining-characterization` is a multiply-defined label

It is defined in **both** `RT_MOLECULAR_CHARACTERIZATION.tex` and
`DATABASE_CHAPTER_FINAL_NON23_refined.tex`, both of which `Thesis.tex` includes. The `\cref` at
line 26 of this chapter will resolve to whichever is read second, and LaTeX will warn. Not this
chapter's fault, but it is this chapter's cross-reference. All eight other references resolve
correctly; all five citation keys exist in `References.bib`.

---

## 3 · Omissions that change interpretation

### F4 · [omission] **The family-centroid control is described in methods and never reported — and it reaches 65 % of the headline margin**

This is the most important finding in this review.

§2.1 states that *"the family-centroid control tested whether simply selecting a typical family RNA
would suffice."* Its result never appears. Here is the full score ladder on the validated
1,520-query population, from `V61_c06_same_genus_validated.tsv`, row `family == "__POOLED__"`:

| score | ncRNA representation | AUC | margin vs random | % of congruence margin |
|---|---|---:|---:|---:|
| `random` | — | 0.4900 | — | — |
| `taxonomy` | — | 0.5098 | +0.0198 | 31 % |
| `knn_gc` | GC fraction only | 0.5242 | +0.0342 | 54 % |
| **`centroid`** | **no pairing information at all** | **0.5315** | **+0.0415** | **65 %** |
| **`knn_congruence`** | **full sequence (the reported score)** | **0.5538** | **+0.0638** | **100 %** |
| `knn_kmer` | 3-mer composition | 0.5661 | +0.0761 | 119 % |
| `knn_length` | length only | 0.5768 | +0.0868 | 136 % |

In every `knn_*` score the RT side is the full sequence and the neighbourhood is formed by RT
distance; what changes down the column is only how the **candidate ncRNA** is represented
(`c06_retrieval.py:28–38`). The `centroid` score is minus the distance to the family's ncRNA
centroid and therefore, in the producing script's own words, *"carries NO pairing information at
all, so it measures how far 'pick the typical ncRNA' gets you. **If this scores well the task is not
about pairing.**"*

It scores 65 % of the margin the chapter reports as evidence that the associations are not
arbitrary. That is the producer's own stated decision criterion, and it is triggered. The chapter
must report it.

**Fix:** report the ladder, and restate the §2.2 conclusion as: a majority of the retrieval margin
is reproduced by scores carrying no pairing information or only coarse RNA features, so the margin
establishes non-arbitrariness of the *candidate population*, not partner-level information.

### F5 · [omission] Three cruder RNA representations match or beat the full-sequence score, not one

§2.2 reports `knn_length` 0.5768 as "exceeding the full-sequence score." Correct, and good that it
is there — but it is one of three. `knn_kmer` (0.5661) also exceeds it, and `knn_gc` — a **single
scalar, GC fraction** — reaches 54 % of the margin. The full-sequence co-evolution score ranks
**third of six** informative scores on this population. Reporting only length reads as one anomaly;
the ranking is the actual result.

### F6 · [omission] **Genus validation reverses the ranking — the co-evolution score's apparent superiority was substantially an artefact of invalid genus labels**

The same table carries the pre-validation (`as_shipped`) column. Comparing them is the strongest
methodological result available to this chapter and it appears nowhere:

| score | margin, as shipped (2,973 q) | rank | margin, validated (1,520 q) | rank |
|---|---:|---:|---:|---:|
| `knn_congruence` | **+0.1151** | **1** | **+0.0638** | **3** |
| `knn_kmer` | +0.0896 | 2 | +0.0761 | 2 |
| `knn_length` | +0.0638 | 3 | +0.0868 | **1** |
| `knn_gc` | +0.0554 | 4 | +0.0342 | 5 |
| `centroid` | +0.0350 | 5 | +0.0415 | 4 |
| `taxonomy` | +0.0152 | 6 | +0.0198 | 6 |

Removing queries whose "genus" was a placeholder or a higher-rank taxon (2,973 → 1,520 queries; 158
→ 109 genus blocks; the largest invalid block, `uncultured`, alone held 622) **cut the congruence
margin by 45 %** and demoted it from first to third, while the centroid share of it rose from 30 % to
65 %.

This is a finding about the method, and it is the retrospective justification for the entire
taxonomy-validation effort: without it, the chapter would have reported a clean +0.115 partner-
retrieval effect that does not survive label validation. It belongs in the text and arguably in the
figure.

### F7 · [omission] **The MI ladder's host-genus rung is the discriminating result and is not reported**

§5.3 reports only that the fraction of mean MI surviving preservation of 95 %-identical RT groups is
*"only about 0.03–0.11 %."* Verified correct (`O09_null_ladder.tsv`, `residual_fraction_mean`,
N2b: 0.0003–0.0011). But the ladder's informative rungs are:

| null scheme — what it preserves | mean residual fraction of MI | range across 5 groups |
|---|---:|---|
| `N1_global_one_block` — nothing | 0.774 | 0.680–0.840 |
| **`N2c_valid_genus_R2_plus_icnp` — host genus** | **0.442** | **0.355–0.640** |
| `N2a_rt_identity_080` — RT ≥ 80 % identity | 0.026 | 0.011–0.045 |
| `N2b_rt_identity_095` — RT ≥ 95 % identity | **0.0007** | 0.0003–0.0011 |

Preserving **host genus leaves 44 % of the mean MI standing**; preserving fine RT relatedness leaves
**0.07 %**. The chapter currently reports the second number and not the first, which makes the
section read as *"all apparent coupling is ancestry."* The data say something more specific and more
interesting: **the dependence is not explained by host taxonomy; it is explained by RT relatedness,
and it collapses monotonically as RT relatedness is preserved more finely.** That dissociation is
precisely the discrimination the chapter sets out to make, and it is the evidence that *excludes*
host ancestry as the carrier while leaving RT lineage and cassette history inseparable.

**Fix:** report all four informative rungs as a ladder. This strengthens §5 and strengthens the
discussion's claim about which explanations survive.

A second point from the same table, for accuracy rather than interpretation: of the 40 ladder rows,
2 are formally labelled `VACUOUS_null_permutation_space_is_one_point`, but **9 further rows carry
`VERDICT = informative_null` while having `p_mi_mean = 1.0` and a residual fraction of zero** —
3 in `N3a`, 5 in `N3b`, 1 in `N3c`. The window-based nulls `N3a`–`N3d` are degenerate almost
throughout (blocks ≈ rows: e.g. 1,520 blocks for 1,522 rows). The chapter already makes this point
qualitatively and correctly, and does *not* quote a count of informative nulls — so no correction is
needed. But any future figure or table must not present "38 informative nulls" as a result.

### F8 · [omission] **The partial correlations are the sharpest statement of §3's claim and carry no numbers**

§3.2 says only that conditioning on the neighbour *"removed much of the mean RT–RNA correlation."*
From `P09_triangulation_meta.tsv`, `stratum = in_operon`:

| quantity | value | 95 % interval |
|---|---:|---|
| mean r(RT, RNA) | 0.5965 | — |
| mean r(neighbour, RNA) | 0.7067 | — |
| **partial r(RT, RNA \| neighbour)** | **0.0993** | [0.0293, 0.1864] |
| **partial r(neighbour, RNA \| RT)** | **0.5206** | [0.4131, 0.6216] |

Conditioning on the neighbour removes **83 %** of the RT–RNA correlation. Conditioning on the RT
removes **26 %** of the neighbour–RNA correlation. The asymmetry is directional, both intervals
exclude zero, and it says in one line what the rest of the section says in paragraphs: whatever the
RT shares with the RNA is almost entirely contained in what the neighbour shares with it, but not
conversely.

The chapter's existing hedge — that phylogenetic autocorrelation inflates partial Mantel
significance and no single neighbour captures a cassette's full history — is correct and should
stay. It bounds the inference; it does not justify omitting the estimate.

### F9 · [omission] Out-of-operon neighbours show a significant sign *reversal*, not an absence

§3.3 says the out-of-operon group *"did not show the same pattern."* In `mixed_or_outside`
(4 groups, 3 families, 139 tips): Δr = +0.0584 [−0.0090, +0.1525] — so on correlations, yes, an
absence. But the **rank-based** estimate is Δρ = **+0.1553 [+0.0548, +0.3489]**, an interval
excluding zero *in the RT-favouring direction*. And both of the only two `RT_EXCEEDS_NEIGHBOUR`
verdicts in the entire analysis fall in this stratum (0 of 15 in-operon, 2 of 4 here).

Combined with the pre-stated gradient (slope of Δr on `frac_in_operon` = −0.2349
[−0.4657, −0.0899]), this is a sign reversal across the operon boundary, which is a much stronger
form of the chapter's argument than "did not show the same pattern." It is also the cleanest
available answer to the obvious objection that the neighbour wins for a generic reason: it does not
win when it is outside the cassette.

### F10 · [omission] Per-family heterogeneity in §2, including an informative outgroup failure

The +0.0935 pools seven families with margins from −0.159 to +0.194. Only **two of seven** have a
confidence interval excluding 0.5:

| family | n | AUC | its random control | margin | CI vs 0.5 |
|---|---:|---:|---:|---:|---|
| **OutgroupA** | 23 | 0.3913 | 0.5507 | **−0.1594** | spans |
| TypeIC1_IC2 | 80 | 0.5375 | 0.4794 | +0.0581 | spans |
| TypeIIIA3 | 13 | 0.6346 | 0.5577 | +0.0769 | spans |
| Ec107_like | 17 | 0.6225 | 0.5294 | +0.0931 | spans |
| **TypeIA_IIAI** | 84 | 0.7018 | 0.5631 | **+0.1387** | **excludes** |
| TypeIB1 | 15 | 0.6000 | 0.4500 | +0.1500 | spans |
| **TypeIB2** | 42 | 0.7226 | 0.5286 | **+0.1940** | **excludes** |

The single family that falls below its own random baseline is **OutgroupA — the non-retron outgroup
RNA model**. That is a result in the *supportive* direction: the control family behaves like a
control. Pooling discards it. Two sentences and a small table recover it, and the heterogeneity is
itself a finding (the pooled figure is carried by two retron families).

### F11 · [omission] The best DCA case is not a retron family

§5.5 reports *"the most favourable tested group required approximately 31.3 parameters per effective
sequence in a rank-four formulation."* Verified against `D4` §(low-rank K = 4). But
`MI_DCA_FAMILY_FEASIBILITY.tsv` shows the most favourable group on the parent parameterization is
**`OutgroupA`, with `is_outgroup_model = True`** (6,582 cross-block parameters per effective
sequence; the best retron family, TypeIC1_IC2, is 6,640). Further: of 21 families, **only 5 are
`MI_PILOT_ELIGIBLE`** and **all 21 are `DCA_NOT_JUSTIFIED`**.

Saying that the best available population for a site-coupling analysis is an outgroup, non-retron
RNA model materially strengthens the limitation the section is already drawing. It is one clause.

### F12 · [omission] A third, independent ancestry control exists and is uncited

`E08_mi_null_summary.tsv` is a separate familywise max-MI analysis over three families with
**tree-aware** nulls — clade-block and sister-swap permutations rather than identity blocking:

| null | TypeIC1_IC2 | TypeIA_IIAI | OutgroupA |
|---|---:|---:|---:|
| `N1_GLOBAL` | p = 0.000 | 0.000 | 0.009 |
| `N5_COMPOSITION` | 0.000 | 0.000 | 0.006 |
| **`N2_CLADE_BLOCK_le8`** | **0.562** | **0.961** | **0.208** |
| **`N3_SISTER_SWAP_le4`** | **0.920** | **0.998** | **0.187** |

Same conclusion as the identity-blocking ladder, reached by a method sharing none of its
assumptions. The chapter's §5 would be meaningfully stronger for one sentence noting that the result
replicates under a tree-based null, because the obvious criticism of identity blocking is that it is
an arbitrary similarity threshold.

### F13 · [omission] The reader is never told how large the candidate population is

§1.2 reports *"Twelve reported ncRNA sequences matched accepted candidate RNAs exactly; ten of these
also had the reported assayed RT sequence co-observed"* — with no denominator anywhere in the
chapter. §5.1 later gives 6,374 pairs and 226 RT clusters without saying what they are 6,374 *of*.

The live denominator is **43,255 exact (RT, ncRNA) combinations**, and it is not uniform: **9,306**
sit on outgroup models and **1,285** are anchored on an accessory phosphoribosyltransferase that is
not an RT. So the experimental anchor is 10 within 43,255 — **0.023 %** — and the stringent MI
population is 6,374 of 43,255 collapsing to 226 RT 30 %-identity clusters, a 28-fold redundancy.

Without these the reader cannot calibrate a single count in the chapter. One short paragraph in §1,
or a small population table, fixes it.

**Constraint:** the superseded `30,886` / `PAIR-ELIG-30924` population, and the `16,458` / `17,325`
RNA counts, are excluded from manuscript prose by `SUPERSEDED_CLAIMS_v2.md` §18 and may be cited
only to narrate correction history. Use 43,255.

### F14 · [addition] The embedding work bears directly on this chapter's central question and is absent

Treated in full in `EMBEDDING_RESOURCE_REVIEW.md`. The scientifically material points:

- Three representation-based analyses (`embed_g2_frozen_baseline`, `embed_g2c_atlas`,
  `embed_x2_rt_specificity_confirmation`) test *this chapter's §2 question* — does RT sequence
  information identify the co-observed ncRNA — using frozen ESM-C and RiNALMo representations, a
  conditional-likelihood endpoint, component-blocked cross-fitting, and connected components as the
  inference unit.
- They **converge with this chapter**: retrieval is far above chance and above length/GC/k-mer
  controls, but once candidates are matched on retron type the advantage over a trivial k-mer
  baseline is no longer distinguishable (+0.0298, [−0.0048, +0.0633] — a pre-stated stop rule,
  FAIL). Local cross-modal neighbourhoods are type-specific, not pair-specific: the observed partner
  is the nearest neighbour 0.56 % of the time with median rank 238 of 2,756, while 51.9 % of nearest
  neighbours share the query's retron type against 9.4 % prevalence — 5.3× enrichment.
- `embed_x2` **addresses a question this chapter declares unresolved.** §3.4 says the results "do
  not establish whether vertical inheritance, horizontal transfer or finer RT-lineage structure is
  primarily responsible." x2 compares conditioning on the **observed RT** against conditioning on
  its own **50 %-identity cluster representative** — a lineage control — and finds a small residual:
  R − G = −0.00551 [−0.00797, −0.00312] nats/nt, 55.3 % of 1,075 components. Most of the gain is at
  the homolog-lineage level (G − T = −0.019 of R − T = −0.025), but a lineage-controlled increment
  survives, and the chapter's sequence-distance methods were not able to detect one.
- It supplies the **independence quantification this chapter lacks**: 30,924 pairs correspond to
  1,075 connected components with **n_eff = 12.5**. The chapter asserts non-independence
  qualitatively ("these representatives and groups are not independent evolutionary events"); this
  is the number.

**Binding governance constraint.** The population behind all of this (`PAIR-ELIG`) is registered
**EXHAUSTED**, `reusable: NO - PERMANENTLY`: *"exploratory and descriptive work only, forever"*, and
*"any confirmatory pairing claim"* is prohibited. Therefore the chapter may report these as
descriptive, hypothesis-generating convergent evidence **with the exhaustion stated**, and may not
present any of it as confirmation. The pair count must not be quoted as a population size (F13);
report components.

### F15 · [omission] Permutation resolution floors and the co-change blind spot

Minor but cheap. MI permutations ran at R = 200 (p floor 0.005) and co-change at R = 50 (p floor
0.020) — so "no pair exceeded the reference" has a resolution limit worth one clause. And the
co-change analysis scores changes **on the RT tree**, so by construction *a coupling expressed as
RNA-side change on RT-invariant branches is invisible to it* (`D4` §limitations). That is sharper
and more useful than the chapter's current, correct but generic, hedge about Fitch not locating
substitutions on branches.

---

## 4 · Analyses that belong elsewhere

| content | current place | recommendation |
|---|---|---|
| Arrangement census, ten classes, two intervening-CDS conventions | proposed main figure M2 | **Cross-reference the database chapter.** `\cref{subsec:rt-rna-inventory}` already exists and that chapter owns gene-order description. This chapter should keep only the *homology* question (§4.1), which is genuinely its own. |
| Full attrition funnel (173 → 78 → 46 → 19/12/2) | §4.2 prose | Keep the 78/46 and the 19/12/2 alternative-blocking sentence, which is load-bearing. Put the full tree in supplementary. |
| 90-column presence/absence matrix, G2 non-detection grades | — | Supplementary. Already the chapter's intent. |
| Partial correlations | supplementary (S-M4b) | **Promote the two numbers into §3 text** (F8); keep the panel supplementary. |
| MI null ladder | supplementary (S-M7b) | Promote to a **main figure** (F7). It is the chapter's clearest discriminating result. |
| DCA feasibility | supplementary (S-M7) | Correct as supplementary. |
| Retrieval control ladder | main figure M3 | Keep as main, but **make the controls the subject** rather than the two margins (F4–F6). |

---

## 5 · Proposed figures — four, not six

The existing shortlist treats six main figures as a target. Three of the six are better served by a
cross-reference or a table, and one currently-supplementary panel deserves promotion. All four
proposed figures are renderable from tables already verified in this review; none requires new
computation.

### Figure 1 (replaces M3) — the retrieval control ladder
**Question:** how much of the partner-retrieval margin requires partner-level information?
**Encoding:** seven scores as a horizontal dot plot against a `random` reference line at 0.4900,
annotated with each score's ncRNA representation; a second panel showing the as-shipped → validated
shift for the same seven scores.
**Why main:** it carries F4, F5 and F6 at once, and it replaces a figure whose current purpose
(display two margins side by side) is better done by a sentence. This is the most informative single
graphic available to the chapter.
**Source:** `V61_c06_same_genus_validated.tsv`, `__POOLED__`.

### Figure 2 (M4, retained as central) — congruence against a linked-history comparator
**Question:** does the RT share more evolutionary information with the RNA than a neighbouring
protein does?
**Encoding:** panel (a) Δr with bootstrap intervals for the four strata, with the operon gradient
annotated; panel (b) the 15 per-group point estimates as a dot strip (14 negative, 1 positive);
panel (c) support verdicts as a separate stacked bar (0 RT / 9 neighbour / 6 indeterminate).
**Why main:** it is the chapter's central comparative result, and the point-estimate/support
distinction must be visually separate — the draft caption already insists on this, correctly.
**Source:** `P09_triangulation_meta.tsv`, `P08_triangulation.tsv`.

### Figure 3 (promoted from S-M7b) — the ancestry-preserving MI null ladder
**Question:** which evolutionary relationship accounts for apparent amino-acid–nucleotide coupling?
**Encoding:** residual fraction of mean MI (log axis) by null scheme for the five groups, ordered
global → host genus → RT 80 % → RT 95 %, with the degenerate window-based nulls drawn in a visually
separated, explicitly labelled band.
**Why main:** F7. The genus-versus-RT dissociation is the chapter's cleanest discrimination between
competing explanations, and it is currently invisible.
**Source:** `O09_null_ladder.tsv`.

### Table 1 (new, small) — per-family retrieval heterogeneity
Seven rows, carrying F10 including the outgroup failure. Replaces nothing; costs a quarter page.

### Retained from the current draft
The architecture examples table (`tab:taskc:architecture-examples`) is good as it stands: two
examples, recurrence counted in distinct windows, and an explicit statement that neither validates a
new retron type.

### Dropped
- **M1** (claim ladder to scale) — better as the population paragraph of F13 plus a three-row table.
- **M2** (arrangement census) — cross-reference the database chapter.
- **M5/M6** (conservation, attrition tree) — supplementary.

---

## 6 · Improved organization

**The current organization is sound and I do not recommend restructuring it.** The five-section
progression — molecular identity → whole-molecule retrieval → whole-molecule congruence → genomic
components → site-level coupling → discussion — is defensible, each transition is motivated in the
text, and the cost of reordering exceeds the gain. The chapter's problem is reporting completeness,
not sequence.

Two bounded structural changes are worth making:

1. **Give §2 a dedicated controls subsection.** The control results are currently distributed
   through two paragraphs of §2.2, which is why the centroid result could go missing. A subsection
   headed with the actual question — *what information does retrieval use?* (the existing §2.2
   heading, which is the right question) — should present the full ladder as its subject, then state
   the two margins as the two populations' headline values.
2. **Section 4 is the chapter's weakest value per page.** §4.1 and §4.2 together run ~195 lines for
   two architecture examples and a no-excess-detected result. Both conclusions are legitimately
   negative or descriptive, and the section correctly refuses to overclaim — but it should be
   tightened, with the attrition detail moved to supplementary (§4 above) and the database
   chapter's gene-order material cross-referenced rather than re-established.

---

## 7 · The most important unresolved questions

Ordered by how much they would change the chapter's conclusions.

1. **The RT-unit-weighted margin on the validated population has never been computed.** Both
   reported margins are query-weighted. Because RT 30 %-identity clusters carry ~28 pairs each, a
   unit-weighted margin could differ materially, and until it exists the decline from +0.1151 to
   +0.0638 must not be described as a change at a common counting unit. *(Bounded fix: a read-only
   re-aggregation of the existing per-query table `C06_per_query_auc.tsv` by cluster label. No new
   biology. Needs authorization.)*
2. **Whether any partner-level information survives the centroid control.** F4 shows 65 % of the
   margin is reproduced without pairing information. The remaining 35 % has never been isolated — a
   centroid-residualized retrieval score would answer it, from existing per-query data.
3. **The RNA-length / RT-length asymmetry** (`O-2`, already recorded `UNEXPLAINED`). F4–F6 make this
   more pressing: RNA length is the *best* representation on the validated population while RT
   length alone is near chance. A length-confounding mechanism is the leading explanation for the
   whole retrieval result and it is unresolved.
4. **Whether a prospective confirmatory pairing population can be declared.** `PAIR-ELIG` is
   permanently exhausted and `MISSING-PROSPECTIVE-PAIRING-POPULATION` is registered `ABSENT`,
   `count 0`. Nothing in the embedding layer can ever be upgraded from descriptive without one. This
   is the single largest structural limit on the thesis's pairing claims.
5. **Which RT regions carry informative variation.** The Ec86 region-Y observation shows the
   191-state core cannot test the one experimentally supported binding region. Extending the RT
   frame beyond the profile core is the highest-value molecular follow-up this chapter identifies.
6. **S-P9 remains unrenderable.** No RT tree file and no presence/absence matrix is in either
   handoff package; `G1_column_eligibility.tsv` is not a substitute.

---

## 8 · Verification record

Every claim below was re-derived in this review from the producing artefact, not from a summary.

| chapter claim | source | verdict |
|---|---|---|
| 12 RNA matches, 10 with co-observed RT | `MESTRE_EXPERIMENTAL_RECONCILIATION.tsv` via D8 v2 | consistent |
| 70 of 169 no CM call, 68 systems | R17 / S1 v2 | consistent |
| AUC 0.5538 vs 0.4900, ≈0.064, 1,520 queries | `V61_c06_same_genus_validated.tsv` | **exact** |
| length-only 0.5768 | same | **exact** |
| AUC 0.6173 vs 0.5238, 0.0935, 274 queries | `P10_ablation_grid.tsv`, query-weighted | **exact**; weighting misdescribed (F1) |
| neighbour retrieval −0.0817 (52 q) / −0.0121 (1,047 q) | `P10_ablation_contrasts.tsv` | consistent |
| 22 candidate groups, 19 met divergence criteria | `P08_triangulation.tsv`: 22 with `r_RT_RNA`, 3 `UNMEASURABLE_low_divergence` | **exact** |
| 15 groups, 792 representatives, 9 families | `P09`, `in_operon` | **exact** |
| 0.597 / 0.707, Δr −0.110 [−0.163, −0.066] | `P09`, `in_operon` | **exact** |
| 14 of 15 negative; 0 RT / 9 NB / 6 indeterminate | `P09`, `in_operon` | **exact** |
| one-per-family −0.093 [−0.128, −0.059], 9 groups, 579 | `P09` | values exact; population misstated (F2) |
| operon slope −0.235 [−0.466, −0.090] | `P09` | **exact** |
| 6,374 pairs, 226 RT 30 %-identity clusters | `D4` §3.2 redundancy ladder | **exact** |
| 191 RT profile match states | `D4` §frames; `a10_all_rts.pfam.sto` | **exact** |
| MI residual 0.03–0.11 % at RT 95 % | `O09_null_ladder.tsv` N2b | **exact**; ladder incomplete (F7) |
| 0 of 75 top-MI and 0 of 1,000 sampled pairs exceed null | `D4` | **exact** |
| 45 of 1,724 groups pass the gate; 31.3 params/Meff at K = 4 | `D4` §§128, 319 | **exact**; outgroup caveat missing (F11) |
| Ec86 region Y 255–320, 66 residues, outside the 191 states | `D4`; arithmetic | **exact** |
| 78 pairs, 46 informative, 40 identical (87.0 %), 6 of 46 vs 201 of 1,270 | G1 tables | arithmetic consistent |
| 19 / 12 / 2 alternative blockings | `G1_EFFECTIVE_INDEPENDENT_COMPARISONS.tsv` | consistent |

No contradiction between the chapter and any producing source was found.
