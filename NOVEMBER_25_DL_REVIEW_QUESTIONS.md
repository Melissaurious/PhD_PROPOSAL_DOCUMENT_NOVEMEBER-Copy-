# Deep-learning thesis chapter — author understanding, critical review and evidence requests

**Created:** 25 November 2026  
**Manuscript being reviewed:** [NOVEMBER_25_DL_PART.tex](NOVEMBER_25_DL_PART.tex)  
**Status:** Author-review draft; NOT an independent reproduction of numerical experiments.

## 1. Source and version decisions

| Source | Role in this review | Decision |
|---|---|---|
| **DL_CHAPTER_DRAFT.md**, uploaded 25 Nov (4,638 lines) | Broadest and most recently reconciled account of Study A and B, including corrections, estimator conventions, power/permutation checks, exposure and limitations | **Primary reporting basis**, but still explicitly a working draft; not an automatically verified authority for unpublished code or papers |
| **DL_STUDY_A_B.tex** (952 lines, GitHub) | Longer integrated Study A draft that includes Study B using `\input{STUDY_B}`; incorporates newer Study A interpretations | Retain as historical expanded draft; no deletion or overwrite |
| **DL_LATEST.tex** (506 lines, GitHub) | Earlier Study A-only thesis draft, including visible unresolved check boxes | Do not choose solely because the filename says 'LATEST'; preserve as history |
| **STUDY_B.tex** (183 lines, GitHub) | Readable first-generation concise Study B; contains retrieval table and held-out-family result | Reuse its useful structure, but supersede its omissions with newer Study B audit/corrections |
| **NOVEMBER_25_DL_PART.tex** (new, GitHub) | Consolidated, *deliberately shorter* chapter | **Working manuscript to review and understand, not a final sign-off** |

No old drafts were deleted or modified. The new file was originally empty and was filled rather than merged into an unknown manuscript. It uses the established Ruffolo bibliography key (`ruffolo2025design`), which is present in `References.bib`.

## 2. What deserves space in the main thesis?

The selection principle is **scientific purpose → analysis → what was observed → what it establishes → what it does not establish**. Main-text claims should be teachable in plain language and necessary for the chapter's argument.

| Material | Recommendation | Reason |
|---|---|---|
| Five distinct endpoints: genomic association, binding, productive RT-DNA, generic interaction, pair preference | **Essential, concise** | Prevents a score from being mislabelled as molecular function |
| Task/output overview and distinction between late fusion/cross-attention | **Essential, one table and short prose** | Explains why these particular methods were investigated |
| Six-by-six computational panel and missing off-diagonal functional labels | **Essential** | Governs interpretation of every Study A retrieval result |
| Additive row/column/pair decomposition | **Essential, one equation** | Answers whether the model scores the molecules or their particular combination |
| Exact additive retrieval reference; 720-assignment test | **Essential, short** | Gives a non-misleading comparator and documents how the genomic diagonal was assessed |
| Full 18-reading numeric inventory, Beta reference, all rank reversals, all per-view power floors | **Supplement / omit for now** | Audit detail is reproducible but not required to communicate the central result |
| Output-scale dependence and calibrated lncrnaPI W3 result | **Essential** | Without the scale and across-view selection correction the apparent positive would be overstated |
| Internal partner-swap, checkpoint instability and padding | **Include at high level** | Shows limitations are not solely retrieval-score phenomena; details can be supplementary |
| Conditional NLL and distinct RT-choice/RNA-choice directions | **Essential** | Explains what Study B actually scores and why the two retrieval numbers differ |
| Study B within-family versus cross-family 2AFC | **Essential, one small table** | The family-level shortcut is the central alternative explanation |
| Study B leave-one-family-out versus matched controls | **Essential** | Tests whether the genomic preference transfers to unseen families |
| Leakage / panel exposure / CM-span RNA boundary | **Essential caveats** | Define how independent the evidence is and what the model saw |
| Auxiliary structural task / contrastive training / historical implementation debugging | **Supplement or revisit** | They do not currently provide a robust retron specificity result; exploratory readouts were not on the informative within-family stratum |
| Detailed 86-run inventory, model-specific package fixes and full tensor audit | **Reproducibility appendix** | Valuable provenance but too technical for the main biological story |
| Functional activity-matrix and specific/orthogonal design priorities | **Essential future direction** | Connects both studies to the actual PhD objective |

**Recommended manuscript length/weight:** The existing new chapter is already considerably shorter than the expanded Study A draft. Before adding more, review it orally section by section. Prefer replacing difficult prose with an explanation, not adding the full report's implementation detail.

## 3. Questions for the computational sessions — prioritized

Each question has an explicit purpose. The sessions should return **a source path, executable evidence or saved receipt, the answer, and a one-sentence interpretation**. No new computation is authorised by this log; requests for reruns or new training are proposals.

### P0 — Claim-changing or high-risk checks

- [ ] **Q01 — Are the 30 YARA off-diagonal combinations truly unassayed for productive RT-DNA synthesis?** Distinguish earlier in-vitro images, genomic cognate annotation, cellular reporter readouts and any measured RT-DNA. Confirm exactly which of the 36 cells are supported by which endpoint, and reconcile the six-panel text with the existing YARA chapter. **Why:** It determines whether Study A's labels are genomic only.
- [ ] **Q02 — Reconfirm the study/population counts.** Seven scalar-producing methods, two positional-only executed methods, 13 ranking-equivalent views, 18 native readings, and 22 candidate workflows are different units. Check that the 14-of-18 main-effect claim is on the same declared native-reading convention. **Why:** Prevents an artificial model-count comparison.
- [ ] **Q03 — Reproduce the Study A selection-corrected positive.** From the **stored full-precision matrices**, confirm lncrnaPI W3 assignment rank 8 (probability) and 29 (raw score); 96/720 simultaneous relabellings at rank 8 or better across 13 primary views; 117/720 across 18 native readings; exact null exchangeability assumption. Required receipt: `scientific_review/receipts/sr12_joint_relabelling_test.tsv` and script. **Why:** This is the principal safeguard against claiming W3 is a validated predictor. Rank/720 is NOT itself a p-value.
- [ ] **Q04 — Verify which Study A scores are comparable and which are not.** Give for every main-text method its published task, training supervision/negative construction, native units, checkpoint or retraining provenance, and favourability direction (including ProRB's energy sign). Flag any claims based only on code versus verified publications. **Why:** Avoids treating generic interaction probabilities, affinities and contacts as one endpoint.
- [ ] **Q05 — Study B split and exact leakage.** Reconfirm 12,720 records, 3,521 groups, the 10,180/1,272/1,268 split, 16 exact training-test duplicated test rows (1.26%) and 32 byte-identical pairs spanning splits. Produce a sensitivity comparison with the 16 rows removed **only if already available**; otherwise mark it as not run and ask before new execution. **Why:** A group-disjoint split is not the same as a sequence-disjoint split.
- [ ] **Q06 — Verify the primary 400-by-400 retrieval calculation.** Check RT-choice = fixed RNA/choose RT, RNA-choice = fixed RT/choose RNA, the 139,172 different-family and 20,336 same-family cells, per-seed-then-average estimator, exclusion of 92 byte-identical alternative RNA cells, 0.8081 ± 0.0139 and 0.6035 ± 0.0067. Confirm that seed SD is not biological uncertainty. **Why:** Earlier figures reportedly reversed the two directional labels and mixed mean-matrix/per-seed estimators.
- [ ] **Q07 — Validate the four held-out-family contrasts.** Check TypeIB1, TypeIIIA3, TypeIV and TypeXIII_Mx65, each on the SAME held-out evaluation loci as its matched control; confirm 0.5020–0.6474 versus 0.6115–0.7419. Note that split-file content was audited but its generator is absent. Do not subtract pooled 0.8081 from these different-population results. **Why:** This is the most important Study B generalization limitation.
- [ ] **Q08 — Study B training exposure of the six-panel systems.** Verify exact/near-duplicate calls for Ebu1, Tsp1, Kva2 and Eas1, with Ebu1 the exact cognate training row; specify the full provenance and the k-mer-vs-alignment distinction. Confirm Kva1/Cxx1 not called 'independent novel systems' merely because k-mer similarity is low. **Why:** Prevents presenting the panel as a held-out prospective evaluation.
- [ ] **Q09 — Confirm the published Ruffolo implementation identity.** Separate *the authors' published gRNA model* from the project's name 'OpenCRISPR'; verify the source checkpoint, encoder, tokenizer, causal mask, cross-attention, teacher-forced per-token NLL, sentinels and 705,930 trainable parameters. Mark what is verified in publication, preprint only, and source code. **Why:** A correct mechanistic description is prerequisite to interpreting protein conditioning.
- [ ] **Q10 — Experimental literature and citations.** Read the published Buffington 2025 assay and Figure 1H directly before importing its claims, confirm the endpoint and whether Cxx1 and Cko1 refer to the same or distinct systems. Check primary-paper objectives and the BibTeX keys for Study A methods. The current thesis should not silently inherit second-model literature summaries. **Why:** Incorrect endpoint or identifier matching could change biological interpretation.

### P1 — Most informative follow-up analyses, not yet authorised

- [ ] **Q11 — Does Study B's within-family signal survive two-way score residualisation?** Apply an additive RT/RNA decomposition to saved 400 × 400 matrices and report fixed-RNA/fixed-RT rank results on residuals, per seed. No inference rerun is required if matrices are intact. A surviving residual would show a pair-specific *score pattern*, NOT molecular recognition (matched length/composition/phylogeny may survive). Source proposal: uploaded draft §8, question 2.
- [ ] **Q12 — Is Study B within-family correspondence mostly phylogenetic co-inheritance?** Stratify saved retrieval results by independently computed RT homology/phylogenetic distance, carefully controlling RNA relatedness and groups. New alignments need explicit approval. The decisive future experiment is a measured within-family swap matrix. Source proposal: uploaded draft §8, question 3.
- [ ] **Q13 — Were the exploratory auxiliary-structure and contrastive results measured on the wrong difficulty stratum?** Existing checkpoints should be evaluated separately within families, rather than only in a ~87% cross-family sample. Predeclare outcomes that would discriminate failure of the readout from failure of the intervention. Current evidence does NOT establish that RNA structure is unimportant. Source proposal: uploaded draft §8, question 1.
- [ ] **Q14 — Is RPIPred W2's large pair residual robust or an implementation effect?** Distinguish scale/link-function effects, lack of replica noise floor, and attention padding. Test position-specific or masked variants only after deciding whether they are worth main-thesis space. A large pair share is not a contact map or molecular recognition. Source proposal: uploaded draft §8, question 6.
- [ ] **Q15 — What is a fair direct comparison between Studies A and B?** This requires the *same retron corpus, grouped splits, evaluation candidates, direction, controls and family strata* for a retrained published-representation baseline versus the conditional model. Scores from the current studies are not commensurable. Source proposal: uploaded draft §8, question 4.

### P2 — Editorial and optional reproducibility questions

- [ ] **Q16 — What are the actual figure files and their approved captions?** Resolve registered CH2 and C3/C4/C5 source paths, approved plotting data, file hashes, and caption assertions before any `\includegraphics` commands are added.
- [ ] **Q17 — Are RNA CM alignment spans sufficient for the biological question?** The current model trains on selected spans, not necessarily full retron ncRNAs with msr/msd flanks. Decide whether a boundary audit belongs to Task B and native-correspondence work before proposing a redesign.
- [ ] **Q18 — What is genuinely demonstrated about generation?** We demonstrated conditional likelihood training and retrieval; generation and functional validation of newly designed retron RT--ncRNA pairs are not reported. Identify any genuine saved generated-sequence results separately and confirm whether they were assayed.
- [ ] **Q19 — Can the Study B split design be regenerated?** The source report says 11 LOFO/random/row-matched split files lack a generator, and parts of the 86-run campaign are outside version control. Request the minimal scripts/environment manifest required for reproducibility, without rewriting historical outputs.
- [ ] **Q20 — What is the true effective independent unit?** Distinguish genomic record, locus, union-find group, retron family and 400-by-400 comparison cell. Do not present 159,508 dependent comparisons as 159,508 independent biological observations.

## 4. Figure and table requests, in priority order

**Main-text figures (prefer two or three carefully selected plates, not the entire inventory):**

1. **Study A: What does a scored 6×6 matrix tell us?** Show a small set of representative RT×RNA heatmaps or ranking profiles, marking the six genomic cells distinctly and leaving 30 cells as *functional status unknown*. Add a simple main-effect/pair-residual or consistent-ranking panel if legible. Adapt `CH2_rank_level_pair_dependence` / `CH2_retrieval_vs_additive_baseline`; do not imply cross-method probability comparability. Captions must say: model variant, output scale, RT/RNA axes, full-precision analysis, and the absence of functional off-diagonal labels.
2. **Study B: Conditional genomic retrieval.** Plot different-family and same-family 2AFC in **both explicitly named directions**, with the five seed results or seed range. Use corrected Figure C3 and any necessary C5 direction-label reconciliation. Make the in-family result readable, not visually buried under the cross-family near-ceiling performance. Note group/locus as independent unit; not matrix cells.
3. **Study B: Unseen-family limitation.** Four paired LOFO-versus-matched-control comparisons, plotted on the same family-specific evaluation loci, with seed ticks and a concise caption stating split generator is absent. Source Figure C4 panels a/b. Do not plot a direct numerical gap from the pooled 0.8081 reference.

**Optional or supplementary only:**

- Study A architecture-to-output partner-swap plate (`CH2_architecture_to_output`); the existing full plate is oversized and must be simplified or landscape, and must distinguish exact versus floating-point near-invariance.
- Variance-component and sigmoid/link-manufactured-residual plates (`CH2_variance_components`, `CH2_scale_sensitivity_of_the_pair_term`), only if regenerated with the missing arms and reverse-direction checks, or explicitly narrowed to their supported cases.
- Correctly screened five-seed retrieval values by family; all 18 Study A native readings; Study B 86-run provenance tables; the six-row YARA training-exposure table (Table D8).
- Existing YARA experimental image should remain with the panel introduction/experimental section. Do not duplicate it in this DL chapter unless a specific conceptual connection is made.

**Tables already inserted:** a nine-method task/output overview and a 2×2 Study B retrieval table. No additional main-text table is required merely to inventory every model or run.

**Deliverable request to the computational figure sessions:** provide each plate in vector PDF and high-resolution PNG, an exact data-source path, generating script/commit, caption with denominator and estimator, and any known incomplete or superseded panels. Do not invent filenames or regenerate the figures without agreeing on the exact specification.

## 5. Questions for the author's personal understanding

These are good topics to explain together before adding more technical content:

1. **What does a model output represent?** Can I explain the difference between a probability of a training-defined interaction label, a binding-energy estimate and a protein-conditioned RNA likelihood?
2. **What is a main effect?** If one RNA gets high scores with every RT, what have we learned? What does a nonzero pair residual add, and what can it *not* prove?
3. **Why is 'one out of six' an exact reference?** Can I show why a single universal ranking across all RT rows produces Recall@1 = 1/6 automatically?
4. **What does ranking 8 out of 720 mean?** Can I explain why it is not a p-value, why it changes with score scale, and why the calibrated 0.1333 matters?
5. **Why is RT-choice ≠ RNA-choice in Study B?** Which molecule is fixed, which is selected, and why does conditional likelihood not automatically provide a calibrated specificity probability?
6. **Why is 0.8081 more informative than 0.9839?** What does a retron family label explain, and what can shared ancestry still explain within a family?
7. **Why is 'held-out locus' weaker than 'unseen family'?** What does the grouping guarantee, and what does the exact-duplicate leakage mean?
8. **What evidence would justify saying an RT--ncRNA pair is selective or orthogonal?** What molecular/RT-DNA functional measurements, cross-pair tests and replicates would be necessary?

## 6. May I remove what I do not understand?

**Yes, for optional analysis and implementation detail.** A thesis should not be a transcription of every computational experiment. Remove, shorten or move an analysis to supplementary material if it does not answer the chapter's central scientific question, if its interpretation is insecure, or if it adds technical complexity without changing a conclusion.

**But do not remove a qualification simply because it makes a result less exciting.** The 30 unmeasured off-diagonals, the 8-versus-29 score scale, the best-of-13 relabelling correction, the 16 leaked test rows, the within-family direction asymmetry, and the unseen-family drop are needed to prevent incorrect conclusions. If the explanation is hard, simplify the claim and its justification together; do not preserve the large claim while deleting the control.

For each paragraph, ask: **What question was this analysis built to answer? What are its inputs? What did the observed number actually measure? What alternative explanation remains? What would change the conclusion?** If you cannot answer after checking the source, mark the paragraph **pending**, not **established**, until we resolve it.

## 7. Recommended next manuscript review

Review the new LaTeX chapter in this order: (1) Rationale and five endpoints; (2) Study A's additive description and what its retrieval can/cannot mean; (3) the one paragraph on the corrected W3 signal; (4) the meaning and direction of Study B's NLL and 2AFC; (5) the unseen-family and leakage limitations; (6) measured functional endpoints for the future programme.

At each step, record unclear sentences here under a new **Author questions** heading, with exact section label and source request. The working chapter can then be tightened rather than expanded indiscriminately.

---
**Scientific status note:** This document reviews the supplied draft and GitHub files. It does not certify the original analysis scripts, numerical receipts, published paper content or figure assets; those specific checks are listed above.
