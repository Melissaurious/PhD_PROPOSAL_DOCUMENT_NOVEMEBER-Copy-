"""Figure 1 - what information does partner retrieval actually use?

Panel (a): every retrieval score on the genus-validated population, as a margin
over the random baseline. The point is the ordering: two scores that carry no
pairing information at all, and three coarse ncRNA representations, sit at or
above the full-sequence co-evolution score.

Panel (b): the same six scores before and after genus-label validation. The
co-evolution score loses 45 % of its margin and three ranks; the trivial
baselines do not.

Source: V61_c06_same_genus_validated.tsv, row family == "__POOLED__".
No new computation: every value is a stored cell or a difference of two cells.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from style_taskc import *          # noqa: F403
import matplotlib.pyplot as plt

SRC = ("/home/borg/retron-rt-ncrna-compatibility-FINAL/REVIEW/"
       "TASK_C_THESIS_WORKSPACE_2026-11-25/09_chatgpt_handoff/"
       "B_figure_development/01_source_data/V61_c06_same_genus_validated.tsv")

row = [r for r in tsv(SRC) if r["family"] == "__POOLED__"][0]

# label, key, what the ncRNA is represented by, carries pairing information?
SCORES = [
    ("Host taxonomy",           "taxonomy",       "no pairing information", False),
    ("Family centroid",         "centroid",       "no pairing information", False),
    ("GC fraction",             "knn_gc",         "RT-neighbourhood score", True),
    ("Length only",             "knn_length",     "RT-neighbourhood score", True),
    ("3-mer composition",       "knn_kmer",       "RT-neighbourhood score", True),
    ("Full sequence",           "knn_congruence", "RT-neighbourhood score", True),
]
REPORTED = "knn_congruence"

rnd_v = f(row["auc_validated_random"])
rnd_s = f(row["auc_shipped_random"])
val = {k: f(row[f"auc_validated_{k}"]) - rnd_v for _, k, _, _ in SCORES}
shp = {k: f(row[f"auc_shipped_{k}"]) - rnd_s for _, k, _, _ in SCORES}
cong = val[REPORTED]

fig = plt.figure(figsize=(TEXT_W, 138 * MM))
gs = fig.add_gridspec(2, 1, height_ratios=[1.00, 0.86], hspace=0.78,
                      left=0.255, right=0.945, top=0.915, bottom=0.105)

# ---------------------------------------------------------------- panel (a)
ax = fig.add_subplot(gs[0])
order = sorted(SCORES, key=lambda s: val[s[1]])
ys = range(len(order))
for y, (lab, key, repr_, pairing) in zip(ys, order):
    m = val[key]
    if key == REPORTED:
        col, lw, ms = VERM, 2.0, 5.4
    elif pairing:
        col, lw, ms = BLUE, 1.6, 4.4
    else:
        col, lw, ms = NEUTRAL, 1.6, 4.4
    ax.plot([0, m], [y, y], color=col, lw=lw, solid_capstyle="round", zorder=2)
    ax.plot([m], [y], "o", color=col, ms=ms, zorder=3,
            markeredgecolor=SURFACE, markeredgewidth=0.8)
    ax.annotate(f"{m:+.4f}", (m, y), xytext=(6, 0), textcoords="offset points",
                va="center", ha="left", fontsize=8.8,
                color=INK if key == REPORTED else INK2)

ax.axvline(0, color=INK2, lw=0.8, zorder=1)
ax.set_yticks(list(ys))
ax.set_yticklabels([lab for lab, *_ in order])
for t, (lab, key, *_rest) in zip(ax.get_yticklabels(), order):
    if key == REPORTED:
        t.set_color(INK); t.set_fontweight("bold")
ax.set_xlim(-0.004, 0.125)
ax.set_xlabel("AUC margin over the random baseline (0.4900)\n"
              "Blue: RT-distance neighbourhood, ncRNA as named.\n"
              "Grey: carries no pairing information.",
              fontsize=8.4, linespacing=1.45)
grid_x(ax)
ax.set_title("(a)  1,520 genus-validated queries, query-weighted",
             loc="left", pad=6, color=INK)

# the one annotation that carries the finding
ax.annotate("ranks by typicality alone:\nthe RT is never consulted",
            xy=(val["centroid"], 1), xycoords="data",
            xytext=(0.615, 0.285), textcoords="axes fraction",
            fontsize=8.0, color=INK2, ha="left", va="center", linespacing=1.35,
            arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.7,
                            shrinkA=0, shrinkB=3,
                            connectionstyle="angle3,angleA=0,angleB=90"))

# ---------------------------------------------------------------- panel (b)
ax2 = fig.add_subplot(gs[1])
x0, x1 = 0.0, 1.0
for lab, key, _repr, pairing in SCORES:
    a, b = shp[key], val[key]
    if key == REPORTED:
        col, lw, z = VERM, 2.0, 4
    elif pairing:
        col, lw, z = BLUE, 1.2, 3
    else:
        col, lw, z = NEUTRAL, 1.2, 2
    ax2.plot([x0, x1], [a, b], color=col, lw=lw, zorder=z,
             alpha=1.0 if key == REPORTED else 0.85)
    ax2.plot([x0], [a], "o", color=col, ms=4.0, mfc=SURFACE, mew=1.2, zorder=z + 1)
    ax2.plot([x1], [b], "o", color=col, ms=4.4, mec=SURFACE, mew=0.8, zorder=z + 1)
    dy = {"knn_gc": -3.0, "centroid": 3.0}.get(key, 0.0)
    ax2.annotate(lab, (x1, b), xytext=(7, dy), textcoords="offset points",
                 va="center", fontsize=8.2,
                 color=INK if key == REPORTED else INK2)

ax2.set_xlim(-0.08, 1.52)
ax2.set_xticks([x0, x1])
ax2.set_xticklabels(["as shipped\n2,973 queries · 158 genus blocks",
                     "genus-validated\n1,520 queries · 109 blocks"])
ax2.set_ylabel("AUC margin over random")
ax2.set_ylim(0, 0.126)
ax2.set_axisbelow(True)
ax2.yaxis.grid(True, color="#ededed", linewidth=0.5)
ax2.set_title("(b)  Removing invalid genus labels, query-weighted",
              loc="left", pad=6, color=INK)


save(fig, "fig1_retrieval_controls",
     [("retrieval_auc_pooled", SRC)],
     "What information partner retrieval uses: full control ladder on the "
     "genus-validated population, and the effect of genus-label validation.")
