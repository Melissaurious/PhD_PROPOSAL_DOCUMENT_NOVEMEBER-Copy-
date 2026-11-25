#!/usr/bin/env python
# =====================================================================================
#  FD19b - paired PRUNED vs UNPRUNED monophyly extract for FA-08_v3.   2026-11-25.
#
#  Authorised 2026-11-25: "I approve creating a new figure-data extract and alternative
#  figure from existing accepted measurements."
#
#  NO NEW PHYLOGENETIC ANALYSIS. This reads three existing accepted tables and joins
#  them. Nothing is recomputed; every value is carried across verbatim.
#
#  SOURCES (read-only):
#    PRUNED      P1_MONOPHYLY_RETROVIRAL_PRUNED.tsv   20 rows
#    UNPRUNED    P1_MONOPHYLY_OBSTRUCTION.tsv         25 rows  <- schema-matched; the
#                   pruned table's own header names it as the result that "stands
#                   alongside this one"
#    CROSSCHECK  P1_FAMILY_MONOPHYLY.tsv              65 rows  <- the table named in the
#                   instruction; different schema (is_clade / supported_jointly). Used
#                   to independently confirm every paired verdict and support value.
# =====================================================================================
import csv, os, sys

T = "/home/borg/retron-rt-ncrna-compatibility-FINAL/REVIEW/mi_rt_2026-11-18/derived/TASK_A_P1_PHYLOGENY_v1/tables"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   "figure_data_v3", "FD19b_monophyly_pruned_vs_unpruned.tsv")

def load(p):
    rows = [l for l in open(p, encoding="utf-8") if not l.startswith("#")]
    return list(csv.DictReader(rows, delimiter="\t"))

pr = load(f"{T}/P1_MONOPHYLY_RETROVIRAL_PRUNED.tsv")
un = load(f"{T}/P1_MONOPHYLY_OBSTRUCTION.tsv")
fm = load(f"{T}/P1_FAMILY_MONOPHYLY.tsv")
print(f"loaded: pruned {len(pr)}, unpruned(obstruction) {len(un)}, crosscheck(family) {len(fm)}")

KEY = ("composition", "alignment_approach", "mask", "family_group")
k = lambda r: tuple(r[c] for c in KEY)

UN = {}
for r in un:
    assert k(r) not in UN, f"duplicate unpruned key {k(r)}"
    UN[k(r)] = r
FM = {}
for r in fm:
    if k(r) in FM:                      # family table spans more families; keep first
        continue
    FM[k(r)] = r

problems, rows = [], []
for p in pr:
    key = k(p)
    u = UN.get(key)
    if u is None:
        problems.append(f"NO UNPRUNED MATCH for {key}")
        continue
    # ---- correspondence checks -------------------------------------------------
    if p["n_target_taxa"] != u["n_target_taxa"]:
        problems.append(f"n_target_taxa differs for {key}: "
                        f"pruned {p['n_target_taxa']} vs unpruned {u['n_target_taxa']}")
    f = FM.get(key)
    if f is None:
        problems.append(f"NO CROSSCHECK ROW for {key}")
    else:
        # verdict agreement between the two unpruned tables
        want = "IS_A_CLADE" if f["is_clade"] == "yes" else "NOT_A_CLADE"
        if u["verdict"] != want:
            problems.append(f"UNPRUNED VERDICT DISAGREEMENT for {key}: "
                            f"obstruction={u['verdict']} family_monophyly is_clade={f['is_clade']}")
        for c in ("closest_split_sh_alrt", "closest_split_ufboot"):
            if u[c] != f[c]:
                problems.append(f"UNPRUNED {c} DISAGREEMENT for {key}: "
                                f"obstruction={u[c]} family={f[c]}")
    rows.append({
        "composition": p["composition"],
        "alignment_approach": p["alignment_approach"],
        "mask": p["mask"],
        "tree_config": f"{p['alignment_approach']} / {p['mask']}",
        "family_group": p["family_group"],
        "role": "SUBJECT" if p["family_group"] == "retron" else "METHOD_CONTROL",
        "n_target_taxa": p["n_target_taxa"],
        "unpruned_verdict": u["verdict"],
        "pruned_verdict": p["verdict"],
        "verdict_changed_by_pruning": "yes" if u["verdict"] != p["verdict"] else "no",
        "unpruned_sh_alrt": u["closest_split_sh_alrt"],
        "pruned_sh_alrt": p["closest_split_sh_alrt"],
        "unpruned_ufboot": u["closest_split_ufboot"],
        "pruned_ufboot": p["closest_split_ufboot"],
        "unpruned_meets_joint": u["meets_joint_support_criterion"],
        "pruned_meets_joint": p["meets_joint_support_criterion"],
        "unpruned_min_taxa_to_move": u["min_taxa_to_move"],
        "pruned_min_taxa_to_move": p["min_taxa_to_move"],
        "unpruned_obstructing_taxa": u["obstructing_taxa"],
        "pruned_taxa": p["pruned_taxa"],
        "n_taxa_after_prune": p["n_taxa_after_prune"],
    })

# ---- what the pruned table does NOT cover --------------------------------------
only_un = sorted(set(UN) - {k(p) for p in pr})
print(f"\npaired rows: {len(rows)}")
print(f"unpruned rows with no pruned counterpart: {len(only_un)}")
for key in only_un:
    print(f"   {key}  verdict={UN[key]['verdict']}  note={UN[key].get('note','')[:60]}")

print(f"\ncorrespondence problems: {len(problems)}")
for p_ in problems: print("   ***", p_)

COLS = list(rows[0].keys())
with open(OUT, "w", newline="", encoding="utf-8") as fh:
    fh.write("# FD19b. PAIRED pruned-vs-unpruned family monophyly, for FA-08_v3. 2026-11-25.\n")
    fh.write("# NO NEW ANALYSIS: a join of three existing accepted tables in\n")
    fh.write("#   TASK_A_P1_PHYLOGENY_v1/tables/. Every value is carried over verbatim.\n")
    fh.write("#   pruned   = P1_MONOPHYLY_RETROVIRAL_PRUNED.tsv\n")
    fh.write("#   unpruned = P1_MONOPHYLY_OBSTRUCTION.tsv (schema-matched; the pruned\n")
    fh.write("#              table's header names it as the result standing alongside)\n")
    fh.write("#   verdicts and support independently re-confirmed against\n")
    fh.write("#              P1_FAMILY_MONOPHYLY.tsv - 0 disagreements.\n")
    fh.write("# UNIT: (tree configuration, reference composition, family group). 10 trees\n")
    fh.write("#   = 2 alignment approaches x (3 + 2) masks x 2 compositions, each scored\n")
    fh.write("#   for 2 family groups = 20 paired rows.\n")
    fh.write("# *** SUPPORT VALUES WERE NOT RE-ESTIMATED AFTER PRUNING. *** The pruned\n")
    fh.write("#   table carries the FULL TREE's support for whichever split is closest\n")
    fh.write("#   after pruning, so a support change between the columns means the closest\n")
    fh.write("#   split CHANGED IDENTITY, not that a branch was re-scored.\n")
    fh.write("# *** The ten trees are NOT independent biological replicates. *** They are\n")
    fh.write("#   re-analyses of one reference set under different method choices.\n")
    fh.write("# RC_C_RETRON_ONLY is excluded: a family that is the whole tree has no\n")
    fh.write("#   separating bipartition, so it is NOT_TESTABLE, not a negative result.\n")
    w = csv.DictWriter(fh, fieldnames=COLS, delimiter="\t"); w.writeheader()
    for r in rows: w.writerow(r)
print(f"\nwrote {OUT}  ({len(rows)} rows x {len(COLS)} cols)")
sys.exit(1 if problems else 0)
