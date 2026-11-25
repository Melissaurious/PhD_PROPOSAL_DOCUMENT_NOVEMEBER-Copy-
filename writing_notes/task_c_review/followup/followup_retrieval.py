#!/usr/bin/env python
"""Centroid-conditional and RT-unit-weighted retrieval, from saved per-query AUCs.

Implements FOLLOWUP_PRESPECIFICATION.md exactly. Exploratory, not confirmatory.
READ-ONLY on every source. Writes only under writing_notes/task_c_review/followup/.

No model is retrained and no distance matrix is read: every quantity is a function
of AUC values already on disk. Candidate-level scores do not exist on disk, so this
is a per-query conditional analysis, NOT score-level residualization (pre-spec 0).
"""
import csv, sys, os, json
from collections import defaultdict
import numpy as np

CO   = "/home/borg/retron-rt-ncrna-compatibility/rt_ncrna_coevolution_2026-11-04"
MI   = "/home/borg/retron-rt-ncrna-compatibility-FINAL/REVIEW/molecular_identity_2026-11-18"
ANN  = f"{CO}/data/pairs_rt50_nc80_annotated.tsv"
PQ   = f"{CO}/data/C06_per_query_auc.tsv"
PUB  = f"{CO}/tables/C06_retrieval_auc.tsv"
COMP = f"{CO}/tables/C03_components.tsv"
V59  = f"{MI}/tables/V59_rankshift_labels.tsv"
OUT  = os.path.dirname(os.path.abspath(__file__))

RANKS = ["tax_genus","tax_family","tax_order","tax_class","tax_phylum"]
SCORES = ["random","taxonomy","knn_congruence","knn_length","knn_gc","centroid","knn_kmer"]
PLACEHOLDER = {"","uncultured","candidatus","candidate","unclassified","unknown","na",
               "none","null","bacterium","metagenome","environmental samples",
               "incertae sedis","unidentified","nan","-","u"}
SEED, B = 20261125, 10000

def tsv(p):
    with open(p, newline="") as fh: return list(csv.DictReader(fh, delimiter="\t"))
def fl(x):
    try: return float(x)
    except (TypeError, ValueError): return None

# ------------------------------------------------------------------ population
ann = tsv(ANN)
assert len(ann) == 8350, f"annotated pairs {len(ann)}, expected 8350"

rs = tsv(V59)
v59_cross = {r["label"].strip().lower() for r in rs if (fl(r.get("n_cross_row")) or 0) > 0}
higher = {str(r[k]).strip() for r in ann for k in RANKS[1:] if str(r.get(k,"")).strip()}
local_cross = set()
for r in ann:
    g = str(r.get("tax_genus") or "").strip()
    if not g or g not in higher: continue
    if not any(str(r.get(k) or "").strip() == g for k in RANKS[1:]):
        local_cross.add(g.lower())
INVALID = PLACEHOLDER | v59_cross | local_cross
def valid(g):
    g = str(g or "").strip()
    return g != "" and g.lower() not in INVALID

seen, gmap, vmap = set(), {}, {}          # first row per key, in file order (as c06 does)
for r in ann:
    k = (r["nc_detection_model"], r["ncrna_rep_sha"])
    if k in seen: continue
    seen.add(k)
    g = str(r.get("tax_genus") or "").strip()
    gmap[k] = g
    vmap[k] = g if valid(g) else ""

pq = tsv(PQ)
sg = [r for r in pq if r["pool"] == "same_genus"]
for r in sg:
    k = (r["nc_detection_model"], r["ncrna_unit"])
    r["q_genus"] = gmap.get(k, "__KEY_NOT_FOUND__")
    r["q_genus_valid"] = vmap.get(k, "")
bad_join = sum(1 for r in sg if r["q_genus"] in ("", "__KEY_NOT_FOUND__"))
assert bad_join == 0, f"GATE FAIL: {bad_join} same_genus queries with no/blank genus key"

val = [r for r in sg if r["q_genus_valid"] != ""]
n_blocks = len({r["q_genus_valid"] for r in val})
print(f"population: {len(sg)} shipped -> {len(val)} validated, {n_blocks} genus blocks")
assert len(val) == 1520 and n_blocks == 109, "GATE FAIL: validated population"

# ------------------------------------------------- GATE: reproduce published cells
def qw(rows, sc):
    v = [fl(r.get("auc_"+sc)) for r in rows]; v = [x for x in v if x is not None]
    return float(np.mean(v)) if v else None
def uw(rows, sc):
    d = defaultdict(list)
    for r in rows:
        a = fl(r.get("auc_"+sc))
        if a is not None: d[r["rt_unit"]].append(a)
    return (float(np.mean([np.mean(v) for v in d.values()])), len(d)) if d else (None, 0)

fails = []
for p in [r for r in tsv(PUB) if r["pool"] == "same_genus"]:
    rows = [r for r in sg if r["nc_detection_model"] == p["nc_detection_model"]]
    sc = p["score"]
    nq = sum(1 for r in rows if fl(r.get("auc_"+sc)) is not None)
    a, (u, nu) = qw(rows, sc), uw(rows, sc)
    if (nq != int(p["n_queries"]) or abs(round(a,4) - float(p["auc"])) > 1e-4
            or abs(round(u,4) - float(p["auc_by_rt_unit"])) > 1e-4):
        fails.append((p["nc_detection_model"], sc, nq, p["n_queries"],
                      round(a,4), p["auc"], round(u,4), p["auc_by_rt_unit"]))
assert not fails, "GATE FAIL: published cells not reproduced:\n" + "\n".join(map(str, fails))
print(f"gate: reproduced {len([r for r in tsv(PUB) if r['pool']=='same_genus'])} "
      f"published same_genus cells (auc and auc_by_rt_unit) to 1e-4")

# ------------------------------------------------------------------- blocking
comp = {}
for r in tsv(COMP):
    comp[(r["nc_detection_model"], r["rt_unit"], r["ncrna_unit"])] = r.get("blk_seq_both","")
def block_of(r, kind):
    if kind == "rt_unit": return r["rt_unit"]
    if kind == "family":  return r["nc_detection_model"]
    c = comp.get((r["nc_detection_model"], r["rt_unit"], r["ncrna_unit"]))
    return f"{r['nc_detection_model']}::{c}" if c not in (None, "") else None

def boot(rows, stat, kind, B=B, seed=SEED):
    """Average the per-query statistic within block, then resample blocks."""
    d = defaultdict(list)
    for r in rows:
        v = stat(r)
        if v is None: continue
        b = block_of(r, kind)
        if b is None: continue
        d[b].append(v)
    keys = list(d)
    if len(keys) < 2: return None, None, None, len(keys)
    m = np.array([np.mean(d[k]) for k in keys])
    rng = np.random.default_rng(seed)
    idx = rng.integers(0, len(m), size=(B, len(m)))
    bs = m[idx].mean(axis=1)
    return float(m.mean()), float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5)), len(keys)

# =================================================== ESTIMATOR C: unit-weighted
print("\n" + "="*78 + "\nESTIMATOR C - RT-unit-weighted retrieval, validated population\n" + "="*78)
rows_C = []
uw_rand, n_units = uw(val, "random")
qw_rand = qw(val, "random")
print(f"RT units among retained queries: {n_units}   queries: {len(val)}   "
      f"queries/unit: {len(val)/n_units:.2f}")
print(f"\n{'score':18s} {'query-wt':>9s} {'margin':>8s} | {'unit-wt':>9s} {'margin':>8s} "
      f"{'95% CI (unit)':>22s}")
for sc in SCORES:
    a = qw(val, sc); u, nu = uw(val, sc)
    est, lo, hi, nb = boot(val, lambda r, s=sc: fl(r.get("auc_"+s)), "rt_unit")
    print(f"{sc:18s} {a:9.4f} {a-qw_rand:+8.4f} | {u:9.4f} {u-uw_rand:+8.4f} "
          f"{'['+format(lo,'.4f')+', '+format(hi,'.4f')+']':>22s}")
    rows_C.append(dict(score=sc, n_queries=len(val), n_rt_units=nu,
                       auc_query_weighted=round(a,4), margin_query_weighted=round(a-qw_rand,4),
                       auc_unit_weighted=round(u,4), margin_unit_weighted=round(u-uw_rand,4),
                       unit_ci_lo=round(lo,4), unit_ci_hi=round(hi,4)))
print(f"\nrandom baselines: query-weighted {qw_rand:.4f}, unit-weighted {uw_rand:.4f}")

# ============================================ ESTIMATOR A: paired per-query contrast
print("\n" + "="*78 + "\nESTIMATOR A - paired per-query contrast, congruence vs centroid\n" + "="*78)
def dcc(r):
    a, b = fl(r.get("auc_knn_congruence")), fl(r.get("auc_centroid"))
    return None if (a is None or b is None) else a - b
ds = [dcc(r) for r in val]; ds = [d for d in ds if d is not None]
w = sum(1 for d in ds if d > 0); l = sum(1 for d in ds if d < 0); t = len(ds)-w-l
print(f"queries with both scores: {len(ds)}   mean delta = {np.mean(ds):+.4f}")
print(f"  congruence better: {w} ({100*w/len(ds):.1f} %)   centroid better: {l} "
      f"({100*l/len(ds):.1f} %)   tied: {t} ({100*t/len(ds):.1f} %)")
rows_A = []
for kind in ("rt_unit", "component", "family"):
    est, lo, hi, nb = boot(val, dcc, kind)
    print(f"  blocked by {kind:10s} n_blocks={nb:5d}  mean {est:+.4f}  95% CI [{lo:+.4f}, {hi:+.4f}]"
          f"   {'excludes 0' if (lo>0 or hi<0) else 'includes 0'}")
    rows_A.append(dict(blocking=kind, n_blocks=nb, mean_delta=round(est,4),
                       ci_lo=round(lo,4), ci_hi=round(hi,4),
                       excludes_zero=bool(lo>0 or hi<0)))

# ======================================== ESTIMATOR B: centroid-conditional strata
print("\n" + "="*78 + "\nESTIMATOR B - congruence where the centroid control fails\n" + "="*78)
def stratum(r):
    c = fl(r.get("auc_centroid"))
    if c is None: return None
    return "C-low" if c <= 0.5 else ("C-mid" if c < 0.75 else "C-high")
rows_B = []
print(f"{'stratum':9s} {'n':>5s} {'units':>6s} | {'centroid':>9s} {'random':>8s} "
      f"{'congruence':>11s} | {'cong - rand':>12s} {'95% CI':>22s}")
for st in ("C-low", "C-mid", "C-high"):
    sub = [r for r in val if stratum(r) == st]
    if not sub: continue
    def dcr(r):
        a, b = fl(r.get("auc_knn_congruence")), fl(r.get("auc_random"))
        return None if (a is None or b is None) else a - b
    est, lo, hi, nb = boot(sub, dcr, "rt_unit")
    c_, r_, g_ = qw(sub,"centroid"), qw(sub,"random"), qw(sub,"knn_congruence")
    print(f"{st:9s} {len(sub):5d} {nb:6d} | {c_:9.4f} {r_:8.4f} {g_:11.4f} | "
          f"{est:+12.4f} {'['+format(lo,'+.4f')+', '+format(hi,'+.4f')+']':>22s}"
          f"  {'*' if (lo>0 or hi<0) else ''}")
    rec = dict(stratum=st, n_queries=len(sub), n_rt_units=nb,
               auc_centroid=round(c_,4), auc_random=round(r_,4),
               auc_congruence=round(g_,4), cong_minus_random=round(est,4),
               ci_lo=round(lo,4), ci_hi=round(hi,4), excludes_zero=bool(lo>0 or hi<0))
    for kind in ("component","family"):
        e2,l2,h2,n2 = boot(sub, dcr, kind)
        rec[f"ci_lo_{kind}"], rec[f"ci_hi_{kind}"], rec[f"n_blocks_{kind}"] = \
            (round(l2,4), round(h2,4), n2) if e2 is not None else (None,None,n2)
    rows_B.append(rec)
print("\n  negative control: `random` must sit near 0.5 in every stratum (column 'random').")
print("  sensitivity CIs (component- and family-blocked) are written to the TSV.")

# ============================ SECTION 3.1: label correction vs population selection
print("\n" + "="*78 + "\nGENUS VALIDATION - selection or score change?\n" + "="*78)
rem = [r for r in sg if r["q_genus_valid"] == ""]
print(f"retained {len(val)}   removed {len(rem)}   (scores are never recomputed, so any")
print("change in the pooled figure is population selection by construction)")
print(f"\n{'score':18s} {'shipped':>8s} {'retained':>9s} {'removed':>8s} {'ret-rem':>9s}")
rows_S = []
for sc in SCORES:
    a_s, a_v, a_r = qw(sg, sc), qw(val, sc), qw(rem, sc)
    print(f"{sc:18s} {a_s:8.4f} {a_v:9.4f} {a_r:8.4f} {a_v-a_r:+9.4f}")
    rows_S.append(dict(score=sc, auc_shipped=round(a_s,4), auc_retained=round(a_v,4),
                       auc_removed=round(a_r,4), retained_minus_removed=round(a_v-a_r,4)))

# ------------------------------------------------------------------- write out
def c(x): return str(x if x is not None else "").replace("\t"," ").replace("\n"," ").replace('"',"'")
def write(name, rows):
    if not rows: return
    cols = list(rows[0].keys())
    with open(os.path.join(OUT, name), "w") as fh:
        fh.write("\t".join(cols)+"\n")
        for r in rows: fh.write("\t".join(c(r.get(k)) for k in cols)+"\n")
    print(f"  wrote {name} ({len(rows)} rows)")
print()
write("FOLLOWUP_C_unit_weighted.tsv", rows_C)
write("FOLLOWUP_A_paired_contrast.tsv", rows_A)
write("FOLLOWUP_B_centroid_strata.tsv", rows_B)
write("FOLLOWUP_S_validation_selection.tsv", rows_S)
