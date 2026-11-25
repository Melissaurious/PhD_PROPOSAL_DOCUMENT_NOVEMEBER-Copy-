"""Diagnostics demanded by the primary results. Read-only, saved scores only."""
import csv, numpy as np
from collections import defaultdict
exec(open("followup_retrieval.py").read().split("# =================================================== ESTIMATOR C")[0])

A = lambda rows, s: np.array([fl(r.get("auc_"+s)) for r in rows], dtype=float)

print("="*78); print("D1 - how coupled are congruence and the centroid control?"); print("="*78)
cg, ce, ln, rd = A(val,"knn_congruence"), A(val,"centroid"), A(val,"knn_length"), A(val,"random")
m = np.isfinite(cg) & np.isfinite(ce) & np.isfinite(ln) & np.isfinite(rd)
def rp(x,y):
    x,y = x[m],y[m]
    r = np.corrcoef(x,y)[0,1]
    rx, ry = np.argsort(np.argsort(x)), np.argsort(np.argsort(y))
    return r, np.corrcoef(rx,ry)[0,1]
for nm,(x,y) in {"congruence vs centroid":(cg,ce), "congruence vs length":(cg,ln),
                 "centroid   vs length":(ce,ln), "congruence vs random":(cg,rd),
                 "centroid   vs random":(ce,rd)}.items():
    r,s = rp(x,y); print(f"  {nm:26s} Pearson r = {r:+.3f}   Spearman = {s:+.3f}")
print("\n  mechanism: knn_congruence = -mean ncRNA distance to the TRUE PARTNERS OF THE k")
print("  NEAREST RTs; centroid = -mean ncRNA distance to ALL family members. The first is a")
print("  locally-weighted version of the second, which is why they move together.")

print("\n"+"="*78); print("D2 - is the C-low stratum a selection artefact?"); print("="*78)
nd = np.array([fl(r.get("n_decoys_total")) for r in val], dtype=float)
print(f"{'stratum':9s} {'n':>5s} {'mean n_decoys':>14s} {'median':>8s} {'auc_random':>11s} {'SE':>7s} {'z vs 0.5':>9s}")
for st,lo,hi in (("C-low",-1,0.5),("C-mid",0.5,0.75),("C-high",0.75,2)):
    k = (ce>lo)&(ce<=hi) if st!="C-high" else (ce>=0.75)
    k = k & m
    r_ = rd[k]; se = r_.std(ddof=1)/np.sqrt(k.sum())
    print(f"{st:9s} {k.sum():5d} {np.nanmean(nd[k]):14.1f} {np.nanmedian(nd[k]):8.0f} "
          f"{r_.mean():11.4f} {se:7.4f} {(r_.mean()-0.5)/se:+9.2f}")
print("\n  a |z| above ~2 on `random` means the stratum is mildly selected; the within-stratum")
print("  congruence-minus-random contrast is what absorbs it.")

print("\n"+"="*78); print("D3 - the centroid share of the congruence margin, by weighting"); print("="*78)
qr, (ur,_) = qw(val,"random"), uw(val,"random")
print(f"{'score':16s} {'query-wt margin':>16s} {'share':>7s} | {'unit-wt margin':>15s} {'share':>7s}")
cq = qw(val,"knn_congruence")-qr; cu = uw(val,"knn_congruence")[0]-ur
for sc in ("centroid","knn_length","knn_kmer","knn_gc","taxonomy"):
    mq, mu = qw(val,sc)-qr, uw(val,sc)[0]-ur
    print(f"{sc:16s} {mq:+16.4f} {100*mq/cq:6.0f}% | {mu:+15.4f} {100*mu/cu:6.0f}%")
print(f"\n  the 65 % figure is QUERY-WEIGHTED. Under the producer's own RT-unit weighting the")
print(f"  centroid share is {100*(uw(val,'centroid')[0]-ur)/cu:.0f} %. The share is weighting-dependent and must be labelled.")
