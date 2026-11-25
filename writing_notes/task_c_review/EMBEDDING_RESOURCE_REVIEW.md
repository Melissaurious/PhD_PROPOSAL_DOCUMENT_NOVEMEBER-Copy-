# Embedding resource review — what the ESM-C / RiNALMo work established

**Scope:** read-only review of `rt_ncrna_coevolution_2026-11-04`,
`retron-rt-ncrna-compatibility/data/embeddings`, `.../scripts/embeddings`, and the producing result
bundles they point at under `RESEARCH-in-sleep-FINAL_RETRON_PROJECT_v7-embeddings/results/`.
**Date:** 2026-11-25 · **Nothing was recomputed, re-embedded or modified.** No array was loaded; no
checkpoint was read; no model was run.

---

## 0 · Executive answer

The embedding work is **real, rigorously governed, and more methodologically disciplined than its
visibility in the thesis suggests.** It ran preregistered designs with frozen decision gates,
component-blocked cross-fitting, permutation falsification controls and prospective blindness
declarations. Three of its bundles bear directly on the native-correspondence chapter's central
question, and they **converge with that chapter's sequence-based conclusion** while adding one
result the sequence methods could not reach.

Two facts bound everything that can be built on it:

1. **The population is permanently spent.** `PAIR-ELIG` — the universe behind every embedding and
   pairing analysis — is registered `EXHAUSTED`, `reusable: NO - PERMANENTLY`, usable for
   *"exploratory and descriptive work only, forever"*, with *"any confirmatory pairing claim"*
   explicitly prohibited. There is no untouched holdout left inside it, and the registry carries a
   standing row `MISSING-PROSPECTIVE-PAIRING-POPULATION` = `ABSENT`, `count 0`.
2. **The arrays' contents were never verified.** Shapes, file counts, byte integrity and checksums
   were all verified — 61,000+ files, 0 unreadable headers, 0 integrity failures — but *what numbers
   are in the arrays* is carried only as a producing-script assertion. T-M1b demonstrates on a
   fixture (`M1b_FX_NEG_arbitrary_content_is_not_detectable`) that arrays of the right shape holding
   arbitrary values pass every test applied. Every manifest records `content_verified = NO`.

**Recommendation:** cite the embedding work in the chapter as *convergent, descriptive* evidence,
in a short subsection, with the exhaustion stated. Do not build a thesis claim on it, do not quote
its pair counts, and do not present it as confirmation. A concise resource entry is justified; a
results section of its own is not.

---

## 1 · Models, versions and representations (question 1)

Two encoder families, both **frozen** — no fine-tuning anywhere in the layer.

| encoder | role | hidden size | where |
|---|---|---:|---|
| **ESM-C 300M** | RT protein | **960** | Ibex, `embeddings/esmc300m_v1/` |
| **ESM-2 650M** (layer 33, mean-pooled) | RT protein, earlier V2 attempt | 1280 | borg, `v3c/emb_prot` |
| **RiNALMo giga-v1** | ncRNA | 1280 | Ibex (`PAIR-ELIG`) and borg (g5, v3c) |

**A standing trap, recorded by the layer itself and worth carrying into the thesis:** 1280
dimensions does **not** identify the modality on this machine — ESM-2 650M and RiNALMo giga-v1 are
both 1280-wide, while ESM-C 300M is 960-wide. An encoder must be identified from a producing script,
config, checkpoint path or tokenizer, never from output shape. The project has already made the
opposite error once: task T-M1 labelled the 13,214-file **RNA** cache `rt_positives_emb`, and is now
registered `VOID_DO_NOT_USE` after printing `TASK_STATE: PASS` while its own stdout recorded two
blocking dimension failures.

Representations exist in both **pooled** (one vector per sequence) and **token** (per-residue /
per-nucleotide) form; the pooled halves are on borg and verified, the token halves largely are not
(§4).

---

## 2 · Populations embedded (question 2)

**Three populations, which do not line up with each other.** This is the most consequential
structural fact in the layer.

| population | protein side | RNA side |
|---|---|---|
| **`PAIR-ELIG`** — the v7 exact-pair universe: 30,924 pairs / 29,192 RTs / 16,458 ncRNAs / **1,075 connected components** | ESM-C 300M, 29,192 sequences, 11,236,474 residues | RiNALMo giga-v1, 16,458 sequences, 2,719,581 nt — **trimmed ncRNAs**, 100 % ncRNA |
| **`g5_positives` regions** — the V4 detector training set | **none — the V4 pipeline never embedded a protein** | RiNALMo giga-v1, UNPOOLED, 13,214 + 12,802 files, 42.37 GB + 7 sibling collections |
| **V2 `v3c` pair arms** — an earlier modelling attempt | ESM-2 650M, 10,544 vectors | RiNALMo giga-v1, three context arms (`span`, `span20`, `extract`) |

Consequences that matter scientifically:

- **A protein cache and an RNA cache that look like a matched pair may belong to different
  populations.** There is no RT cache at all in the `g5` population.
- **The `g5` arrays are genomic regions, not ncRNAs.** Each is an intergenic interval plus a
  symmetric ±100 nt buffer. Measured over all 12,802 rows: array mean length 639.2 nt, annotated
  ncRNA span mean 159.7 nt — the **annotated ncRNA is 0.250 of the array and flanking context is
  0.750**. Pooling a whole g5 array pools roughly three parts context to one part ncRNA. The
  `PAIR-ELIG` RNA cache is the opposite (trimmed, 100 % ncRNA). **The two are not interchangeable.**
- Recovering the ncRNA rows requires the span **class 2 ∪ class 3**, not class 3 alone; class 3
  alone truncates the ncRNA in **2,203 of 12,802** records (17.2 %), silently dropping 108,113
  positions.

---

## 3 · Do the identifiers map to the current accepted sequence resources? (question 3)

**No, and this is the finding with the most direct bearing on the thesis.**

The embedding layer is keyed to `PAIR-ELIG`: **30,924 pairs**, **16,458 ncRNAs**. The current
accepted native-correspondence population is **43,255 exact (RT, ncRNA) combinations**. And
`SUPERSEDED_CLAIMS_v2.md` §18 names `PAIR-ELIG-30924` and `16,458` **in its exclusion list**:
those identifiers, with `30,886`, `17,325` and `545,675-as-accepted`, are *"excluded from all
manuscript prose"* and *"may be cited only to narrate the correction history."*

So the population behind every embedding experiment is one whose identifiers the correspondence
workspace has since voided as manuscript quantities.

I checked for a crosswalk and there is none: searching the whole embedding layer for the accepted
denominator returns only three coincidental matches **inside sha256 hex digests**
(`df4b16b1`**`43255`**`d9e` and two others). **No mapping from embedding identifiers onto the
accepted 43,255-combination resource exists anywhere in the layer.**

What follows from that, precisely:

- The experiments are **not invalidated** — they are internally valid on their own population, and
  their inference unit (components) is sound.
- But their **coverage of the accepted resource is unestablished**. Nobody can currently state what
  fraction of the 43,255 accepted combinations, or of the 6,374 stringent comparability subset, the
  embedded sets cover.
- Any reuse must **first re-key identifiers onto the accepted resource.** That is a bounded,
  read-only table join, not a new analysis — and it is the single cheapest action that would make
  this layer thesis-usable beyond a descriptive mention.
- In the chapter, report the work at **component level (1,075 components, n_eff 12.5)**, which is
  both what the producing bundles themselves require and outside the exclusion list.

---

## 4 · Files generated: readable, reusable? (question 4)

**Verified present and readable on this host today**, all 13 borg-resident caches (checked
2026-11-25 by directory existence and file enumeration):

| cache | files | state |
|---|---:|---|
| `rinalmo_g5_unoriented` / `rinalmo_g5_oriented` | 13,214 / 12,802 | present |
| seven `sib_*` sibling collections | 5,001 / 6,966 / 1,800 / 1,862 / 200 / 774 / 774 | present |
| `rinalmo_v3c_{span,span20,extract}` | 10,294 / 10,705 / 12,035 | present |
| `esm2_650m_v3c_prot` | 10,544 | present |
| `esmc300m_v1` (ESM-C, RT) | 29,192 seq | **Ibex-resident**; pooled half on borg and sha256-verified; **1 of 8 token shards** local |
| `rinalmo_giga_v1_pairelig` | 16,458 seq | **Ibex-resident**; pooled half on borg and sha256-verified; token half Ibex-only |

**Integrity verified:** all 26 pooled files of both Ibex caches re-hash to their landing manifests;
the RiNALMo checkpoint re-hashes to its frozen contract; all 7 of T-M1b's pinned non-array inputs
re-hash to their pins; 61,000+ files with 0 unreadable headers and 0 integrity failures.

**Four open reusability limits, recorded by the layer as open:**

1. **Bit-exact reproduction is unavailable from this host.** The live `rinalmo` env is torch
   2.7.1+cu118 against a recorded 2.1.0, and both Ibex caches declare `gpu_arch: sm_80` (A100) while
   this host is sm_89 — which the producing bundle calls a contract violation, not a detail: *"a
   cache half-produced on sm_80 and half on sm_89 is two computations wearing one name."* No
   `embed_*` bundle carries an `env.lock`, while 17 `dbchar_*`/`rt07_*` bundles in the same tree do.
2. **~27.1 GB of token shards remain on Ibex** (7 of 8 ESM-C, 5 of 5 RiNALMo), plus 13
   `tokens_index.tsv`, 13 `PROVENANCE.json` and the dispatched `code/` tree. **`embed_x1` cannot be
   re-run from borg until the ESM-C token half arrives.**
3. **21.9 GB across the seven sibling collections has no per-file checksum ledger** and no
   collection digest (`per_file_hash_ledger = NO_PER_FILE_HASHES_EXIST`). The instrument to close it
   exists in `scripts/embeddings/shared/verify/`.
4. **Leakage status of the four V2 `v3c` caches is `UNKNOWN`** — whether they exclude the 50
   E0-gold-bearing leakage regions was never determined. Treat panel leakage as unquantified there.

**Content verification is the standing gap**, as in §0: shape and integrity are established;
array contents are producing-script assertions.

---

## 5 · What was actually performed (question 5)

Seven bundles, in dependency order. Code for all of them is copied and git-verified (58 of 66 files
against committed blob ids; the other 8 come from a 187 GB source tree that is not a git repository,
and rest on recorded sha256 instead).

| bundle | what it did | outcome |
|---|---|---|
| `embed_g0_input_contract` | defined RT/ncRNA universes, clustering, encoder pilots | fixed `DIM = 960` (ESM-C) and `1280` (RiNALMo) |
| `embed_g1_representations` | produced the two `PAIR-ELIG` caches on Ibex | frozen contracts, per-file manifests |
| `embed_g2a_split_selection` | chose the relatedness threshold for the split | **blindness guarantee**: never loaded an embedding, never computed an RT–ncRNA similarity, never read a retrieval/CCA/CKA/contrastive result |
| `embed_g2b_frozen_split` | froze the split | **FROZEN 2026-09-18, before any downstream compatibility result was examined** |
| `embed_g2_frozen_baseline` | CCA retrieval against rung-matched decoys | rungs 1–2 PASS, **rung 3 FAIL**, escalation NOT authorised |
| `embed_g2c_atlas` | descriptive atlas, neighbourhood and canonical-dimension analysis | *"local neighbourhoods are type-specific, not pair-specific"* |
| `embed_x1_conditional_pilot` | RT-conditioned ncRNA likelihood pilot | Outcome C at small effect size |
| `embed_x2_rt_specificity_confirmation` | preregistered cross-fitted confirmation with 5 criteria and C1–C4 counterfactuals | **X2-A**, with three binding qualifications |

**Three features worth noting as methodological models**, because they are better than most of what
surrounds them and the thesis can say so: the prospective blindness declaration in `g2a`; the frozen
pre-result decision gate in `x2` (applied as written even where the literal criterion and the
quantitative picture pulled apart); and the component-level inference unit used throughout, never
pairs.

---

## 6 · What the findings do and do not support (question 6)

### 6.1 Representation quality and shared structure — supported

The dominant shared axis between the RT and ncRNA representations **is retron type**. Canonical
dimension 1 reaches canonical correlation **0.9865**, with η² of retron type **0.809** on the RT
side. Cross-modal retrieval against random decoys is strong and direction-independent: MRR
**0.4407** [0.4039, 0.4772] forward, **0.4738** [0.4380, 0.5104] reverse, against a permutation null
of 0.0901 [0.0781, 0.1040], p = 0.0005.

### 6.2 Native correspondence at the pair level — NOT supported

The decisive table is `embed_g2_frozen_baseline`'s pre-stated stop rule: M-CCA must exceed the best
trivial baseline by more than the 95 % bootstrap half-width of the paired per-component difference.

| rung — decoys matched on | components | M-CCA − k-mer baseline | 95 % CI | verdict |
|---|---:|---:|---|---|
| 1 · nothing (random) | 357 | +0.2142 | [+0.1737, +0.2537] | **PASS** |
| 2 · length + GC | 316 | +0.0844 | [+0.0503, +0.1187] | **PASS** |
| **3 · detection model (retron type)** | 299 | **+0.0298** | **[−0.0048, +0.0633]** | **FAIL** |
| 4 · ncRNA cluster | **1** | +0.0161 | degenerate | UNDETERMINED |
| 5 · RT cluster | **10** | −0.0058 | [−0.0222, +0.0111] | UNDETERMINED |
| 6 · species | **22** | +0.1872 | [+0.0864, +0.3051] | UNDETERMINED |

The neighbourhood analysis says the same thing concretely: in an open pool of 2,756 candidate
ncRNAs, the observed partner is the nearest cross-modal neighbour **0.56 %** of the time, with
median rank **238 of 2,756** — while **51.9 %** of nearest neighbours share the query's retron type
against a pool prevalence of **9.4 %**, a **5.3×** enrichment.

Rungs 4–6 are `UNDETERMINED`, **not negative**: 1, 10 and 22 independent components cannot support
component-level inference. That is a structural limit of the pair universe, not a measured null.

### 6.3 A lineage-controlled residual — supported, small, and new to this chapter

`embed_x2` is the one result that reaches a question the sequence-distance analyses could not. It
compares conditioning on the **observed RT** (arm R) against conditioning on the **ESM-C embedding
of that RT's own 50 %-identity cluster representative** (arm G) — i.e. a homolog-lineage control —
with out-of-fold NLL, component-blocked cross-fitting and bootstrap over 1,075 components:

| contrast | Δ nats/nt | 95 % CI | % components favouring first |
|---|---:|---|---:|
| T − U (type label vs none) | −0.02337 | [−0.02775, −0.01902] | 76.1 % |
| G − U (cluster representative vs none) | −0.04256 | [−0.04619, −0.03893] | 86.0 % |
| **R − T (primary)** | **−0.02470** | [−0.02907, −0.02037] | **64.9 %** |
| **R − G (lineage-controlled)** | **−0.00551** | [−0.00797, −0.00312] | **55.3 %** |
| P − T (permuted RT, falsification) | −0.00590 | [−0.01109, −0.00023] | 57.0 % |

The frozen verdict's own binding interpretation: *"Specific RT sequence information provides a
reproducible improvement in prediction of the cognate ncRNA beyond broad retron type and beyond a
coarse 50 %-identity RT homolog-group representation. However, most of the RT-associated predictive
gain is explained at the homolog-lineage level, while the additional specific-RT effect is small,
weak at the individual-pair level under close counterfactuals, and uncertain in magnitude across
training seeds."*

Three qualifications are recorded as binding, and each is a real limit:

- **Q1 — the effect decays ~10-fold as the counterfactual tightens:** C1 +0.0177 → C2 +0.0154 →
  C3 +0.0040 → C4 +0.0017. At C3 only **52.5 % of pairs** favour the observed RT. Near coin-flip at
  pair level; criterion 3 was met *statistically, not substantively*.
- **Q2 — the specific-RT increment is seed-unstable:** across three seeds R − G ranges −0.0055 to
  −0.0156, sd 0.0051 against a primary estimate of 0.0055. Sign stable, **magnitude not determined
  by the experiment**.
- **Q3 — generalisation degrades with distance:** stratified by nearest-training-RT cosine, R − T
  runs −0.0058 (CI spans zero) → −0.0232 → −0.0230 → −0.0319. The least-similar quartile is not
  adjudicated in favour of R.

And a falsification control that did **not** come out flat: P − T = −0.0059, so a model trained on
RTs deranged *within* retron type still beats the type label, retaining ~24 % of the effect. Some
benefit comes from conditioning on *a* real RT embedding rather than *the* right one. This is
reported in the source, not absorbed.

### 6.4 The independence quantification — the layer's most transferable number

> 30,924 pairs correspond to **1,075 connected components**, and **n_eff = 12.5** for the full
> population. *"Pair counts overstate the sample size by more than three orders of magnitude."*
> (test fold: 4,638 pairs → 357 components → n_eff **14.1**)

The correspondence chapter asserts non-independence qualitatively. This is the number, derived on a
bipartite RT-cluster ↔ ncRNA-cluster component graph, and it is the strongest single quantitative
support for the chapter's counting-unit discipline.

### 6.5 Explicitly NOT supported, verbatim from the sources

- **Not** co-evolution, molecular binding, physical interaction, or residue–nucleotide contact.
- **Not** compatibility signal beyond retron-type structure — rung 3 fails the stop rule.
- **Not** any claim at rungs 4–6 (1, 10 and 22 components).
- **Not** generalization to evolutionarily unrelated RT or ncRNA sequences.
- **Not** a per-pair result.
- **Not** biochemical compatibility, functional interchangeability, or causal co-evolution (x2).

---

## 7 · Proposed but never tested (question 7)

The x2 stop condition lists what is **not authorised on the strength of that result alone**, and
records that none of it has been started:

- InfoNCE, symmetric cosine contrastive loss, dual encoders, protein–RNA contrastive learning;
- compatibility classifiers and cross-modal retrieval objectives;
- larger generative architectures, or any fine-tuning of ESM-C / RiNALMo;
- converting a log-likelihood difference into a compatible/incompatible label, an interaction
  probability, or a pair score;
- any AUROC against arbitrary mismatched pairs.

Also deliberately out of scope: **Evo 2** was excluded entirely by operator decision (no `evo2/`
folder in the layer), and `embed_g3` escalation was explicitly **NOT authorised** by the g2 stop
rule. `embed_g2c`'s within-type feasibility work is an **audit only** — nothing trained, no model
outcome inspected.

**Four design constraints any future pairing analysis must inherit** (from `X2_HANDOFF.md`, each the
direct consequence of a finding): C3/C4-strength counterfactuals rather than same-type mismatches,
since same-type contrasts are ~10× easier and would inflate a headline by an order of magnitude;
nearest-training-similarity stratum as a primary axis; replication across seeds before any magnitude
is quoted; and the component as inference unit, with a permutation control.

---

## 8 · Do the embeddings add information beyond sequence homology and the evolutionary analyses? (question 8)

**Yes, but narrowly — and the main value is convergence rather than novelty.**

Three independent methodological families now answer the chapter's §2 question, and they agree:

| approach | how partner-level information was isolated | result |
|---|---|---|
| Sequence-distance congruence (§3) | neighbouring protein as linked-history comparator | neighbour beats the RT, Δr = −0.110 |
| k-mer / full-sequence retrieval (§2) | representation ablation + centroid control | length-only and 3-mer **beat** full sequence; centroid with no pairing information reaches 65 % of the margin |
| **Frozen ESM-C / RiNALMo representations** | decoys matched on retron type; cluster-representative conditioning | **rung 3 FAIL**; neighbourhoods type-specific not pair-specific; a small lineage-controlled residual R − G = −0.0055 |

Three methods with almost nothing in common — a Mantel-style distance correlation, a nearest-
neighbour retrieval AUC, and a conditional likelihood over pretrained neural representations —
converge on: **type- and lineage-level structure accounts for nearly all observable RT–ncRNA
correspondence.** That convergence is worth a paragraph in the chapter precisely because the
embedding method shares no assumptions with the other two.

What the embeddings add that sequence homology cannot:

1. **A lineage control at the level of the individual RT** (§6.3). The chapter states it cannot
   separate finer RT-lineage structure; x2 compares an RT against its own 50 %-identity cluster
   representative and finds a small surviving increment. This is a genuine addition, and it slightly
   *tempers* the chapter's "nothing beyond shared inheritance" reading.
2. **The n_eff = 12.5 independence quantification** (§6.4).
3. **A demonstration that the shared RT–RNA axis is retron type** (η² = 0.809 on canonical dimension
   1), which is a direct measurement of the thing the chapter infers indirectly.

What they do **not** add: any molecular, structural or binding insight; any calibrated pairing
score; and no information at the counting units the chapter cares most about (rungs 4–6
`UNDETERMINED` on 1, 10 and 22 components).

---

## 9 · Recommendation for the thesis

**Justified:** a short subsection in the correspondence chapter — roughly 200 words plus the R/G/T
contrast — presenting the embedding work as convergent descriptive evidence, stating the retron-type
rung-3 failure, the lineage-controlled residual with its three qualifications, and the exhaustion of
the population. Plus one row in any end-of-chapter resource table.

**Not justified:** a results section, a figure, any pairing claim, or any quantity reported as
confirmation. The chapter must not quote 30,924 pairs or 16,458 ncRNAs (§3).

**Cheapest high-value follow-up, if authorized:** re-key the embedding identifiers onto the accepted
43,255-combination resource (a read-only table join). It costs little, requires no GPU and no model,
and it would convert this layer from "internally valid on a voided population" to "coverage-stated
against the accepted resource" — the precondition for any later use.

---

## 10 · Provenance

| item | value |
|---|---|
| Caches inventoried | 15 (`MANIFESTS.tsv`), 113 manifest fields each, every cell `LABEL\|VALUE` with `Recorded` / `Observed` / `Inferred` |
| Code copied | 66 files, 815,755 bytes; **58 git-verified** against committed blob ids, 8 with no blob (source tree is not a repository), **0 mismatches** |
| Governance records | 9 exposure markers, verbatim, in `EXPOSURE_MARKERS.md` |
| Verified by me, 2026-11-25 | all 13 borg-resident cache roots exist and enumerate; the two Ibex caches are absent from this host as recorded; no `43,255` crosswalk exists in the layer (3 apparent matches are substrings of sha256 digests) |
| Not done by me | nothing recomputed, re-embedded, loaded or modified; no checkpoint read; no source tree touched |

**A governance gap worth flagging to the project, not just to the thesis:** `EXPOSURE_MARKERS.md`
states it is *"a holding place, not the ledger"* — the planned `governance/` ledger does not exist,
and the live ledger at `~/RETRON_PROJECT/records/EXPOSURE_EVENTS.tsv` is **header-only, zero rows**.
The nine markers, including the permanent exhaustion of `PAIR-ELIG`, currently survive in one
per-folder Markdown file. The exhaustion record is what prevents a future session from
re-running a confirmatory pairing analysis on a spent population; it should not depend on a single
untracked file.
