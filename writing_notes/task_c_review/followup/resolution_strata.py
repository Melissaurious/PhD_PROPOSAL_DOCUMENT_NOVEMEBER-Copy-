"""Resolution of the conditional-table discrepancy: consistent weighting, unit
overlap across strata, and the pre-specified negative-control check.

READ-ONLY on sources. No rerun of retrieval. Saved per-query AUCs only.
"""
import numpy as np
from collections import defaultdict
exec(open("followup_retrieval.py").read().split("# =================================================== ESTIMATOR C")[0])

SEED, B = 20261125, 10000
def stratum(r):
    c = fl(r.get("auc_centroid"))
    if c is None: return None
    return "C-low" if c <= 0.5 else ("C-mid" if c < 0.75 else "C-high")

def qw_(rows, sc):
    v=[fl(r.get("auc_"+sc)) for r in rows]; v=[x for x in v if x is not None]
    return float(np.mean(v))
def uw_(rows, sc):
    d=defaultdict(list)
    for r in rows:
        a=fl(r.get("auc_"+sc))
        if a is not None: d[r["rt_unit"]].append(a)
    return float(np.mean([np.mean(v) for v in d.values()])), len(d)
def boot_(rows, stat, kind, B=B, seed=SEED):
    d=defaultdict(list)
    for r in rows:
        v=stat(r)
        if v is None: continue
        d[block_of(r,kind)].append(v)
    m=np.array([np.mean(d[k]) for k in d])
    rng=np.random.default_rng(seed)
    bs=m[rng.integers(0,len(m),size=(B,len(m)))].mean(axis=1)
    return float(m.mean()), float(np.percentile(bs,2.5)), float(np.percentile(bs,97.5)), len(m)
def boot_q(vals, B=B, seed=SEED):
    a=np.array(vals,float); rng=np.random.default_rng(seed)
    bs=a[rng.integers(0,len(a),size=(B,len(a)))].mean(axis=1)
    return float(a.mean()), float(np.percentile(bs,2.5)), float(np.percentile(bs,97.5))

print("="*86)
print("RESOLUTION 1 - the AUC columns were QUERY-weighted; the contrast was RT-UNIT-weighted")
print("="*86)
print("Both weightings now shown. Within a weighting the columns subtract exactly.\n")
rows=[]
for st in ("C-low","C-mid","C-high"):
    sub=[r for r in val if stratum(r)==st]
    cq,rq,gq = qw_(sub,"centroid"), qw_(sub,"random"), qw_(sub,"knn_congruence")
    (cu,_),(ru,_),(gu,nu) = uw_(sub,"centroid"), uw_(sub,"random"), uw_(sub,"knn_congruence")
    dq=[fl(r["auc_knn_congruence"])-fl(r["auc_random"]) for r in sub]
    eq,lq,hq = boot_q(dq)
    eu,lu,hu,nb = boot_(sub, lambda r: fl(r["auc_knn_congruence"])-fl(r["auc_random"]), "rt_unit")
    print(f"--- {st}   n_queries={len(sub)}   distinct RT units={nu}")
    print(f"    QUERY-weighted : centroid {cq:.4f}  random {rq:.4f}  congruence {gq:.4f}"
          f"   ->  {gq:.4f} - {rq:.4f} = {gq-rq:+.4f}   CI [{lq:+.4f}, {hq:+.4f}]")
    print(f"    UNIT-weighted  : centroid {cu:.4f}  random {ru:.4f}  congruence {gu:.4f}"
          f"   ->  {gu:.4f} - {ru:.4f} = {gu-ru:+.4f}   CI [{lu:+.4f}, {hu:+.4f}]")
    assert abs((gq-rq)-eq)<1e-9 and abs((gu-ru)-eu)<1e-9, "weighting still inconsistent"
    rows.append(dict(stratum=st,n_queries=len(sub),n_rt_units=nu,
        auc_centroid_qw=round(cq,4),auc_random_qw=round(rq,4),auc_congruence_qw=round(gq,4),
        contrast_qw=round(gq-rq,4),ci_lo_qw=round(lq,4),ci_hi_qw=round(hq,4),
        auc_centroid_uw=round(cu,4),auc_random_uw=round(ru,4),auc_congruence_uw=round(gu,4),
        contrast_uw=round(gu-ru,4),ci_lo_uw=round(lu,4),ci_hi_uw=round(hu,4)))
print("\n  the previously tabled -0.0698 / +0.1148 / +0.2398 were the UNIT-weighted contrasts")
print("  printed beside QUERY-weighted AUCs. The values were each correct; the table was not.")

print("\n"+"="*86)
print("RESOLUTION 2 - 943 stratum-level unit memberships across 772 distinct units")
print("="*86)
u2s=defaultdict(set)
for r in val:
    s=stratum(r)
    if s: u2s[r["rt_unit"]].add(s)
tot=sum(len(v) for v in u2s.values())
from collections import Counter
spread=Counter(len(v) for v in u2s.values())
print(f"  distinct RT units in the validated set : {len(u2s)}")
print(f"  stratum-level memberships (sum over strata of distinct units) : {tot}")
for k in sorted(spread): print(f"    units appearing in {k} stratum/strata: {spread[k]}")
print(f"\n  {sum(v for k,v in spread.items() if k>1)} units ({100*sum(v for k,v in spread.items() if k>1)/len(u2s):.0f} %) "
      "straddle strata, because one RT's queries can differ in centroid AUC.")
print("  CONSEQUENCE: the per-stratum bootstrap blocks are (stratum x RT unit) cells, not")
print("  whole RT units. Blocking is therefore valid WITHIN a stratum but the three strata")
print("  are NOT independent of one another, and must not be read as three separate samples.")

print("\n"+"="*86)
print("RESOLUTION 3 - the pre-specified negative control")
print("="*86)
print("  Pre-spec section 3: 'random must stay near 0.5 within every stratum. If it does not,")
print("  the stratification is inducing an artefact and the stratified result is void.'\n")
print(f"  {'stratum':9s} {'random (qw)':>12s} {'SE':>8s} {'z':>7s}  {'random (uw)':>12s}   verdict")
verdicts={}
for st in ("C-low","C-mid","C-high"):
    sub=[r for r in val if stratum(r)==st]
    a=np.array([fl(r["auc_random"]) for r in sub],float)
    se=a.std(ddof=1)/np.sqrt(len(a)); z=(a.mean()-0.5)/se
    ru,_=uw_(sub,"random")
    v = "FAILS the pre-specified check" if abs(z)>2 else "passes"
    verdicts[st]=v
    print(f"  {st:9s} {a.mean():12.4f} {se:8.4f} {z:+7.2f}  {ru:12.4f}   {v}")
print("\n  C-low FAILS. By the rule fixed in advance, the C-low stratified comparison is NOT")
print("  a valid test of residual partner information and is reported as descriptive only.")
print("  C-mid and C-high pass, but they are the strata where the centroid control already")
print("  succeeds, so they cannot answer the question either.")

def c(x): return str(x if x is not None else "")
with open("RESOLUTION_strata_weighting.tsv","w") as fh:
    cols=list(rows[0].keys()); fh.write("\t".join(cols)+"\n")
    for r in rows: fh.write("\t".join(c(r[k]) for k in cols)+"\n")
print("\n  wrote RESOLUTION_strata_weighting.tsv")
