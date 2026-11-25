"""Figure 2 - does the RT share more evolutionary information with its ncRNA
than a neighbouring protein does?

Delta r = r(RT, RNA) - r(neighbour, RNA), over matched RT identity-cluster
representatives. Negative favours the neighbour.

(a) Delta r by comparator stratum, with bootstrap intervals, on both the
    correlation and the rank scale. The sign reverses outside the predicted
    operon on the rank scale.
(b) The 15 predicted in-operon groups as individual point estimates, so the
    14-of-15 sign count is never confused with statistical support.
(c) Support verdicts, which are a different question from the sign.

Sources: P09_triangulation_meta.tsv (strata), P08_triangulation.tsv (groups).
No new computation: stored cells only; panel (b) applies the frozen stratum
predicate frac_in_operon >= 0.80 from p09_triangulation_meta.py.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from style_taskc import *          # noqa: F403
import matplotlib.pyplot as plt

BASE = ("/home/borg/retron-rt-ncrna-compatibility-FINAL/REVIEW/"
        "TASK_C_THESIS_WORKSPACE_2026-11-25/09_chatgpt_handoff/"
        "B_figure_development/01_source_data/")
P09, P08 = BASE + "P09_triangulation_meta.tsv", BASE + "P08_triangulation.tsv"

meta = {r["stratum"]: r for r in tsv(P09)}
groups = tsv(P08)

STRATA = [
    ("All eligible\n19 groups · 931 tips",        "ALL_eligible"),
    ("One per RNA family\n9 groups · 579 tips",   "ALL_eligible_one_per_family"),
    ("Predicted in-operon\n15 groups · 792 tips",    "in_operon"),
    ("Outside the operon\n4 groups · 139 tips",   "mixed_or_outside"),
]

fig = plt.figure(figsize=(TEXT_W, 152 * MM))
gs = fig.add_gridspec(3, 1, height_ratios=[1.00, 0.88, 0.44], hspace=0.54,
                      left=0.285, right=0.950, top=0.902, bottom=0.122)

# --------------------------------------------------------------- panel (a)
ax = fig.add_subplot(gs[0])
h = 0.19
for i, (lab, key) in enumerate(STRATA):
    r = meta[key]
    y = len(STRATA) - 1 - i
    for j, (pref, nm, mk) in enumerate(
            [("delta_r", "correlation", "o"), ("delta_rho", "rank", "s")]):
        est = f(r[f"mean_{pref}_nweighted"])
        lo = f(r[f"{'delta_r' if j==0 else 'delta_rho'}_boot_lo"])
        hi = f(r[f"{'delta_r' if j==0 else 'delta_rho'}_boot_hi"])
        yy = y + (h if j == 0 else -h)
        col = VERM if est > 0 else BLUE
        excl = (lo > 0) or (hi < 0)
        ax.plot([lo, hi], [yy, yy], color=col, lw=1.8 if excl else 1.1,
                alpha=1.0 if excl else 0.55, solid_capstyle="butt", zorder=2)
        ax.plot([est], [yy], mk, color=col, ms=5.0 if excl else 4.2,
                mfc=col if excl else SURFACE, mew=1.1,
                markeredgecolor=col if not excl else SURFACE, zorder=3)
        ax.annotate(f"{est:+.3f}", (hi, yy), xytext=(5, 0),
                    textcoords="offset points", va="center", fontsize=8.0,
                    color=INK if excl else MUTED)

ax.axvline(0, color=INK2, lw=0.9, zorder=1)
ax.set_yticks(range(len(STRATA)))
ax.set_yticklabels([lab for lab, _ in reversed(STRATA)], linespacing=1.3)
ax.set_xlim(-0.215, 0.425)
ax.set_ylim(-0.52, 3.92)
ax.set_xlabel("$\\Delta r$   (negative favours the neighbouring protein)")
grid_x(ax)
ax.set_title("(a)  Matched congruence, RT versus neighbour", loc="left",
             pad=20, color=INK)
ax.annotate("$\\leftarrow$ neighbour more congruent", (-0.012, 3.66),
            ha="right", va="center", fontsize=8.0, color=BLUE)
ax.annotate("RT more congruent $\\rightarrow$", (0.012, 3.66),
            ha="left", va="center", fontsize=8.0, color=VERM)
ax.annotate("upper mark of each pair: correlation scale   ·   "
            "lower mark: rank scale",
            (0.5, 1.055), xycoords="axes fraction", ha="center",
            va="bottom", fontsize=8.0, color=MUTED, style="italic")

# --------------------------------------------------------------- panel (b)
ax2 = fig.add_subplot(gs[1])
elig = [g for g in groups
        if f(g.get("r_RT_RNA")) is not None
        and not g["verdict"].startswith("UNMEASURABLE")]
ino = sorted([g for g in elig if f(g["frac_in_operon"]) >= 0.80],
             key=lambda g: f(g["delta_r"]))
PRETTY = {"TypeIC1_IC2": "Type I-C1/I-C2", "Ec107_like": "Ec107-like",
          "TypeIIIA3": "Type III-A3", "TypeIB2": "Type I-B2",
          "TypeXIIIB_Ne144": "Type XIII-B", "TypeIA_IIAI": "Type I-A/II-A1",
          "TypeIIIA2": "Type III-A2", "TypeIIIA1": "Type III-A1",
          "TypeIB1": "Type I-B1"}
VCOL = {"NEIGHBOUR_EXCEEDS_RT": BLUE, "RT_EXCEEDS_NEIGHBOUR": VERM,
        "INDISTINGUISHABLE_FROM_CO_INHERITANCE": NEUTRAL,
        "INCONCLUSIVE_LOW_N": NEUTRAL}
for i, g in enumerate(ino):
    d = f(g["delta_r"])
    col = VCOL.get(g["verdict"], NEUTRAL)
    ax2.plot([f(g["delta_r_sub_lo"]), f(g["delta_r_sub_hi"])], [i, i],
             color=col, lw=1.0, alpha=0.45, zorder=2)
    ax2.plot([d], [i], "o", color=col, ms=4.4, mec=SURFACE, mew=0.7, zorder=3)
ax2.axvline(0, color=INK2, lw=0.9, zorder=1)
pooled = f(meta["in_operon"]["mean_delta_r_nweighted"])
ax2.axvline(pooled, color=BLUE, lw=1.0, ls=(0, (4, 2)), zorder=1)
ax2.annotate(f"stratum mean {pooled:+.3f}", (pooled, -1.55),
             xytext=(-4, 0), textcoords="offset points", ha="right",
             va="center", fontsize=8.0, color=BLUE)
ax2.set_yticks([])
ax2.set_ylim(-2.35, len(ino) + 2.7)
ax2.set_xlim(-0.80, 0.265)
ax2.set_xlabel("$\\Delta r$  per comparator group")
grid_x(ax2)
ax2.set_title("(b)  The 15 predicted in-operon groups individually",
              loc="left", pad=6, color=INK)
npos = sum(1 for g in ino if f(g["delta_r"]) > 0)
_top = ino[-1]
ax2.annotate(f"{len(ino)-npos} of {len(ino)} point estimates are negative;\n"
             "support is a separate question — see (c).\n"
             "Most negative: "
             + ", ".join(PRETTY.get(ino[i]["family"], ino[i]["family"])
                         + f" ({ino[i]['n_tips']})" for i in (0, 1)) + ",\n"
             + PRETTY.get(ino[2]["family"], ino[2]["family"])
             + f" ({ino[2]['n_tips']}) tips.\n"
             "Only positive: " + PRETTY.get(_top["family"], _top["family"])
             + f" ({_top['n_tips']} tips).",
             (0.012, 0.985), xycoords="axes fraction", fontsize=8.0,
             color=INK2, ha="left", va="top", linespacing=1.4)

# --------------------------------------------------------------- panel (c)
ax3 = fig.add_subplot(gs[2])
CATS = [("neighbour supported", "n_verdict_NB_exceeds", BLUE),
        ("indeterminate",       "n_verdict_indistinguishable", NEUTRAL),
        ("RT supported",        "n_verdict_RT_exceeds", VERM)]
for i, (lab, key) in enumerate(STRATA):
    y = len(STRATA) - 1 - i
    left = 0.0
    for cname, ckey, col in CATS:
        v = f(meta[key][ckey], 0.0) or 0.0
        if v > 0:
            ax3.barh(y, v, left=left, height=0.52, color=col,
                     edgecolor=SURFACE, linewidth=1.2, zorder=2)
            ax3.annotate(f"{int(v)}", (left + v / 2, y), ha="center",
                         va="center", fontsize=8.2, color=SURFACE)
        left += v
ax3.set_yticks(range(len(STRATA)))
ax3.set_yticklabels([lab.split("\n")[0] for lab, _ in reversed(STRATA)])
ax3.set_xlabel("comparator groups")
ax3.set_xlim(0, 19.6)
ax3.set_xticks([0, 5, 10, 15])
grid_x(ax3)
ax3.set_title("(c)  Statistical support, a separate question from sign",
              loc="left", pad=6, color=INK)
hs = [plt.Line2D([], [], marker="s", ls="", color=c, ms=6.5) for _, _, c in CATS]
ax3.legend(hs, [c for c, _, _ in CATS], loc="upper center",
           bbox_to_anchor=(0.5, -0.46), ncol=3, handlelength=0.9,
           borderpad=0.2, columnspacing=1.4, handletextpad=0.5, fontsize=8.0)

save(fig, "fig2_congruence_comparator",
     [("stratum_meta", P09), ("per_group", P08)],
     "RT-RNA versus neighbour-RNA congruence by stratum, per group, and by "
     "statistical support.")
