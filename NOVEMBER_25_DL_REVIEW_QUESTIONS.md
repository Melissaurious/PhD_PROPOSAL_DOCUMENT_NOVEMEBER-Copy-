# Deep-learning thesis chapter — author understanding, critical review and evidence requests

**Created:** 25 November 2026  
**Manuscript being reviewed:** [NOVEMBER_25_DL_PART.tex](NOVEMBER_25_DL_PART.tex)  
**Status:** Expanded technical author-review draft (25 November 2026); NOT an independent reproduction of numerical experiments. The previous concise version is archived as NOVEMBER_25_DL_PART_SHORT_2026-11-25.tex.

## 1. Source and version decisions

| Source | Role in this review | Decision |
|---|---|---|
| **DL_CHAPTER_DRAFT.md**, uploaded 25 Nov (4,638 lines) | Broadest and most recently reconciled account of published-predictor evaluation and B, including corrections, estimator conventions, power/permutation checks, exposure and limitations | **Primary reporting basis**, but still explicitly a working draft; not an automatically verified authority for unpublished code or papers |
| **DL_STUDY_A_B.tex** (952 lines, GitHub) | Longer integrated published-predictor evaluation draft that includes conditional retron modelling using `\input{STUDY_B}`; incorporates newer published-predictor evaluation interpretations | Retain as historical expanded draft; no deletion or overwrite |
| **DL_LATEST.tex** (506 lines, GitHub) | Earlier published-predictor evaluation-only thesis draft, including visible unresolved check boxes | Do not choose solely because the filename says 'LATEST'; preserve as history |
| **STUDY_B.tex** (183 lines, GitHub) | Readable first-generation concise conditional retron modelling; contains retrieval table and held-out-family result | Reuse its useful structure, but supersede its omissions with newer conditional retron modelling audit/corrections |
| **NOVEMBER_25_DL_PART.tex** (current, GitHub) | Expanded manuscript restored from the detailed prior LaTeX and reconciled against the uploaded report | **Working author-review manuscript; original concise version archived** |

No old drafts were deleted or modified. The new file was originally empty and was filled rather than merged into an unknown manuscript. It uses the established Ruffolo bibliography key (`ruffolo2025design`), which is present in `References.bib`.

## 2. What deserves space in the main thesis?

The selection principle is **scientific purpose → analysis → what was observed → what it establishes → what it does not establish**. Main-text claims should be teachable in plain language and necessary for the chapter's argument.

| Material | Recommendation | Reason |
|---|---|---|
| Five distinct endpoints: genomic association, binding, productive RT-DNA, generic interaction, pair preference | **Essential, concise** | Prevents a score from being mislabelled as molecular function |
| Task/output overview and distinction between late fusion/cross-attention | **Essential, one table and short prose** | Explains why these particular methods were investigated |
| Six-by-six computational panel and missing off-diagonal functional labels | **Essential** | Governs interpretation of every published-predictor evaluation retrieval result |
| Additive row/column/pair decomposition | **Essential, one equation** | Answers whether the model scores the molecules or their particular combination |
| Exact additive retrieval reference; 720-assignment test | **Essential, short** | Gives a non-misleading comparator and documents how the genomic diagonal was assessed |
| Full 18-reading numeric inventory, Beta reference, all rank reversals, all per-view power floors | **Supplement / omit for now** | Audit detail is reproducible but not required to communicate the central result |
| Output-scale dependence and calibrated lncrnaPI W3 result | **Essential** | Without the scale and across-view selection correction the apparent positive would be overstated |
| Internal partner-swap, checkpoint instability and padding | **Include at high level** | Shows limitations are not solely retrieval-score phenomena; details can be supplementary |
| Conditional NLL and distinct RT-choice/RNA-choice directions | **Essential** | Explains what conditional retron modelling actually scores and why the two retrieval numbers differ |
| conditional retron modelling within-family versus cross-family 2AFC | **Essential, one small table** | The family-level shortcut is the central alternative explanation |
| conditional retron modelling leave-one-family-out versus matched controls | **Essential** | Tests whether the genomic preference transfers to unseen families |
| Leakage / panel exposure / CM-span RNA boundary | **Essential caveats** | Define how independent the evidence is and what the model saw |
| Auxiliary structural task / contrastive training / historical implementation debugging | **Supplement or revisit** | They do not currently provide a robust retron specificity result; exploratory readouts were not on the informative within-family stratum |
| Detailed 86-run inventory, model-specific package fixes and full tensor audit | **Reproducibility appendix** | Valuable provenance but too technical for the main biological story |
| Functional activity-matrix and specific/orthogonal design priorities | **Essential future direction** | Connects both studies to the actual PhD objective |

**Updated decision (25 November):** Author prefers a detailed technical draft first, to annotate and refine subsequently. The former instruction to keep the working manuscript especially short is superseded; a shorter submission version can be made once the scientific meanings and support are understood.

## 3. Questions for the computational sessions — prioritized

Each question has an explicit purpose. The sessions should return **a source path, executable evidence or saved receipt, the answer, and a one-sentence interpretation**. No new computation is authorised by this log; requests for reruns or new training are proposals.

### P0 — Claim-changing or high-risk checks

- [ ] **Q01 — Are the 30 experimental-panel off-diagonal combinations truly unassayed for productive RT-DNA synthesis?** Distinguish earlier in-vitro images, genomic cognate annotation, cellular reporter readouts and any measured RT-DNA. Confirm exactly which of the 36 cells are supported by which endpoint, and reconcile the six-panel text with the existing experimental-panel characterization. **Why:** It determines whether published-predictor evaluation's labels are genomic only.
- [ ] **Q02 — Reconfirm the study/population counts.** Seven scalar-producing methods, two positional-only executed methods, 13 ranking-equivalent views, 18 native readings, and 22 candidate workflows are different units. Check that the 14-of-18 main-effect claim is on the same declared native-reading convention. **Why:** Prevents an artificial model-count comparison.
- [ ] **Q03 — Reproduce the published-predictor evaluation selection-corrected positive.** From the **stored full-precision matrices**, confirm lncrnaPI W3 assignment rank 8 (probability) and 29 (raw score); 96/720 simultaneous relabellings at rank 8 or better across 13 primary views; 117/720 across 18 native readings; exact null exchangeability assumption. Required receipt: `scientific_review/receipts/sr12_joint_relabelling_test.tsv` and script. **Why:** This is the principal safeguard against claiming W3 is a validated predictor. Rank/720 is NOT itself a p-value.
- [ ] **Q04 — Verify which published-predictor evaluation scores are comparable and which are not.** Give for every main-text method its published task, training supervision/negative construction, native units, checkpoint or retraining provenance, and favourability direction (including ProRB's energy sign). Flag any claims based only on code versus verified publications. **Why:** Avoids treating generic interaction probabilities, affinities and contacts as one endpoint.
- [ ] **Q05 — conditional retron modelling split and exact leakage.** Reconfirm 12,720 records, 3,521 groups, the 10,180/1,272/1,268 split, 16 exact training-test duplicated test rows (1.26%) and 32 byte-identical pairs spanning splits. Produce a sensitivity comparison with the 16 rows removed **only if already available**; otherwise mark it as not run and ask before new execution. **Why:** A group-disjoint split is not the same as a sequence-disjoint split.
- [ ] **Q06 — Verify the primary 400-by-400 retrieval calculation.** Check RT-choice = fixed RNA/choose RT, RNA-choice = fixed RT/choose RNA, the 139,172 different-family and 20,336 same-family cells, per-seed-then-average estimator, exclusion of 92 byte-identical alternative RNA cells, 0.8081 ± 0.0139 and 0.6035 ± 0.0067. Confirm that seed SD is not biological uncertainty. **Why:** Earlier figures reportedly reversed the two directional labels and mixed mean-matrix/per-seed estimators.
- [ ] **Q07 — Validate the four held-out-family contrasts.** Check TypeIB1, TypeIIIA3, TypeIV and TypeXIII_Mx65, each on the SAME held-out evaluation loci as its matched control; confirm 0.5020–0.6474 versus 0.6115–0.7419. Note that split-file content was audited but its generator is absent. Do not subtract pooled 0.8081 from these different-population results. **Why:** This is the most important conditional retron modelling generalization limitation.
- [ ] **Q08 — conditional retron modelling training exposure of the six-panel systems.** Verify exact/near-duplicate calls for Ebu1, Tsp1, Kva2 and Eas1, with Ebu1 the exact cognate training row; specify the full provenance and the k-mer-vs-alignment distinction. Confirm Kva1/Cxx1 not called 'independent novel systems' merely because k-mer similarity is low. **Why:** Prevents presenting the panel as a held-out prospective evaluation.
- [ ] **Q09 — Confirm the published Ruffolo implementation identity.** Separate *the authors' published gRNA model* from the project's name 'OpenCRISPR'; verify the source checkpoint, encoder, tokenizer, causal mask, cross-attention, teacher-forced per-token NLL, sentinels and 705,930 trainable parameters. Mark what is verified in publication, preprint only, and source code. **Why:** A correct mechanistic description is prerequisite to interpreting protein conditioning.
- [ ] **Q10 — Experimental literature and citations.** Read the published Buffington 2025 assay and Figure 1H directly before importing its claims, confirm the endpoint and whether Cxx1 and Cko1 refer to the same or distinct systems. Check primary-paper objectives and the BibTeX keys for published-predictor evaluation methods. The current thesis should not silently inherit second-model literature summaries. **Why:** Incorrect endpoint or identifier matching could change biological interpretation.

### P1 — Most informative follow-up analyses, not yet authorised

- [ ] **Q11 — Does conditional retron modelling's within-family signal survive two-way score residualisation?** Apply an additive RT/RNA decomposition to saved 400 × 400 matrices and report fixed-RNA/fixed-RT rank results on residuals, per seed. No inference rerun is required if matrices are intact. A surviving residual would show a pair-specific *score pattern*, NOT molecular recognition (matched length/composition/phylogeny may survive). Source proposal: uploaded draft §8, question 2.
- [ ] **Q12 — Is conditional retron modelling within-family correspondence mostly phylogenetic co-inheritance?** Stratify saved retrieval results by independently computed RT homology/phylogenetic distance, carefully controlling RNA relatedness and groups. New alignments need explicit approval. The decisive future experiment is a measured within-family swap matrix. Source proposal: uploaded draft §8, question 3.
- [ ] **Q13 — Were the exploratory auxiliary-structure and contrastive results measured on the wrong difficulty stratum?** Existing checkpoints should be evaluated separately within families, rather than only in a ~87% cross-family sample. Predeclare outcomes that would discriminate failure of the readout from failure of the intervention. Current evidence does NOT establish that RNA structure is unimportant. Source proposal: uploaded draft §8, question 1.
- [ ] **Q14 — Is RPIPred W2's large pair residual robust or an implementation effect?** Distinguish scale/link-function effects, lack of replica noise floor, and attention padding. Test position-specific or masked variants only after deciding whether they are worth main-thesis space. A large pair share is not a contact map or molecular recognition. Source proposal: uploaded draft §8, question 6.
- [ ] **Q15 — What is a fair direct comparison between Studies A and B?** This requires the *same retron corpus, grouped splits, evaluation candidates, direction, controls and family strata* for a retrained published-representation baseline versus the conditional model. Scores from the current studies are not commensurable. Source proposal: uploaded draft §8, question 4.

### P2 — Editorial and optional reproducibility questions

- [ ] **Q16 — What are the actual figure files and their approved captions?** Resolve registered CH2 and C3/C4/C5 source paths, approved plotting data, file hashes, and caption assertions before any `\includegraphics` commands are added.
- [ ] **Q17 — Are RNA CM alignment spans sufficient for the biological question?** The current model trains on selected spans, not necessarily full retron ncRNAs with msr/msd flanks. Decide whether a boundary audit belongs to Task B and native-correspondence work before proposing a redesign.
- [ ] **Q18 — What is genuinely demonstrated about generation?** We demonstrated conditional likelihood training and retrieval; generation and functional validation of newly designed retron RT--ncRNA pairs are not reported. Identify any genuine saved generated-sequence results separately and confirm whether they were assayed.
- [ ] **Q19 — Can the conditional retron modelling split design be regenerated?** The source report says 11 LOFO/random/row-matched split files lack a generator, and parts of the 86-run campaign are outside version control. Request the minimal scripts/environment manifest required for reproducibility, without rewriting historical outputs.
- [ ] **Q20 — What is the true effective independent unit?** Distinguish genomic record, locus, union-find group, retron family and 400-by-400 comparison cell. Do not present 159,508 dependent comparisons as 159,508 independent biological observations.

## 4. Figure and table requests, in priority order

**Main-text figures (prefer two or three carefully selected plates, not the entire inventory):**

1. **published-predictor evaluation: What does a scored 6×6 matrix tell us?** Show a small set of representative RT×RNA heatmaps or ranking profiles, marking the six genomic cells distinctly and leaving 30 cells as *functional status unknown*. Add a simple main-effect/pair-residual or consistent-ranking panel if legible. Adapt `CH2_rank_level_pair_dependence` / `CH2_retrieval_vs_additive_baseline`; do not imply cross-method probability comparability. Captions must say: model variant, output scale, RT/RNA axes, full-precision analysis, and the absence of functional off-diagonal labels.
2. **conditional retron modelling: Conditional genomic retrieval.** Plot different-family and same-family 2AFC in **both explicitly named directions**, with the five seed results or seed range. Use corrected Figure C3 and any necessary C5 direction-label reconciliation. Make the in-family result readable, not visually buried under the cross-family near-ceiling performance. Note group/locus as independent unit; not matrix cells.
3. **conditional retron modelling: Unseen-family limitation.** Four paired LOFO-versus-matched-control comparisons, plotted on the same family-specific evaluation loci, with seed ticks and a concise caption stating split generator is absent. Source Figure C4 panels a/b. Do not plot a direct numerical gap from the pooled 0.8081 reference.

**Optional or supplementary only:**

- published-predictor evaluation architecture-to-output partner-swap plate (`CH2_architecture_to_output`); the existing full plate is oversized and must be simplified or landscape, and must distinguish exact versus floating-point near-invariance.
- Variance-component and sigmoid/link-manufactured-residual plates (`CH2_variance_components`, `CH2_scale_sensitivity_of_the_pair_term`), only if regenerated with the missing arms and reverse-direction checks, or explicitly narrowed to their supported cases.
- Correctly screened five-seed retrieval values by family; all 18 published-predictor evaluation native readings; conditional retron modelling 86-run provenance tables; the six-row experimental-panel training-exposure table (Table D8).
- Existing experimental-panel assay image should remain with the panel introduction/experimental section. Do not duplicate it in this DL chapter unless a specific conceptual connection is made.

**Tables in the original concise draft:** one methods table and one 2×2 conditional retrieval table. **The current expanded technical draft contains seven LaTeX tables**, including the full method representations, objectives, component results, stability/calibration details, conditional retrieval and per-family exclusion results. Keep the full methods table; decide which remaining tables belong in the main text only after author review.

**Deliverable request to the computational figure sessions:** provide each plate in vector PDF and high-resolution PNG, an exact data-source path, generating script/commit, caption with denominator and estimator, and any known incomplete or superseded panels. Do not invent filenames or regenerate the figures without agreeing on the exact specification.

## 5. Questions for the author's personal understanding

These are good topics to explain together before adding more technical content:

1. **What does a model output represent?** Can I explain the difference between a probability of a training-defined interaction label, a binding-energy estimate and a protein-conditioned RNA likelihood?
2. **What is a main effect?** If one RNA gets high scores with every RT, what have we learned? What does a nonzero pair residual add, and what can it *not* prove?
3. **Why is 'one out of six' an exact reference?** Can I show why a single universal ranking across all RT rows produces Recall@1 = 1/6 automatically?
4. **What does ranking 8 out of 720 mean?** Can I explain why it is not a p-value, why it changes with score scale, and why the calibrated 0.1333 matters?
5. **Why is RT-choice ≠ RNA-choice in conditional retron modelling?** Which molecule is fixed, which is selected, and why does conditional likelihood not automatically provide a calibrated specificity probability?
6. **Why is 0.8081 more informative than 0.9839?** What does a retron family label explain, and what can shared ancestry still explain within a family?
7. **Why is 'held-out locus' weaker than 'unseen family'?** What does the grouping guarantee, and what does the exact-duplicate leakage mean?
8. **What evidence would justify saying an RT--ncRNA pair is selective or orthogonal?** What molecular/RT-DNA functional measurements, cross-pair tests and replicates would be necessary?

## 6. May I remove what I do not understand?

**Yes, for optional analysis and implementation detail.** A thesis should not be a transcription of every computational experiment. Remove, shorten or move an analysis to supplementary material if it does not answer the chapter's central scientific question, if its interpretation is insecure, or if it adds technical complexity without changing a conclusion.

**But do not remove a qualification simply because it makes a result less exciting.** The 30 unmeasured off-diagonals, the 8-versus-29 score scale, the best-of-13 relabelling correction, the 16 leaked test rows, the within-family direction asymmetry, and the unseen-family drop are needed to prevent incorrect conclusions. If the explanation is hard, simplify the claim and its justification together; do not preserve the large claim while deleting the control.

For each paragraph, ask: **What question was this analysis built to answer? What are its inputs? What did the observed number actually measure? What alternative explanation remains? What would change the conclusion?** If you cannot answer after checking the source, mark the paragraph **pending**, not **established**, until we resolve it.

## 7. Recommended next manuscript review

Review the new LaTeX chapter in this order: (1) Rationale and five endpoints; (2) published-predictor evaluation's additive description and what its retrieval can/cannot mean; (3) the one paragraph on the corrected W3 signal; (4) the meaning and direction of conditional retron modelling's NLL and 2AFC; (5) the unseen-family and leakage limitations; (6) measured functional endpoints for the future programme.

At each step, record unclear sentences here under a new **Author questions** heading, with exact section label and source request. The working chapter can then be tightened rather than expanded indiscriminately.

---
**Scientific status note:** This document reviews the supplied draft and GitHub files. It does not certify the original analysis scripts, numerical receipts, published paper content or figure assets; those specific checks are listed above.


## 8. Bibliography audit: references to locate, verify and insert

**Purpose.** This is a *search and validation list*, not an automatically approved bibliography. Before inserting a citation in the thesis, the responsible session should open the original publication, verify that it actually supports the specific sentence, check whether the manuscript refers to the published model or to later/different released code, and create a uniquely keyed BibTeX entry with DOI/URL, authors, title, journal/preprint status, year and date accessed where relevant.

**Direct inspection of the repository's `References.bib` on 25 November 2026:** `ruffolo2025design`, `buffington2025`, `buffington2024` and `khan2025` already appear. `ParkMarcotte2012` and `Bernett2024`, cited provisionally in `DL_LATEST.tex`, do **not** occur under those or any obviously corresponding author keys. No matching first-party citation keys for the nine executed published-predictor evaluation methods were found. The .bib currently has **147 entry blocks, 103 distinct keys and 21 keys used more than once** (e.g., `khan2025`, `simon2019`, `mestre2020`). This is a separate bibliography-cleanup issue: **audit duplicate entries and their contents before indiscriminately appending BibTeX**. This review does **not** modify `References.bib`.

### A. Method papers that should accompany published-predictor evaluation's methods table (priority: required)

| Method / internal naming | Original publication to locate | Starting DOI or stable URL | Repository BibTeX status / action |
|---|---|---|---|
| **CORAL** | Catalano et al., *Cross-Attention Over RNA And Protein Sequences Enables Generalizable Interaction Prediction* (2026 preprint) | https://doi.org/10.64898/2026.04.22.720174 | Add verified method entry; identify paper/preprint revision and version of released epoch-9 checkpoint |
| **ZHMolGraph** | *RNA-protein interaction prediction using network-guided deep learning* (2025) | https://doi.org/10.1038/s42003-025-07694-9 | Add verified method entry; distinguish shipped and recovered normalisation arms |
| **IPMiner** | *IPMiner: hidden ncRNA-protein interaction sequential pattern mining with stacked autoencoder for accurate computational prediction* (2016) | https://doi.org/10.1186/s12864-016-2931-8 | Add paper; describe our five-seed retraining separately from published benchmark |
| **RPIPred** (*code-release name*, not the paper's model name) | Yu, Hong and Yang, *Generalizable deep-learning-based mRNA-protein interaction prediction strongly depends on protein diversity* (2026) | https://doi.org/10.1186/s13321-026-01197-3 | Add paper; explicitly reconcile paper's one-hot and LLM variants with our RPIPred W1/W2 |
| **lncrnaPI** | *Prediction of lncRNA-protein interacting pairs using LLM embeddings based on evolutionary information* (2026 published version; earlier preprint/repository versions) | https://doi.org/10.3389/fbinf.2026.1837747 | Add verified published paper; establish which repository versions generated W1/W2/W3 and which training-objective claims actually appear in that publication |
| **SeqMG-RPI** | *SeqMG-RPI: A Sequence-Based Framework Integrating Multi-Scale RNA Features and Protein Graphs for RNA-Protein Interaction Prediction* (2025) | https://doi.org/10.1021/acs.jcim.5c00176 | Add paper; do not infer a published training loss that its paper does not report |
| **ProRB** | *ProRB: a structure-free unified framework for joint prediction and design of protein–RNA interactions* (2026) | https://doi.org/10.1093/nar/gkag870 | Add paper; separately document the observed released-code ESM-C encoder / output-head discrepancy |
| **RPcontact** | *RPcontact: Improved prediction of RNA-protein contacts using RNA and protein language models* (2025 preprint) | https://doi.org/10.1101/2025.06.02.657171 | Add verified source, checking whether a later peer-reviewed version exists; cite contact prediction, not a binary whole-pair classifier |
| **RPFace** | *RPFace: From biased structural benchmarks to generalizable RNA-protein interface prediction* (2026 preprint) | https://doi.org/10.64898/2026.11.04.764332 | Add verified preprint; distinguish per-position interface supervision from pair-level binding labels |

**Search/metadata status:** The titles and starting DOIs above were cross-checked against public publisher, PubMed, bioRxiv or software-record pages on 25 November 2026. This checks **identity/starting metadata only**, not the complete content, release provenance or whether each paper supports every training-detail sentence in our draft. Prefer the published version where one exists, without silently rewriting version-specific claims from an earlier repository snapshot.

### B. Conceptual, benchmark and retron experimental references

| Reference | Why we might cite it | Current decision |
|---|---|---|
| **Park & Marcotte (2012)**, *Flaws in evaluation schemes for pair-input computational predictions*; https://doi.org/10.1038/nmeth.2259 | Component overlap between training and testing in pair-input prediction; directly relevant to why generic benchmark accuracy need not imply partner transfer | **Missing**. Add a verified entry and cite in the short explanation of data leakage or evaluation limitations. Do not overstate claims beyond the text read. |
| **Bernett, Blumenthal & List (2024)**, *Cracking the black box of deep sequence-based protein–protein interaction prediction*; https://doi.org/10.1093/bib/bbae076 | Independent benchmark-design comparison for component novelty and similarity | **Missing**. Optional in main text; biological context is **protein–protein**, not retron protein–RNA; use as a methodological analogy only after reading. |
| **Ruffolo et al. (2025)**, protein-conditioned CRISPR–Cas model; https://doi.org/10.1038/s41586-025-09298-z | Original conditional retron modelling conditional generation architecture and checkpoint | **Already in bib** as `ruffolo2025design`; check that key/entry matches the actual published article and distinguish its *gRNA model* from the project's 'OpenCRISPR' shorthand. conditional retron modelling already uses this key. |
| **Buffington et al. (2025)**; https://doi.org/10.1038/s41587-025-02879-3 | Functional non-cognate utilisation in a **separate** experimental system, if confirmed from the published figure and assay | **Already in bib** as `buffington2025`, but source draft marks its empirical paragraph as derived from a secondary summary. Read the published Figure 1H, endpoint and system identifiers before adding the corresponding biological claim. |
| **Khan et al. (2025)** | Experimental/native retron reference information, if actually discussed in this DL chapter; otherwise already belongs in the earlier experimental/biology chapter | **Already in bib** as `khan2025`, but it has duplicate key blocks. Avoid unnecessary citation duplication in the DL section. |
| **Other published-predictor evaluation evaluation literature** | Negative construction, held-out proteins/RNAs, effects of pretrained encoder exposure | Search only if one concrete manuscript sentence needs external support; no blanket survey or reference inflation necessary. |

### C. Representation-model references — conditional, not an invitation to expand the chapter

The longer `DL_STUDY_A_B.tex` explains **ESM-2, ESM-C, ProtT5, ProteinBERT, RNA-FM, ERNIE-RNA and DNABERT-2**; the concise chapter names only a subset in prose. If an explicit sentence explains what one of these encoders learned, what its tokens mean, or why its representation can support a biological inference, **locate and cite the original encoder paper** rather than citing the downstream interaction method alone. Relevant search targets include ESM-2/ESM-Fold (Lin and colleagues), ESM-C (verify release/ESM3 attribution), ProtTrans/ProtT5 (Elnaggar and colleagues), ProteinBERT (Brandes and colleagues; https://doi.org/10.1093/bioinformatics/btac020), RNA-FM, ERNIE-RNA and DNABERT-2.

**Do not add all encoder papers merely because their names appear in a table.** Prefer a compact primary-method bibliography; cite encoder papers only for substantive encoder-specific explanations. Structural RNA prediction software, covariance models and retron background should be referenced from existing earlier thesis sections unless this chapter introduces a new methodological claim.

### D. Implementation instructions for the bibliography pass

- [ ] **BIB-01:** Resolve all nine executed method papers against their released checkpoints/versions and insert only verified, nonduplicating BibTeX entries.
- [ ] **BIB-02:** Add `ParkMarcotte2012` and (if used) `Bernett2024` under consistent keys, and replace missing/historical provisional keys in older drafts only if those drafts are intentionally maintained; the new chapter should get its own final citations.
- [ ] **BIB-03:** Confirm `ruffolo2025design` and `buffington2025` entries already present and use the exact keys rather than duplicating references with new names.
- [ ] **BIB-04:** Audit the 21 duplicate-key groups in `References.bib`, recording which entries are identical and which conflict; decide a safe deduplication plan **before** editing the shared thesis bibliography.
- [ ] **BIB-05:** Add citations to `NOVEMBER_25_DL_PART.tex` at the published-predictor evaluation methods table or its introductory sentence, and at any explicit literature-derived claims retained in the discussion; do not cite our original panel calculations as if they came from method papers.
- [ ] **BIB-06:** Report a check of missing bibliography keys and BibTeX/Biber warnings from the actual Overleaf master compilation. The new chapter has not yet been compilation-tested.
- [ ] **BIB-07:** Record source citation, evidence/claim, code release revision and whether supporting text was **read**, **metadata-verified**, or **still awaiting primary-source inspection**. Avoid promoting a paper's general claims to assertions about our exact released implementation.

## 9. What is worth rescuing from the old LaTeX drafts?

This section answers **what is substantively reusable**, not simply which document is longest. This table records the earlier salvage assessment. Most suggested restorations have now been implemented in the expanded working chapter. Retain the table as a provenance record, but regard its future-tense language as historical rather than a description of what is still missing.

| Source section (approximate line span in GitHub) | What the older text provides | Recommendation |
|---|---|---|
| `DL_STUDY_A_B.tex` lines **62–139** | Very clear prose on simple composition features versus learned embeddings; what pooling removes; RNA features/structure; late fusion versus cross-attention; how random negatives differ from truly tested nonbinding pairs | **Best candidate for selective restoration.** Add **one explanatory paragraph**, perhaps plus a compact schematic, if the current methods table alone feels insufficient. Avoid five separate background subsections. |
| `DL_STUDY_A_B.tex` lines **178–225** | Table of learning objectives and exact execution provenance (e.g., IPMiner retrained, SeqMG-RPI one fold, several author checkpoints), plus warnings about missing objective details | **Preserve as supplementary table** or a one-paragraph methods note. It is important for reproducibility, but need not be a second full table in the main chapter. |
| `DL_STUDY_A_B.tex` lines **256–390** | Exact sums-of-squares definitions, why link scale matters, algebraic retrieval baseline, full-precision convention and controls | **Retain available, not all in main text.** One equation and simple interpretation are already in the new chapter. Move the full definitions and null distributions to a methods appendix if a committee asks to reproduce the analysis. |
| `DL_STUDY_A_B.tex` lines **392–513** | Concrete examples of main-effect dominance, especially ZHMolGraph's four arms; clear contrast between variance share and preference reversals | **Potentially rescue one concrete example**, not the whole ZHMolGraph table. A reader may benefit from seeing how 'same model, different arm/scale' changes the interpretation. |
| `DL_STUDY_A_B.tex` lines **613–761** | Partner-swap tensor logic, comparison of positional reorganisation, fold/seed/variant distinction and padding audit | **Retain the succinct explanation** of why independent branch vectors cannot be partner-conditioned before fusion. Keep detailed tensor percentages, Kendall tables and mask audit as supplemental evidence unless central to the chosen figure. |
| `DL_STUDY_A_B.tex` lines **821–930** | Thoughtful discussion of native-task mismatch, reasons not to equate output with functional recognition, biological measurement plan and next modelling choices | **Most useful older discussion to mine for stronger transitions.** The new Discussion retains the major caveats; rescue only wording that makes the reasoning easier, not a second overlapping discussion section. |
| `DL_LATEST.tex` lines **37–88**, **92–191** | Earlier compact taxonomy, interpretable definitions of analyses and systematic author-facing checks | **Useful teaching/provenance reference**, but `\DLCheck` warnings are not manuscript-ready prose. Do not paste outdated checklist language as results. |
| `DL_LATEST.tex` lines **267–301**, **383–417** | View-by-view assignment and power-floor tables, with comments on statistical thresholds and uncertainty | **Supplement only, update first.** This version predates the joint relabelling correction; the newer uploaded report and `DL_STUDY_A_B.tex` govern W3's inferential interpretation. |
| `STUDY_B.tex` lines **23–67** | Specific adaptation choices not all repeated in the shorter chapter: original 112,212 type-II CRISPR examples, frozen `esm2_t6_8M_UR50D`, 705,930 trainable parameters, 40 epochs/final checkpoints, explicit protein-substitution tests | **Good candidates to restore selectively** to demonstrate what was actually changed and what was retained. These details must be checked against the conditional retron modelling audit before reintroduction. |
| `STUDY_B.tex` lines **79–136** | Direct protein-substitution NLL example and named unseen families (TypeIB1, TypeIIIA3, TypeIV, TypeXIII_Mx65) | **Consider restoring one substitution example and the family names** in concise prose; these make 'conditioning matters' and 'unseen family' less abstract. The principal 2AFC table and ranges are already retained. |
| `STUDY_B.tex` lines **137–158** | Commented-out auxiliary dot-bracket structure and contrastive-training experiments | **Keep exploratory, not primary results.** Before adding, demand same-family readouts and matched controls; absence of improvement on the pooled sample does not show that RNA structure is irrelevant. |
| `STUDY_B.tex` lines **159–183** | Concise scope paragraph on the non-independent experimental-panel test and CM-alignment-span RNA sequences | **Already rescued**, and strengthened using the uploaded report's exact training/test overlap and exposure cautions. |

### Editorial decisions before importing any further old prose

1. **Proposed first restoration:** ~6–10 sentences on what a protein/RNA representation is, what pooling means, and why a model trained with randomly constructed negatives need not learn functional specificity; this is more helpful than another full results table.
2. **Proposed second restoration:** ~3–5 sentences with conditional retron modelling's frozen encoder, number of trainable parameters, original gRNA corpus and a simple protein-substitution NLL result. These details show what 'adapted the model' means in practice, but require source confirmation.
3. **Proposed third restoration:** The four names of leave-one-family-out families and a short explanation of the matched training-removal control; no additional large figure is needed if the planned LOFO figure conveys it.
4. **Keep out unless needed to defend a claim:** the full statistical floor table, per-fold residual values, complete method architecture inventory, implementation bug diary and 86-run exploratory campaign.
5. **Do not restore superseded claims:** `DL_LATEST.tex`'s caution that a proper W3 observed-data test 'remains to be done' is now superseded by the exact joint relabelling analysis in the uploaded draft. Similarly, a completed power calculation alone was never an observed-effect significance test.
6. **Do not duplicate the experimental-panel characterization:** the original six-panel characterisation and experimental images can be referenced from their established sections. Their current actual section labels and figure paths still need checking before adding fixed cross-references.

**Historical decision (superseded by §10):** The first three targeted restorations were subsequently implemented in the expanded manuscript. The remaining question is which explanations genuinely help the author and reader, and which technical receipts can be moved to supplementary information.


## 10. Decisions and additional questions after restoring the detailed chapter (25 November 2026)

### Working file and source precedence

The current **NOVEMBER_25_DL_PART.tex** was rebuilt from the previously expanded **DL_STUDY_A_B.tex** (including its methods tables, explanatory background and full analytical sections), with **STUDY_B.tex** embedded as the starting conditional-modelling section. We then added newer information from the uploaded **DL_CHAPTER_DRAFT.md**, including source corrections, exact test-row overlap, model implementation details, individual family-exclusion controls and more explicit boundaries of inference. The original 389-line concise version is preserved as **NOVEMBER_25_DL_PART_SHORT_2026-11-25.tex**.

The first concise chapter was an independent synthesis from the report and three drafts, **not** a faithful line-by-line transcription of the Markdown. The expanded chapter is a **restored and reconciled author-review draft**, not independent verification of the analyses or the primary literature. The old source files were not modified.

### Terminology and first-use explanations

| Preferred expression | Meaning and required limitation |
|---|---|
| **Experimental panel** | Six RTs and six ncRNAs; 36 computational pair combinations; the six genomic associations are known, but alternative combinations have no established RT-DNA functional labels in the evidence used here. Do not call unmeasured alternatives negative pairs. |
| **Evaluation of published protein–RNA predictors** | Task/output comparison; score decomposition; genomic retrieval; partner-swap, checkpoint and implementation checks. This replaces administrative Study labels in prose. |
| **Protein-conditioned modelling of retron ncRNAs** | Adapted guide-RNA sequence model trained on genomic retron associations, evaluated by conditional RNA likelihood and partner-choice comparisons. |
| **Score matrix** | A complete 6 by 6 array of numerical model predictions, with RTs in rows and ncRNAs in columns. |
| **13 ranking-equivalent views versus 18 native score matrices** | Seven methods generate 13 configured score views. CORAL, all three lncrnaPI variants and SeqMG-RPI each provide one additional native scale, so 13 + 5 = 18 readings. The additional readings are not independent models or repeated experiments. |
| **RT-choice / RNA-choice** | Fix RNA and choose among RTs versus fix RT and choose among RNAs. The same conditional NLLs can yield different results in the two directions. |
| **Conditional NLL** | Per-token RNA sequence surprise given the supplied protein. Not a binding probability, binding energy or direct RT-DNA activity prediction. |
| **Orthogonality** | Productive intended pairs with low unintended cross-activity across a set, which requires a measured functional cross-pair matrix. |

### Restored in the current chapter

- Full nine-method table with protein/RNA representations, fusion approach and native output, exactly retaining the author's requested structure and original label.
- A separate learning-objective/provenance table and explanatory prose on input representations, RNA structure, pretraining and negative construction.
- Additive decomposition, score-scale changes, preference reversals, cognate ranking, 720-assignment comparison, corrected across-view relabelling, partner-swap tests, stability and attention padding.
- Conditional model architecture, vocabulary, single-segment boundary decision, grouped dataset and exact-pair training–test overlap.
- Difference between RT-choice and RNA-choice, protein-substitution NLL control and two-direction genomic retrieval.
- Four named excluded-family experiments with their matched control values and a careful discussion of evaluation populations.
- Explicitly exploratory secondary-structure and contrastive objective experiments, without broad negative claims.
- Joint synthesis explaining what would be required for specificity, promiscuity, orthogonality and design.

### Additional questions for the computational sessions and the author

- [ ] **Q21 — Figure of the 13-to-18 count.** Could the computational session provide the canonical view list showing CORAL, ZHMolGraph (four), IPMiner, RPIPred (two), lncrnaPI (three), SeqMG-RPI and ProRB, and mark the five second native readings? The goal is clarity, not a new statistical result.
- [ ] **Q22 — Technical comprehension.** For each method, can the author explain: (a) protein input, (b) RNA input, (c) where they interact computationally, (d) the training target, (e) native output and (f) why that output is not RT-DNA activity?
- [ ] **Q23 — What is a residual?** Prepare a simple numeric 6-by-6 example showing one high-scoring RNA across all RTs, and a second example where one RT changes RNA preference. Explain how additive residual, variance share and a rank reversal differ.
- [ ] **Q24 — Conditional learning target.** Confirm from released code that the token loss averages over unmasked RNA tokens and that training does not directly compare alternative RT partners. Contrast it clearly with explicit negative construction in binary classifiers.
- [ ] **Q25 — Model and benchmark independence.** Separately audit the 400-locus in-domain panel, the four excluded-family panels and the six-system experimental panel. They have different exposure controls and must not be combined or directly subtracted.
- [ ] **Q26 — Keep source-specific limitations.** Verify the 16 exact train/test overlapping test records, the four-family matched-control construction and the published conditional-model identity from its primary article and source release. Report which assertions remain preprint-only or code-derived.
- [ ] **Q27 — Main text versus supplementary.** The expanded draft currently has seven LaTeX tables. Keep the requested methods table; assess individually whether the learning-objective table, model-specific component table, checkpoint table, joint relabelling and family-exclusion tables are best in the main chapter or its supplement.
- [ ] **Q28 — Resolve the actual figure paths.** Use the original registered CH2 and C-series figure data, but do not invent image paths. Supply approved captions describing score scale, estimator, biological denominator and known source gaps.
- [ ] **Q29 — Actual thesis compilation.** Confirm the required packages (e.g., tabularx/booktabs), all section references and BibTeX/Biber keys in the Overleaf master. The expanded chapter has only had structural text validation here, not a full compilation.

**Writing principle:** Detailed first, critically understood and shortened later. Any technical result retained in the eventual thesis should have a clear question, a defined input and output, a statement of what the observation establishes and an explicit limit on what it does not.
