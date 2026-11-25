# Task A — scientific revision and PNG figure integration

**Draft. Do not merge without review.** Base `main` (`0fa616e`) ← head
`task-a/png-previews-2026-11-25`.

Revises `RT_MOLECULAR_CHARACTERIZATION.tex` against the authoritative Task A evidence on
Borg and integrates six figures as PNG. **No accepted research source, extract, register,
plotting script or figure export was modified. No new analysis was run.** The chapter was
revised in place; nothing was restructured.

## The correction that matters most

The chapter stated that the retron references *"formed a clade in all ten"* trees. That
result (`N.P1.5`) is the **declared sensitivity test with the single retroviral reference
pruned**, and the register requires the unpruned result to be reported alongside it:
clade in 4 of 5 under one reference composition and **0 of 5** under the other, obstructed
in 5 of 5 by the lone MMLV sequence, which falls inside the retron group. As written, the
chapter overstated topological robustness. Both results are now reported, with the cause
named and the consequence stated — an orientation *set*, not a single outgroup, is needed.

## Other corrections (19 in total, each traced to a source)

- **Catalytic conservation was quoted against the wrong denominator.** 0.9992 and 0.9953
  are **per-match-state** measures over 67,891 and 67,826 (`N.RT.6`/`N.RT.7`), not the
  67,821 proteins assessable at *both* positions (`N.RT.1`).
- **The 30%-identity clustering was credited to the preceding chapter**, which performs no
  clustering at all — zero mentions. It is MMseqs2 18.8cc5c `linclust --min-seq-id 0.30`,
  now introduced here with its method.
- **Two Ec86 constructs were merged under one citation.** 230–320 is Inouye 1999
  (domain-exchange constructs, per `FDA10`); 255–320 is Inouye 2004 (binding).
- **An unsourced "28-nucleotide" substrate length was removed** — it appears in no
  register, extract or ledger row in the estate.
- **The ESM-C count of 32,879 was flagged "provenance unverified"; it is verifiable.**
  `FDA09` is on Borg and the four eligibility views partition the population exactly. The
  caveat is discharged and the cluster-coverage gap added.

## Accepted findings restored

The catalytic-variant record audit (0 of 10 clusters defective, with its 10-of-150
qualifier); the full six-family TM ladder and the central negative it carries — every RT
family tested shares the core fold at TM ≥ 0.65, so the core establishes *reverse
transcriptase* and cannot establish *retron*; EGxxD medians for all three fusion types
(type XI at **211** was missing, and the claim is that position separates the types);
DUF3800 module incompleteness (56 of 221) and the PF12686 root cause; effector folds as
**type**-associated rather than lineage-associated; and the 85.87 % Gate-0 asymmetry in
our own reference arm.

## Figures

Six PNGs replace the "Approved scientific figure pending" boxes — `FA-02`, `FA-03`,
`FA-08`, `FA-11`, `FA-17`, `FA-18`. **All labels and captions preserved**; captions
expanded to state the counting unit, the denominator and what the evidence does **not**
establish. PNG only, no PDF conversion; 335–495 dpi at `width=\textwidth`.

`FA-01` is deliberately **not** placed — every number it draws is already in
`tab:rtmol:tiers-views`. The asset ships and a ready-to-paste block sits in a comment at
the intended location.

**Three label-collision defects inherited from the Stage 4 previews** (`FA-02`, `FA-08`,
`FA-18`) are reported, not patched, because repairing them means editing accepted
plotting resources. `FA-02`'s overprinted text is the conservation values themselves —
both now appear in the prose and the caption, so no information is lost.

## Not changed

`Thesis.tex` (Task A already included at line 296) · `References.bib` (shared; 21
duplicate keys recorded, `mestre2020`'s six records verified identical so the key is safe
to cite) · every database, Task B and Task C file.

## Validation

6/6 figure paths exist · 32 labels, all unique · cross-chapter targets resolve in the
included database chapter · 6 citation keys all defined · braces balanced · environments
and `tabularx` column counts all match · 166 numeric tokens audited.

**No LaTeX toolchain exists on Borg**, so the chapter was **not compiled**. First compile
should happen in Overleaf.

## Review these first

`writing_notes/task_a_review/TASK_A_SCIENTIFIC_REVIEW_AND_CHANGES.md` — the source-linked
log, and **seven open questions** that need your decision, including whether I may fix the
three figure label collisions and whether to dedupe `mestre2020`.
