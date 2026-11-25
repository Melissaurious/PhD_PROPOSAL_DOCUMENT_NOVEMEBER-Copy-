"""Figure 3 - which evolutionary relationship accounts for apparent
amino-acid-nucleotide coupling?

Each null permutation reassigns the observed ncRNAs while preserving one
evolutionary relationship. The residual fraction is how much of the mean
alignment-column mutual information survives that preservation. A rung that
leaves little MI standing is a relationship that already explains the coupling.

The ladder dissociates two explanations that genomic co-location cannot
separate: preserving host genus leaves most of the MI, while preserving fine
RT relatedness leaves almost none.

The four window-based nulls are plotted separately because they are degenerate:
nearly every candidate occupies its own block, so the permutation has almost
nothing to exchange and the residual is zero by construction, not by result.

Source: O09_null_ladder.tsv. No new computation: stored cells only.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from style_taskc import *          # noqa: F403
import matplotlib.pyplot as plt

SRC = ("/home/borg/retron-rt-ncrna-compatibility-FINAL/REVIEW/"
       "TASK_C_THESIS_WORKSPACE_2026-11-25/09_chatgpt_handoff/"
       "B_figure_development/01_source_data/O09_null_ladder.tsv")
rows = tsv(SRC)

RUNGS = [
    ("N1_global_one_block",          "Nothing\n(global)"),
    ("N2c_valid_genus_R2_plus_icnp", "Host genus"),
    ("N2a_rt_identity_080",          "RT identity\n$\\geq$ 80 %"),
    ("N2b_rt_identity_095",          "RT identity\n$\\geq$ 95 %"),
]
WINDOW = ["N3a_window_dna_hash", "N3b_window_cluster_jacc090",
          "N3c_window_cluster_jacc050", "N3d_window_cluster_jacc010"]

groups, seen = [], set()
for r in rows:
    g = r["group_id"]
    if g not in seen:
        seen.add(g); groups.append(g)
MK = ["o", "s", "^", "D", "v"]
PRETTY = {"OutgroupA": "Outgroup A", "TypeXIIIB_Ne144": "Type XIII-B",
          "TypeIA_IIAI": "Type I-A/II-A1", "TypeIB1": "Type I-B1",
          "TypeIIIA2": "Type III-A2"}

fig = plt.figure(figsize=(TEXT_W, 136 * MM))
gs = fig.add_gridspec(1, 2, width_ratios=[1.0, 0.30], wspace=0.075,
                      left=0.165, right=0.985, top=0.895, bottom=0.300)

ax = fig.add_subplot(gs[0])
xs = range(len(RUNGS))
for gi, g in enumerate(groups):
    ys = []
    for key, _ in RUNGS:
        m = [r for r in rows if r["group_id"] == g and r["null"] == key]
        ys.append(f(m[0]["residual_fraction_mean"]) if m else None)
    col, mk = CAT[gi % len(CAT)], MK[gi % len(MK)]
    ax.plot(list(xs), ys, "-", color=col, lw=1.3, marker=mk, ms=4.4,
            mec=SURFACE, mew=0.7, zorder=3, clip_on=False,
            label=PRETTY.get(g.split("__")[0], g.split("__")[0]))

ax.set_yscale("log")
ax.set_ylim(1.5e-4, 1.6)
ax.set_xlim(-0.25, len(RUNGS) - 0.78)
ax.set_xticks(list(xs))
ax.set_xticklabels([lab for _, lab in RUNGS], linespacing=1.3)
ax.set_xlabel("evolutionary relationship preserved by the permutation", labelpad=6)
ax.set_ylabel("residual fraction of mean MI\n"
              "(lower = the preserved relationship explains more)",
              linespacing=1.5)
ax.set_yticks([1e-3, 1e-2, 1e-1, 1.0])
ax.set_yticklabels(["0.1 %", "1 %", "10 %", "100 %"])
ax.set_axisbelow(True)
ax.yaxis.grid(True, color="#ededed", linewidth=0.5)
ax.set_title("(a)  Informative nulls", loc="left", pad=7, color=INK)
ax.legend(loc="upper right", bbox_to_anchor=(1.005, 1.015), handlelength=1.5,
          borderpad=0.35, labelspacing=0.32, fontsize=8.0)

def band(key):
    v = [f(r["residual_fraction_mean"]) for r in rows if r["null"] == key]
    return sum(v) / len(v)

ax.annotate(f"host genus leaves {100*band('N2c_valid_genus_R2_plus_icnp'):.0f} % "
            "of the mean MI\nstanding; RT identity at 95 % leaves "
            f"{100*band('N2b_rt_identity_095'):.2f} %",
            (0.035, 0.045), xycoords="axes fraction", fontsize=8.0,
            color=INK2, ha="left", va="bottom", linespacing=1.4)

# ---- degenerate window nulls, kept visible but explicitly set apart
ax2 = fig.add_subplot(gs[1])
for gi, g in enumerate(groups):
    pts = []
    for xi, key in enumerate(WINDOW):
        m = [r for r in rows if r["group_id"] == g and r["null"] == key]
        if not m:
            continue
        v = f(m[0]["residual_fraction_mean"])
        if v is None:
            continue
        pts.append((xi, max(v, 2.0e-4)))      # floor onto the log axis
    if pts:
        ax2.plot([p[0] for p in pts], [p[1] for p in pts],
                 marker=MK[gi % len(MK)], ms=3.8, color=CAT[gi % len(CAT)],
                 ls="none", mec=SURFACE, mew=0.6, clip_on=False)
ax2.set_yscale("log")
ax2.set_ylim(1.5e-4, 1.6)   # identical to panel (a): same quantity, same scale
ax2.set_xlim(-0.6, len(WINDOW) - 0.4)
ax2.set_xticks(range(len(WINDOW)))
ax2.set_xticklabels(["hash", "J.90", "J.50", "J.10"], fontsize=8.0,
                    rotation=90)
ax2.set_xlabel("window\nblock", labelpad=6, fontsize=8.4, linespacing=1.3)
ax2.set_yticks([1e-3, 1e-2, 1e-1, 1.0])
ax2.set_yticklabels([])
ax2.set_axisbelow(True)
ax2.yaxis.grid(True, color="#ededed", linewidth=0.5)
ax2.set_facecolor("#fafafa")
ax2.set_title("(b)  Degenerate", loc="left", pad=7, color=INK, fontsize=9.0)
wrows = [r for r in rows if r["null"] in WINDOW]
nd = sum(1 for r in wrows if f(r["p_mi_mean"]) == 1.0)
fig.text(0.5, 0.030,
         "(b) is drawn on the same scale as (a). "
         f"{nd} of {len(wrows)} window-block rows return $p=1$:\n"
         "almost every candidate occupies its own block, so the permutation has nothing\n"
         "to exchange and a zero residual is a property of the blocking, not a result.\n"
         "J.90 / J.50 / J.10 are window-cluster Jaccard thresholds.",
         ha="center", va="bottom", fontsize=8.0, color=INK2, linespacing=1.45)

save(fig, "fig3_mi_null_ladder", [("mi_null_ladder", SRC)],
     "Ancestry-preserving MI null ladder: host genus versus fine RT relatedness.")
