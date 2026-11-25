# Task B — counting units and coordinate frames

**Session** Task B thesis scientific coordinator · **Date** 2026-11-25
**Authority** version-resolved `RTRNA_MOLANNO_v0.1.2` · machine-readable:
`.../RTRNA_MOLANNO_v0.1.2/docs/{SCHEMA,CANONICAL_FILTERS,JOIN_SAFETY,FEATURE_POPULATION,DATA_DICTIONARY_M10_M11}.tsv`

**The one rule this file exists to enforce: name the unit in the same sentence as the number.**
Every figure below is correct at its own unit and wrong at any other. Where two measurements of one
quantity disagree, both are named with their units — never averaged, never silently replaced.

---

## 1 · The population ladder (M1 → M2 → M3), with the default filters

| level | table | unit | n | default filter | what it is NOT |
|---|---|---|---:|---|---|
| **M1** | `M1_locus.parquet` | genomic locus | **563,707** total / **563,701** canonical | `in_canonical_population == True` (the 6 excluded loci are **retained, not deleted**) | not an RNA table; a locus with no CM hit is **not a biological negative** — read `M1.absence_of_cm_hit_means` |
| — | — | locus with ≥ 1 reported CM call | **320,833** | — | — |
| — | — | locus **searched with no reported call** | **242,874** | — | **the denominator that makes every M4 rate conditional**: 43.1 % of loci have no association at all |
| — | — | locus not searchable | 629 | — | — |
| — | — | distinct RT protein | **78,292** / 78,287 canonical | — | — |
| **M2** | `M2_rna_hit.parquet` | **RNA hit / CM call** | **333,532** (= 318,661 included + 14,870 borderline + **1 mixed**) | `hit_category == 'INCLUDED_HIT'` → 318,661, *state the vocabulary when used* | **not a count of RNAs** and not a transcript table. 333,529 of the 333,532 sit at canonical loci |
| **M3** | `M3_rna_sequence.tsv` | **exact oriented RNA sequence** | **23,133** = 16,197 retron-family + **6,936 outgroup-only** | both subgroups retained; `rna_sha256 = sha256(uppercase-DNA rna_seq)`, with 23,133 distinct hashes **and** 23,133 distinct ids | **not a transcript inventory** — the endpoints are model-selected, not measured |
| **M4** | `M4_rt_rna_association.tsv` | RT–RNA association | **43,255**, over 34,950 distinct RT proteins | `CMB_ = sha256(rt_seq_hash\|rna_sha256)` | ⛔ **not an RT-population frequency table.** Every association exists *because* a CM reported a hit |
| **M7** | `M7_model_registry.tsv` | covariance model | **21** = 19 retron-family + 2 outgroup | — | not a taxonomy of retron types |

**The three-value inclusion vocabulary.** *included* = no `?` line · *borderline* = no `!` line ·
*mixed* = both kinds of line, **exactly one candidate**, `LCa091675426b3d9b638eb`. Quoting
included + borderline as the total **silently loses that candidate**.

**Two more units that are not in the ladder and are needed constantly:**

| unit | n | where |
|---|---:|---|
| published reference **entry** | **175** | `M6_experimental_correspondence.tsv` |
| published reference **construct** = sequence-defined RT–RNA pair (identical ncRNA sha256 **and** identical RT protein sha256) | **171** (175 entries → 171 via 3 groups covering 7 entries) | `ref_recovery_2026-11-22/addendum_v1_1/tables/A15_dedup_unit_definition.tsv` — and it is **not** a demonstrated identical experimental construct: plasmid backbone, promoter, operon orientation, flanking sequence, inserted donor, induction and harvest conditions are all unmeasured between collapsed entries |

### 1.1 Why no population-wide rate may be stated

Three independent reasons, each sufficient:

1. **CM conditioning.** 242,874 of 563,707 loci have no CM call and therefore no association. A
   statement of the form "*x* % of retron RTs carry RNA *y*" computed over M4 is a statement about
   model behaviour. Any rate must either use the locus population as denominator **and state the
   242,874 explicitly**, or be labelled as conditional on a CM call.
2. **Redundancy is not independence.** The release's own worked case: 948 accepted TypeIV loci
   carrying the exact Ec48 RT protein and the 93-nt element collapse to **442 distinct local genomic
   backgrounds** (933 assemblies, 2 genera — *Escherichia* 941, *Shigella* 7 — one background
   accounting for 194 records); quoting 948 overstates scope ~6.8-fold. Separately, 2,293 loci share
   that accepted RNA across **120** distinct RT proteins, and TypeIV calls total **6,405**.
   De-duplicate on the appropriate unit first: `rna_sha256` for sequences, `rt_seq_hash` for
   proteins, `physical_locus_key` for loci, `combination_id` for pairs. `M3.n_physical_loci`,
   `n_rt_proteins` and `n_combinations` give the multiplicities directly.
3. **No de-redundancy unit exists for the whole RNA population**, and B-3 was never opened.

### 1.2 The de-redundancy and lineage units actually used

| unit | where it matters | measured value |
|---|---|---|
| exact RNA string | the M3 denominator | 23,133; **2,664** are exact substrings of a longer string, **+438 more nested only as a reverse complement**, and 3,102 of 23,133 (13.4 %) are substrings of a longer accepted RNA |
| mmseqs identity cluster | the covariation ladder's de-redundancy axis | **saturates at 0.50** — the 0.50/0.40/0.30 ladders return byte-identical sets (verified by sha256) |
| genus label | the B03 sampling cap and one bootstrap axis | ⚠️ `MAX_PER_GENUS = 25` was applied to a column in which **97 of 1,086 values (8.93 %) are not genera**: `uncultured` 64, `[U]` 22, `Candidatus` 11 |
| effective lineage breadth (inverse Simpson) | per-family diversity | **1.64–4.19**, not 600–951 raw genus labels — and pooling many organisms under `uncultured` *understates* diversity, so these err toward the conservative conclusion they support |
| embedding-pair cluster component | PAIR-ELIG non-independence | 30,924 pairs → **1,075 components, n_eff ≈ 463**; the component-level export reports **n_eff 12.5** |
| **species / genus share of the association table** | any taxonomic framing | the dominant RT sequence carries **30.57 %** of all association rows and is *Salmonella enterica* in **114,859 of 115,074** assemblies; **3 genera** account for half the association table and **6 RT sequences** account for half. Public assemblies are a **surveillance sample, not an evolutionary sample** |

**One quantity, five units** — the worked example that justifies the rule. "Carries ≥ 1 linked
candidate" is **100.00 % / 57.65 % / 40.86 % / 52.33 % / 54.24 %** per row / system / sequence /
species / genus. A 17-point spread and one vacuous figure, from the same data. Report at least two
units for any headline: the one the claim is about, plus one de-redundancy unit.

### 1.3 Taxonomy traps

`tax_phylum` holds **two names for one phylum** across taxonomy systems; mid-rank taxonomy is **97 %
missing** while genus and species are 0 % missing; **absent taxonomy is an empty string**, so
`notna()` calls it populated; 632 RT sequences have no taxonomy at all. Release-wide taxonomy
coverage is 559,312 of 563,707 (99.2 %) at genus/species.

---

## 2 · Outgroups: a retained subgroup, never a biological negative

| | n | basis |
|---|---:|---|
| outgroup-only RNA sequences | **6,936** of 23,133 | `M3.model_class == 'OUTGROUP_NON_DEFENCE_RETRON_MODEL_ONLY'` (equivalent: `rna_category == 'OUTGROUP_NON_DEFENCE_MODEL_ONLY'`) |
| retron-family RNA sequences | **16,197** | `model_class == 'RETRON_FAMILY_CM'` |
| outgroup calls at hit level | 14,798 of 333,532 | retron-family 318,734 |
| published entries recognised **only** by an outgroup model | **17** of 175 | `A11_recognition_by_model_class.tsv` |
| of those, with a sequenced RT-DNA product | **6** (entries 1840, 1894, 1913, 1914, 1925, 1928) | `A17_outgroup_only_sequenced.tsv` |

**The definition is at the system level, not the model level.** `cm_meta.txt` gives
`cm.description = NA` for both outgroup models and neither CM record carries a `DESC` or `ACC` line;
`padloc2/data/sys_meta.txt` line 145 reads verbatim
`Retron outgroup · retron_outgroup · TRUE · Non-defence retrons · millman2020;gao2020;mestre2020 · DRT`.
Both were built in the same April-2020 campaign as the 19 retron models (`OutgroupA` CLEN 133, nseq
64, eff_nseq **8.11** — one of the better-seeded models in the library; `OutgroupB` CLEN 139, nseq
28, eff_nseq 2.18).

**Three consequences for counting:**

1. **An outgroup-only call is a positive identification of a non-defence retron, not a negative.**
   Five of the six sequenced-product references carry the **same** outgroup call at their own genomic
   locus at the **identical score** (1840 `OutgroupA` 80.2; 1894 `OutgroupB` 130.7; 1914 112.4; 1925
   109.7; 1928 93.8), so the assignment is consistent across the published sequence and the genome.
2. **Stratify, never pool.** The two outgroup models are the **joint top recognisers** of the
   experimentally supported panel (17 each), which is both a finding and a caution: pooling them
   into recognition counts is exactly what v1 did and what addendum v1.1 corrected.
3. **Where they ARE legitimately a control, say which control.** The 2,000-RNA outgroup panel used
   against RF00170 (0 of 2,000) is a **non-retron-FAMILY** specificity control, not a non-retron
   control — and it is usable at all only because **no RNA string is called by both a retron and an
   outgroup model**, so the two sets partition exactly (16,197 + 6,936 = 23,133). Two of the four
   template-containment failures (1840, 1914) are outgroup-model calls, and both are marginal
   (5–7 nt).

---

## 3 · Five distinct molecular objects, and the five coordinate frames

### 3.1 The objects — never conflated

| # | object | status in Task B |
|---|---|---|
| 1 | **CM-detected sequence interval** — where `cmsearch` reported a hit | our candidate extent; the thing assessed |
| 2 | **Published predicted extent** — what a paper proposed as the molecule | the comparator, and **also a prediction** |
| 3 | **Reverse-transcribed template region** — the RNA copied into DNA | bounded by #4; a **lower bound** |
| 4 | **Observed RT-DNA endpoints** — a wet-lab measurement | the only measurement in the boundary assessment |
| 5 | **Expressed transcript boundary** | **never measured** for any accepted RNA or panel reference (one unreconciled literature exception, §3.4) |
| 6 | **Proposed msr boundary** | **does not exist in the record** |

### 3.2 The frames — `*_frame` is mandatory, and intervals from different frames must never be compared

| frame | where | convention | conversion |
|---|---|---|---|
| **published ncRNA frame, 1-based inclusive** | `M5` (all 81 coordinate rows), `M6.template_interval_ncrna_frame`, `P02`/`P03`/`P05` observed features, T-R2a's 81 intervals (`ncRNA_stored_5to3_1based_inclusive`) | 5′→3′ along the published sequence | to the accepted frame **only** through a verified unique offset — three geometries, each tested per pair: `IDENTICAL_FRAMES` 11, `ACCEPTED_INSIDE_PUBLISHED` 22, `PUBLISHED_INSIDE_ACCEPTED` 10 |
| **M2/M10 hit frame** | `M2.nc_start`/`nc_end` | ⚠️ **`nc_extent_frame` reads `contig_1based_inclusive` on every row** | **Trust the column, not the release prose.** `HANDOFF_TASK_C.md` §2 says "window coordinates"; the arithmetic agrees with the column (worked case: locus `…:2057-3394:+`, `nc_end` 2032, `gap_bp` 24, 2032 + 24 + 1 = 2057 = `rt_start`) |
| **M1 contig frame** | `M1.contig_norm`, `win_start`/`win_end`, `rt_start`/`rt_end`/`rt_strand` | contig coordinates | window→contig needs `M1.win_start`/`win_end`; the release's reconstruction rule is `window_dna[nc_start − win_start : nc_end − win_start + 1]`, reverse-complemented on `−` |
| **S02 window frame, RNA 5′→3′** | `S02_s3_gate_rows.tsv` (`uncovered_5p`/`3p`) | window, oriented to the RNA | — |
| **V08 contig-projection frame** | `V08_s3_assessment_inputs.tsv` (`uncovered_contig_lo`/`hi`) | contig, **strand-agnostic naming** | — |
| **CM consensus-column frame, 1..clen** | `cm_features.a1a2_pairs`, `P03`, `P07`, the XIIIA module coordinates | one window per family | consensus↔alignment column via **`#=GC RF`**; consensus↔molecule via `cmalign` |
| **R-scape alignment-column frame** | every R-scape output | columns of that alignment | ⚠️ **R-scape reports ALIGNMENT columns.** A cmalign alignment of 600 members is **452 columns** for a clen-131 model. Looking a1/a2 up by consensus index without the `#=GC RF` map **silently returns a null** — this happened on Pilot B's first pass |
| **M11 frames** | `M11.coordinate_frame`, mandatory | 4 distinct frames occur in 8 rows | never compare across them |
| **deposited-structure frames** | `label_seq_id` / `auth_seq_id`, per entity and per chain | each deposit's own numbering | `P02`/`P03` map into the published ncRNA frame where a panel correspondence exists; **4 of the 11 parsed structures have none** |
| **plasmid pI frame** | the Se72 literature (GenBank **AF218051**, 4,053 bp) | plasmid nucleotide numbering | **unreconciled** with every frame above; the AF218051→oriented-ncRNA mapping is `NOT_EXTRACTED` |
| **construct / article frames** | the primary-literature ledger | `86msr-19`, `86msr-28` are **synthetic oligomer identifiers, not positions in native Eco1**; Eco1 RT **255–320 are protein positions**; **P1–P4 are author-named structure elements, not nucleotide numbers**; `rXn`/`dXn` follow the article's numbering of the resolved RNA–DNA product, not the genome | **never silently convert** |

### 3.3 Strand — the trap that inverts 46–47 % of rows

**122 of 259 published-extent placements (47.1 %) are recoverable only in reverse complement**
(Khan 74/161, Buffington 48/98), independently reproducing the brief's 46 % warning. A strand-naive
projection returns the reverse complement at a mirrored position **on exactly those rows**.
⛔ **`window_inverted` is NOT an orientation flag** — it marks a degenerate window storing no DNA.
Project by `geo_ncrna_strand` and verify by sequence equality.
Related: `M3.rna_seq` stores each RNA **on the strand the covariance model matched**, while
`M2.strand_relation` is that strand's relation to the RT gene, **not** the strand of the stored
string. In the one place this was tested directly, 273 of 273 sequences scored higher as stored than
reverse-complemented, by a median **+85.22 bits**, with every reverse-complement score below the
*lowest* forward score.

### 3.4 Transcript boundaries — the sentinel, and the one literature exception

`NATIVE_TRANSCRIPT_BOUNDARY = NEVER_MEASURED_FOR_ANY_RETRON` on all 175 M5 reference rows;
`M3.transcript_5p`/`transcript_3p` are **sentinels on all 23,133** RNAs, not blanks; `M6` carries
`transcript_boundary_basis = NO_RETRON_HAS_AN_EXPERIMENTALLY_MAPPED_TRANSCRIPT_BOUNDARY`.
That is **correct about the resource and false as a statement about the world**: retron **Se72** has
a measured native 5′ transcription start at **`pI:2119`** (graded `DIRECT`, from a 104-nt
fluorescent primer-extension product) and a ligatable free RNA **3′-OH at `pI:2595`**, in plasmid pI
coordinates of *S. enterica* ser. Enteritidis strain 2159.
**It cannot be transferred.** The panel's Se72 row (`M6.reference_id = 553`) is *S. enterica* ser.
Heidelberg str. RI-11-014588, declared subtype **V**, published ncRNA **271 nt**,
`has_sequenced_rtdna = no` — a different strain and a different sequence. The exact 3′ end is
`NOT_MEASURED`, and the ~500-nt Northern size estimate must **not** be converted into an extent
(`pI:2119 + 500 − 1` is not justified).
**Defensible wording:** *no accepted RNA and no reference in the 175-entry panel has a transcript
boundary mapped into its own frame; one native 5′ start and one free 3′-OH primer end have been
measured for retron Se72 in plasmid pI (AF218051) coordinates and are unreconciled with the panel
and with every accepted frame.*

---

## 4 · The M3 "cut extent" is a model cut, and it can be a *different* interval

`clen_defines_the_biological_rna = no` on **21/21** models. Two worked cases prove the point, and
they are the chapter's two instances of `extent_disagreement_at_shared_locus`:

| case | published extent | CM interval | overlap | consequence |
|---|---|---|---|---|
| **entry 888** (*Stenotrophomonas*, I-C1, `TypeIC1_IC2`) | `khan_888` 62668–62918 (+), **251 nt** | `ncrna_001` 62817–62941 (+), **125 nt**, score 36.5, E 2.2e-05 | **102 nt** (62817–62918) | the CM runs **23 nt past** the published 3′ end; the published extent reaches **149 nt further 5′**. Orientation excluded (both `+`, both UPSTREAM, gaps 52 and 29 bp consistent); a different candidate excluded. **127 nt of the measured template uncovered at the 5′ side** |
| **Ec48 / entry 488** (I-C… declared IV, `TypeIV`) | published ncRNA **186 nt**, template at ncRNA 8–167 (160 nt) | accepted `RNA_059178e04b465c8e237d`, **93 nt** = `TypeIV` clen exactly | **25 nt** (published 162–186 ≡ accepted 1–25, 100.0 %, E 1.63e-10) | the 93-mer extends **68 nt past** the published 3′ end; **161** published nt lie 5′ of it; **154 of 160** template nucleotides are **not annotated by the CM** (the annotation captures 3.8 % of the template). Yet the **entire** published ncRNA is present at 100.000 % identity, 0 gaps, E 1.99e-96 in accepted genomic contexts at **3 of 3** representative loci |

**One representative Ec48 locus, RT-oriented and 1-based, as the frame worked example:**
published ncRNA **240–425** (186) · experimental template **247–406** (160) · **accepted 93-nt CM
interval 401–493** · overlap **401–425** (25) · CM beyond the published 3′ end **426–493** (68) ·
published 5′ of the CM interval **240–400** (161) · template nucleotides inside the CM interval
**401–406** (6). The CM interval sits **25 bp** from the RT start on all three loci.

**So "absent from the accepted RNA population" and "absent from the accepted genomic population" are
different statements**, and Ec48 is the first case where they diverge. Both must be carried.

---

## 5 · Deposited structure: entry ≠ entity ≠ chain ≠ experimental construct

| level | n | with RNA | can support | **cannot** support |
|---|---:|---:|---|---|
| **ENTRY** metadata (RCSB full-text "retron", fetched 2026-11-24) | **52** | **38** | that resolved retron RNA structures exist, and how many | anything about a specific sequence or base pair |
| **ENTITY** records | **13** | 13 (**18** RNA entities) | the resolved RNA sequence and description, per entity | base pairs, 2′–5′ linkages, template geometry |
| **ATOM** coordinates | **11** | 11 (**713** pairs) | observed base pairs, modelled covalent 2′–5′ linkages, RNA:DNA hybrid extents | anything about an entry whose coordinates were never downloaded |

All 38 RNA-bearing entries are **EM**; all 5 X-ray entries in the set have **no** RNA entity; the 38
span **2022-08-31 → 2026-11-04** while the full 52 span 2016-05-04 → 2026-11-04.
⚠️ **25 of the 38 have entry metadata only**, and `P01_structure_rna_inventory.tsv`'s header claims
to be a census of RNA-bearing entries while listing **13 entries / 18 entities**.
⛔ **0 accepted M3 RNA is annotated from any deposit.**

**Chain is a fourth unit, and it is not interchangeable with entity or deposit.** Per-residue
atom-name typing over all 181 nucleic-acid chains gives **97 `RNA_ONLY` chains across 26 deposits
(17 retron)** and 84 `DNA_ONLY`; **18 deposits model their RNA as more than one RNA chain**, so a
one-chain-per-molecule assumption is wrong for most of this set. Two join traps: a ribose-bearing
**ligand** (ATP/GTP) is not an RNA chain, and `chains.tsv` can carry an RCSB label asym id that does
not correspond to a PDB-format file's own chain letters — a `pdb_asym_id`-first lookup typed 8QBM
chain P, a 309-residue protein, as 61 ribose residues. Look up `auth_asym_id` first.

**Experimental construct is a fifth unit.** The engineered Eco1 filaments (8QBK/8QBL/8QBM) supplied
a2 as a **separate engineered 14-nt oligonucleotide**, so their duplex register is intermolecular by
construction; those 16 chains are `NOT_COMPARABLE`, never "low-scoring". Every retron deposit here is
a protein-bound **post-synthesis** complex, not a free precursor, and 9I2G/9S1F used an AlphaFold
starting model for cryo-EM fitting.

**The structural unit trap, stated as a rule.** For the native-context predicted-vs-observed
comparison, the **per-chain** median sensitivity is **92.86 %** (36 chains, 14 deposits) and the
**per-deposit** median is **83.93 %** (median of 14 per-deposit medians). Both are correct; they are
different measurements. And the chains are not balanced across systems — **Retron-Eco8 contributes
20 of the 36** — so the median is carried by two systems.
⛔ **B06 and P01/P02 use different geometric pair criteria and different frames and are not mergeable
as computed**: B06 requires purine N1 / pyrimidine N3 at 2.5–3.3 Å **and** C1′–C1′ 9.0–11.5 Å with
|i−j| ≥ 3; P02 requires glycosidic-edge N–N ≤ 3.5 Å, C1′–C1′ 8.0–11.5 Å, ≥ 2 polar contacts ≤ 3.6 Å
and base-plane normals within 40°. **Carry two rows per structural claim.**
⚠️ **`Retron-Eco8` is a recorded name collision**, flagged
`NAME_COLLISION_REFUTED_BY_SEQUENCE_DO_NOT_MERGE`: the deposited sense (`P0DV59`, Mestre Node 747,
`WP_053898075.1`, I-B2, **374 aa**) against `traced_systems.tsv`'s sense (Buffington **NRT-46**,
**319 aa**) at **30.05 % identity over 49.2 % of the chain**. Say which sense.

---

## 6 · Reconciled denominators — the figures that must never be merged

### 6.1 The "6x" family

| figure | exact definition | where |
|---:|---|---|
| **68** | CM-**invisible** gold retron ncRNAs used as positives in the discrimination benchmark (`cache/r3_test_Aprime.fasta`, tier A′) | EXP-5 / phase 3–4 |
| **69** | published panel references with **no reported hit from ANY** of the 21 models (= 175 − 106 any-model recognitions); splits 40 `NOT_MODELLED` + 27 `MISSED_DESPITE_A_MODEL` + 2 `UNRESOLVED` | release / `P10` |
| **86** | published references with no **retron-family** recognition (= 175 − 89) | derived from `A11` |
| **67** | **constructs** (not entries) with no reported hit | `A11`, construct unit |
| **64** | CM-gap published molecules in the V5 genome-ranking arm | `NEGATIVE_RESULT.md` |
| **58 / 68** | gold molecules **reachable** inside the phase-4 scan window (ceiling 0.853) | phase 4 |

### 6.2 Recognition and recovery

| figure | unit and filter |
|---:|---|
| **106** / 104 | any-model recognition, entry / construct unit, default `-Z` — **superseded as a retron figure** |
| **89** / 87 | **retron-family** recognition, entry / construct unit, default `-Z` |
| 81 / — | retron-family recognition at `-Z 5.7 Mb` (construct unit); **6 entries lose their hit on database size alone** |
| **17** | entries recognised **only** by an outgroup model |
| 84 / 111 | recognition where the declared subtype has a model (entry unit) — **unchanged by the outgroup split**, because outgroup-only recognition in that stratum is zero |
| **7** | systems with an established genomic search opportunity — a **case series**, 5 of 7 with a retron-model hit, **none a verified native system** |

### 6.3 Containment

| figure | unit | status |
|---:|---|---|
| **4 of 36** references falsified (30 contain, 2 V08 multi-placement artefacts) | **reference system** | ✅ the defensible statement |
| 33 / 37 | recovered record (1 duplicate: ref 1450) | row-level; **not a rate** |
| 32 / 39 | assessment row (3 duplicates: 376, 1450, 1731) | row-level; **not a rate**, and self-contradicted on 2 references |
| 2 of 37 | retron-model recovered records falsified | correct at its own unit |
| 36 / 175 = 20.6 % | testable references (30 unambiguous / 2 alternative projection / 4 failures / 139 untestable) | `M6.containment_class_v0_1_1` |

### 6.4 The ten circulating S-3 denominators, reconciled

`244 / 159 / 39 / 120 / 68 / 32 / 2,024 / 174 / 1,718 / 81` were all in circulation as "the" S-3
population. Resolved in `S01_s3_denominators.tsv`: **`244` is not a count of extents and is not
re-derivable on accepted inputs**; **280** is the correct ceiling; **175 recovered records = 144
published entries** is the eligible population (Khan 95 + Buffington 80). Placement: Khan **161 of
162** published extents place exactly (the one miss is a known single-nucleotide strain difference at
terminal 64); Buffington **93 of 103**.

### 6.5 Template labels and representations

| figure | unit and filter |
|---:|---|
| **81** | references with a measured RT-DNA template interval (of 175) |
| **42** | accepted RNAs with a verified unique projection (over 43 (RNA, reference) pairs) |
| **39** | accepted RNAs with **complete containment** — the supervisory ceiling |
| **3** | partial containment (ref 1391 at 50.3 %; refs 1914 and 1840 at 94.7 % and 92.6 %) |
| **32** | the **superseded** figure — the `PUBLISHED_INSIDE_ACCEPTED` geometry was not projected (29 of the 32 are complete, 3 partial) |
| **17,323** | accepted RNAs with an exact-RNA pooled RiNALMo vector (74.88 %) |
| **16,357** | accepted RNAs with an RNAfold exact-sequence fold — **the same 16,357** also carry the tier, the presence flags and the family window, so those five rows add **no** coverage to one another |
| **10,549** | accepted RNAs reached by a region **token** embedding — of which **5,258 are reverse complement inside their region** |
| **17,328** | accepted RNAs with **any embedding** (10,544 both + 6,779 pooled-only + 5 token-only) |
| **5,662** | accepted RNAs with **nothing at all** — no embedding **and** no fold |
| **143** | ⚠️ accepted RNAs with a fold but **no** embedding — the reason 17,328 + 5,662 ≠ 23,133 (they sum to 22,990). **State which union is meant** |
| **5,185** | accepted RNAs reached by the `v3c` store, which embeds the **CM hit span** (~152 nt) — a **different extent**, kept apart and never added to the other three |
| **93** | accepted RNAs reached by the reference bridge (`M6.matched_rna_id`) |
| **4 / 0** | references with a resolved deposited structure / accepted RNAs annotated from a deposit |

### 6.6 Covariation — the unit is the alignment arm

| figure | unit |
|---:|---|
| 600 / 284 / 353 / 600 | accepted RNAs per Pilot B family alignment (`rscape_nseq`) |
| 452 / 430 / 356 / 763 | **alignment columns** of those same alignments (`rscape_alen`) for clen 131 / 155 / 137 / 229 |
| 13 / 11 / 6 / 14 | a1/a2 **base pairs** per family, all significant |
| 186 | sequences in the decisive `TypeIA_IIAI` LC@0.50 covariation arm |
| **120** | ⚠️ sequences in the *conserved-block* arm of the same family, design and threshold — `N_ARM = 120` with a **seeded random subsample**, so it is a 120-member subset of the 186 and **no membership crosswalk exists** |
| 67 | annotated pairs tested per `TypeXIIIA_firmi` run, in **model consensus positions 1–197** |
| 273 / 47 | distinct sequences in populations B / A; the two sets share **no** sequence |
| 929 in **98 helices** | significant pairs across the ladder — **not 929 independent tests**, and `-s` E-values are already multiple-test corrected (the expected false-positive count is **≤ ~1**, not 0.05 × 929) |

---

## 7 · Joins: safe, conditional, forbidden

**Safe (0 orphans, receipted — 14 foreign-key tests, 0 duplicate PKs; 10/10 namespace checks):**
`M2.physical_locus_key → M1` · `M2.rna_id → M3` · `M2.combination_id → M4` · `M2.rt_seq_hash → M1` ·
`M4.rna_id → M3` · `M4.rt_seq_hash → M1` · `M2/M10/M11 model → M7.cm_name` ·
`M5/M11 reference_id → M6` · `M10` entity-row keys → M1/M2/M3 · `M11.accepted_rna_id → M3.rna_id` ·
`M11.m2_locus_candidate_id → M2` · `M11.m1_physical_locus_key → M1`.

**Conditionally safe — read the type column first:**
`M5.value → M3.rna_id` only where `value_kind == 'ACCEPTED_RNA_ID_not_coordinates'` (95 of 175
CM-interval rows; the other 80 hold the sentinel `no_accepted_counterpart`; all 95 verified) ·
`M11.contig_accession → M1.contig_norm` only where
`locus_identifier_namespace == 'M1_physical_locus_key'` · `M10.nc_start`/`nc_end` → contig
coordinates needs `M1.win_start`/`win_end`.

**Forbidden:**
`M11.source_local_ncrna_id` → anything (a historical per-record label, `ncrna_001`, **verified absent
from `M2.locus_candidate_id`**) · `M11.population_description` → anything (prose, not an identifier) ·
`M8` → M1/M2/M3/M4 (`per_entity_membership_links_provided_in_this_release = no` on **all 12** rows;
recoverable from source for 8 of 12 but must be rebuilt first) · `M9` → any entity table (an authored
vocabulary over feature types) · M11's reference-488 rows → the 948 Ec48 loci (propagation forbidden) ·
M5's four interval classes → each other (never merged, by policy) · M6's containment counts → a single
`CONTAINS` bucket (**quote 30 + 2 separately, never the pooled 32**).

**Empty foreign keys are typed, not unknown.** `accepted_rna_id_status`, `cm_candidate_id_namespace`
and `locus_identifier_namespace` say, for every M11 row, whether a key resolves, is genuinely absent,
or is deliberately non-joinable. The same holds for M10's three aggregate rows, whose entity keys are
empty because an aggregate has no single entity.

---

## 8 · Writing rules adopted for the chapter

1. **Name the unit in the same sentence as the number**, and for any headline give a second,
   de-redundancy unit beside it.
2. **Quote containment and recovery at the reference unit**, with the row count in an adjacent
   column and the duplicate count stated.
3. **Four interval classes stay in four columns**, each with its own `*_frame` and strand, never
   merged, averaged or used to overwrite one another; `transcript_5p`/`transcript_3p` ship
   permanently as `NOT_MEASURED` so no consumer can mistake any of the other three for a transcript
   end.
4. **`CONTAINS` is always emitted with its slack** (median 57 nt 5′ and 15 nt 3′; zero slack at both
   ends on **0 of 37**), because containment with slack constrains nothing.
5. **A containment failure is graded, not binary** — `FAILS_MARGINAL` (≤ 10 nt uncovered on one
   side) apart from `FAILS_SUBSTANTIAL` (> 10 nt, or < 0.8 of the template contained).
6. **Multi-placement is visible**: one row per projection, aggregated to the reference unit for any
   reported figure, with `placement_ambiguous`, `n_projections` and `max_projection_distance_bp`.
7. **Prediction-versus-prediction stays labelled.** The 29.71 % gate and the 0.9482 median Jaccard
   are reproducibility statistics between two computational methods and may never be presented as
   accuracy; the 68/68 published-extent control ships with
   `information_content = ZERO_TRUE_BY_CONSTRUCTION`.
8. **No propagation.** A boundary conclusion reached for one reference is recorded on that reference
   only.
9. **Report `eff_nseq` beside every family-level covariation result**, and do not use
   `eff_nseq ≤ 1.1` as an exclusion criterion for a test whose power was measured.
10. **Say which `Retron-Eco8`**, and which structural evidence level (entry / entity / chain /
    construct), every time.
