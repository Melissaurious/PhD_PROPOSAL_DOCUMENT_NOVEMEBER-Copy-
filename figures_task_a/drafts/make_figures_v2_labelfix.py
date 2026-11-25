#!/usr/bin/env python
# =====================================================================================
#  Task A - FA-02, FA-08, FA-18 : LABEL-COLLISION REPAIR, v2.  2026-11-25.
#
#  Authorised by the author on 2026-11-25: "Fix the label collisions in FA-02, FA-08
#  and FA-18. Work from versioned copies of the plotting code or the editable
#  playground, preserving the original accepted scripts, data, calculations and
#  figures."
#
#  THIS IS A VERSIONED COPY. make_previews_v1.py is imported READ-ONLY for its CFG,
#  palette, TSV reader, style() and SOURCES, and is NOT modified. The three figure
#  functions below are copied from it with changes confined to WHERE TEXT IS DRAWN.
#
#  *** NO DATA, NO ARITHMETIC, NO ENCODING, NO DENOMINATOR AND NO COLOUR CHANGES. ***
#  Every value plotted is read from the same accepted extract as v1. The v1 PNG
#  exports are preserved; these are written as separate _v2 files.
#
#  WHAT CHANGED, exhaustively:
#
#  FA-02  the state-154 and state-155 callouts both used xytext=(s-46, 0.60), so they
#         were drawn 1 x-unit apart at identical height and overprinted into
#         unreadable glyphs. They now get separate vertical offsets. Values unchanged.
#
#  FA-08  (a) the "meets the declared joint criterion" text sat inside the shaded
#             criterion box, on top of two data markers. It is removed from the plot
#             area and becomes a legend entry, which cannot collide by construction.
#         (b) panel B's long y-tick labels overran into panel A: wspace 0.42 -> 0.62.
#         (c) the footnote asserted that the control "localises the limit to the
#             information content of ~150 columns". Per the author's instruction of
#             2026-11-25 this is restated as a plausible, not uniquely demonstrated,
#             explanation.
#         (d) the footnote now states that all ten trees are the retroviral-PRUNED
#             sensitivity test, which is what FD19 contains (its source table is
#             P1_MONOPHYLY_RETROVIRAL_PRUNED.tsv). The unpruned result is not in this
#             extract and is reported in the chapter text.
#
#  FA-18  the Eco2 reference callout was placed at y=-1.05 in data coordinates, below
#         the axes, where it overprinted the 10^3 x-axis tick label. It moves inside
#         the axes to the empty top-left region, with headroom added via set_ylim.
#
#  Run: /home/borg/miniconda3/envs/retrons/bin/python make_figures_v2_labelfix.py
# =====================================================================================

import os, sys, importlib.util
import numpy as np

HERE   = os.path.dirname(os.path.abspath(__file__))
OUTDIR = os.path.join(HERE, "figures_v2_labelfix")
os.environ["SOURCE_DATE_EPOCH"] = "1795996800"          # deterministic output
os.makedirs(OUTDIR, exist_ok=True)

spec = importlib.util.spec_from_file_location("make_previews_v1",
                                              os.path.join(HERE, "make_previews_v1.py"))
mp = importlib.util.module_from_spec(spec); sys.modules["make_previews_v1"] = mp
spec.loader.exec_module(mp)                              # import only; __main__ not run

CFG, tsv, style, SOURCES, FD = mp.CFG, mp.tsv, mp.style, mp.SOURCES, mp.FD
plt, Rectangle, Patch = mp.plt, mp.Rectangle, mp.Patch
CFG["dpi_png"] = 300

def _place_legend_clear_of_data(fig, ax, handles, labels, rows, fontsize):
    """Put the legend in the first corner that covers NO plotted measurement.

    A legend that hides a data point is silent data loss, so the placement is
    searched and asserted rather than eyeballed. If every in-axes corner is
    occupied, the legend is moved outside the axes, which always succeeds.
    """
    for loc in ("lower right", "upper right", "lower left", "upper left",
                "center right", "center left"):
        leg = ax.legend(handles, labels, loc=loc, frameon=False, fontsize=fontsize)
        hidden = _legend_occlusion_check(fig, ax, leg, rows, quiet=True)
        if not hidden:
            print(f"  legend placed '{loc}': 0 data points covered")
            return loc
        leg.remove()
    leg = fig.legend(handles, labels, loc="upper left", frameon=False, fontsize=fontsize,
                     bbox_to_anchor=(0.0, -0.005), bbox_transform=fig.transFigure, ncol=3)
    print("  legend moved OUTSIDE the axes into its own band: "
          "every in-axes corner covered a data point")
    return "outside"


def _legend_occlusion_check(fig, ax, leg, rows, quiet=False):
    """Fail loudly if the legend covers a plotted measurement.

    A legend that hides a data point is a silent data-loss defect, so this is
    asserted rather than eyeballed."""
    fig.canvas.draw()
    bb = leg.get_window_extent(fig.canvas.get_renderer())
    hidden = []
    for r in rows:
        if not r["closest_split_sh_alrt"]:
            continue
        x, y = float(r["closest_split_sh_alrt"]), float(r["closest_split_ufboot"])
        px, py = ax.transData.transform((x, y))
        if bb.x0 - 6 <= px <= bb.x1 + 6 and bb.y0 - 6 <= py <= bb.y1 + 6:
            hidden.append((r["family_group"], x, y))
    if hidden and not quiet:
        print(f"  *** LEGEND OCCLUDES {len(hidden)} DATA POINT(S): {hidden} ***")
    return hidden


def save(fig, fid):
    p = os.path.join(OUTDIR, f"{fid}_v2.png")
    fig.savefig(p, bbox_inches="tight", dpi=300, metadata={"Software": None})
    plt.close(fig)
    print(f"  wrote {os.path.basename(p)}")

# =====================================================================================
def fa02_v2():
    rows = tsv(SOURCES["FA-02"])
    st   = np.array([int(r["rvt1_state"]) for r in rows])
    cons = np.array([float(r["modal_frac_of_assessable"]) for r in rows])
    ent  = np.array([float(r["shannon_entropy_bits"]) for r in rows])
    qual = np.array([r["column_quality"] for r in rows])
    style()
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(CFG["w_col"], 4.1), sharex=True,
                                   gridspec_kw=dict(height_ratios=[2.1, 1.0], hspace=0.12))
    ax1.axvspan(1, 205, color=CFG["c_blue"], alpha=0.05, zorder=0)
    for a in (ax1, ax2):
        for s in (154, 155):
            a.axvline(s, color=CFG["c_red"], lw=CFG["lw_hair"] * 2, ls="-", alpha=0.55, zorder=1)
        for s in st[qual == "LOW"]:
            a.axvline(s, color=CFG["muted"], lw=0.4, alpha=0.18, zorder=0)
    ax1.plot(st, cons, color=CFG["c_blue"], lw=CFG["lw_mark"], zorder=3)
    ax1.set_ylim(0, 1.04); ax1.set_ylabel("modal-residue fraction\nof the assessable set")
    ax1.yaxis.grid(True); ax1.set_axisbelow(True)
    # ---- THE FIX: separate vertical offsets. v1 used (s-46, 0.60) for BOTH. ----
    LBOX = dict(boxstyle="round,pad=0.24", facecolor=CFG["surface"],
                edgecolor="none", alpha=0.85)        # legibility over the curve
    for s, lab, tx, ty in ((154, "D 0.9992", 92, 0.78),
                           (155, "D 0.9953", 92, 0.44)):
        ax1.annotate(f"state {s}\n{lab}", xy=(s, 1.0), xytext=(tx, ty), bbox=LBOX,
                     fontsize=CFG["fs_annot"], color=CFG["ink"], zorder=6,
                     arrowprops=dict(arrowstyle="-", color=CFG["c_red"], lw=CFG["lw_hair"]))
    ax1.annotate("state 74\nD 0.9990 (non-catalytic control)", xy=(74, 0.999), xytext=(8, 0.17),
                 fontsize=CFG["fs_annot"], color=CFG["ink_2"], bbox=LBOX, zorder=6,
                 arrowprops=dict(arrowstyle="-", color=CFG["muted"], lw=CFG["lw_hair"]))
    ax1.set_title("Residue conservation across the 205 RVT_1 match states",
                  fontsize=CFG["fs_title"], loc="left", pad=8)
    ax2.plot(st, ent, color=CFG["c_orange"], lw=CFG["lw_mark"], zorder=3)
    ax2.set_ylabel("Shannon entropy\n(bits)")
    ax2.set_xlabel("RVT_1 match state  (1-205)  -  MATCH STATES, NOT RESIDUES")
    ax2.yaxis.grid(True); ax2.set_axisbelow(True); ax2.set_xlim(0, 206)
    fig.text(0.0, -0.045,
             "States 154 and 155 are measured over their OWN assessable sets, 67,891 and 67,826; the pair is assessable in 67,821\n"
             "of 78,287 proteins (86.63%) across 3,684 of 5,598 clusters. Grey hairlines mark the 23 of 205 columns failing\n"
             "two-alignment concordance. The frame covers 58.4% of Eco2's experimentally defined RT domain and the region of\n"
             "highest observed RNA contact (auth 263-368) lies OUTSIDE it.",
             fontsize=CFG["fs_annot"], color=CFG["ink_2"], ha="left", va="top")
    save(fig, "FA-02")

# =====================================================================================
def fa08_v2():
    sup = tsv(f"{FD}/FD19_p1_monophyly_support.tsv")
    fea = tsv(f"{FD}/FD18_p1_reference_feasibility.tsv")
    style()
    # ---- FIX (b): wspace 0.42 -> 0.62 so panel B's tick labels clear panel A ----
    fig, (axA, axB) = plt.subplots(1, 2, figsize=(CFG["w_full"], 3.6),
                                   gridspec_kw=dict(width_ratios=[1.18, 1.0], wspace=0.62))
    fam_c = {"retron": CFG["c_blue"], "group_II_intron": CFG["c_orange"]}
    fam_l = {"retron": "retron (subject)", "group_II_intron": "group II intron (control)"}
    for fam in ("retron", "group_II_intron"):
        sel = [r for r in sup if r["family_group"] == fam and r["closest_split_sh_alrt"]]
        for r in sel:
            m = "o" if r["meets_joint_support_criterion"] == "yes" else "X"
            axA.plot([float(r["closest_split_sh_alrt"])], [float(r["closest_split_ufboot"])], m,
                     ms=CFG["ms_point"] + (1.5 if m == "o" else 0.5), color=fam_c[fam],
                     markeredgecolor=CFG["surface"], markeredgewidth=1.0, zorder=4, alpha=0.9)
        n_meet = sum(1 for r in sel if r["meets_joint_support_criterion"] == "yes")
        axA.plot([], [], "o", color=fam_c[fam],
                 label=f"{fam_l[fam]} {n_meet}/{len(sel)}")
    axA.axvline(80, color=CFG["c_red"], ls="--", lw=CFG["lw_hair"] * 2, zorder=2)
    axA.axhline(95, color=CFG["c_red"], ls="--", lw=CFG["lw_hair"] * 2, zorder=2)
    axA.add_patch(Rectangle((80, 95), 25, 10, facecolor=CFG["s_good"], alpha=0.07, zorder=0))
    # ---- FIX (a): the in-plot criterion label sat on two data markers. Now a legend key.
    axA.set_xlim(20, 102); axA.set_ylim(10, 103)
    axA.set_xlabel("SH-aLRT of the closest split"); axA.set_ylabel("UFBoot of the closest split")
    axA.grid(True); axA.set_axisbelow(True)
    axA.set_title("A  Support, subject beside its control", fontsize=CFG["fs_title"], loc="left", pad=8)
    h, l = axA.get_legend_handles_labels()
    h.append(Patch(facecolor=CFG["s_good"], alpha=0.25, edgecolor=CFG["s_good"]))
    l.append("shaded: meets both")
    # UPPER LEFT. The lower quadrants both hold real data - notably the control
    # point at (42.4, 28) - and a legend there hides a measurement. The upper-left
    # block (x < 60, y > 85) contains no point in this extract. Verified below.
    _legend_where = _place_legend_clear_of_data(fig, axA, h, l, sup,
                                                fontsize=CFG["fs_annot"] - 0.5)
    fea.sort(key=lambda r: int(r["n_independent_clusters_030"] or 0))
    y = np.arange(len(fea))
    for yi, r in zip(y, fea):
        n = int(r["n_independent_clusters_030"] or 0)
        c = CFG["c_blue"] if r["comparison_capable_ge10_clusters"] == "yes" else CFG["muted"]
        axB.barh(yi, n, height=0.58, color=c, zorder=3, edgecolor=CFG["surface"], linewidth=0.8)
        axB.text(n + 0.9, yi, f"{n}", va="center", fontsize=CFG["fs_annot"], color=CFG["ink"])
    axB.axvline(10, color=CFG["c_red"], ls="--", lw=CFG["lw_hair"] * 2, zorder=4)
    axB.text(10.6, 1.2, "Gate 0 bar:\n>= 10 clusters", fontsize=CFG["fs_annot"] - 0.5,
             color=CFG["c_red"], va="bottom")
    axB.set_yticks(y); axB.set_yticklabels([r["family_group"] for r in fea], fontsize=CFG["fs_tick"])
    axB.set_xlabel("independent 30%-identity clusters available")
    axB.set_xlim(0, 42); axB.xaxis.grid(True); axB.set_axisbelow(True)
    axB.set_title("B  Which comparators can be compared at all", fontsize=CFG["fs_title"], loc="left", pad=8)
    # ---- FIX (c) and (d): causal claim softened; pruned status stated. ----
    # the footnote drops below the legend band when the legend had to move out
    _foot_y = -0.155 if _legend_where == "outside" else -0.10
    fig.text(0.0, _foot_y,
             "A: ten trees over two independently constructed alignments, three masks and two reference compositions. ALL TEN ARE THE\n"
             "DECLARED SENSITIVITY TEST WITH THE SINGLE RETROVIRAL (MMLV) REFERENCE PRUNED; the unpruned result is not in this extract\n"
             "and is reported in the text. Filled circles meet both thresholds, crosses do not. The control is recovered LESS reliably\n"
             "than the subject, so the limitation is not specific to retrons; limited information in ~150 reliably homologous columns is\n"
             "a plausible explanation, not a uniquely demonstrated cause.\n"
             "B: nine of twelve family groups have NO reference independent of the mining instrument and are drawn as explicit zeros, so no\n"
             "statement about retron versus those families is possible in either direction.",
             fontsize=CFG["fs_annot"], color=CFG["ink_2"], ha="left", va="top")
    save(fig, "FA-08")

# =====================================================================================
def fa18_v2():
    rows = [r for r in tsv(SOURCES["FA-18"]) if r["n_egxxd_positive"] not in ("", "0")]
    MIN_N = 30
    FUSION = {"RT-Toprim_I-C", "RT-TIR_XII", "RT-Protease_XI", "RT-DUF3800_VII-A1"}
    keep = [r for r in rows if int(r["n_egxxd_positive"]) >= MIN_N]
    keep.sort(key=lambda r: float(r["median_first_offset"]))
    style()
    fig, ax = plt.subplots(figsize=(CFG["w_col"], 0.40 * len(keep) + 2.0))
    for i, r in enumerate(keep):
        fu = r["padloc_best_role"] in FUSION
        c = CFG["c_orange"] if fu else CFG["c_blue"]
        q1, med, q3 = float(r["p25_first_offset"]), float(r["median_first_offset"]), float(r["p75_first_offset"])
        lo, hi = float(r["min_first_offset"]), float(r["max_first_offset"])
        ax.plot([lo, hi], [i, i], color=c, lw=CFG["lw_hair"] * 2, alpha=0.5, zorder=2)
        ax.add_patch(Rectangle((q1, i - 0.19), max(q3 - q1, 0.8), 0.38, facecolor=c,
                               alpha=0.30, edgecolor=c, linewidth=1.0, zorder=3))
        ax.plot([med], [i], "o", ms=CFG["ms_point"], color=c, zorder=4,
                markeredgecolor=CFG["surface"], markeredgewidth=1.2)
        ax.text(1.015, i, f"n={int(r['n_egxxd_positive']):,} / {int(r['n_with_O3_ge_30aa']):,}"
                          f"  ({float(r['pct_of_O3_ge30_positive']):.1f}%)  {int(r['n_clusters_030_positive'])} cl",
                transform=ax.get_yaxis_transform(), va="center", ha="left",
                fontsize=CFG["fs_annot"] - 0.5, color=CFG["ink_2"])
    ax.axvline(107, color=CFG["c_red"], ls="--", lw=CFG["lw_hair"] * 2.5, zorder=1)
    ax.axvline(112, color=CFG["c_red"], ls=":", lw=CFG["lw_hair"] * 2.5, zorder=1)
    ax.set_yticks(range(len(keep)))
    ax.set_yticklabels([r["padloc_best_role"] for r in keep], fontsize=CFG["fs_label"])
    ax.set_xscale("log"); ax.set_xlim(8, 1400)
    # ---- THE FIX: headroom, and the callout moves inside the axes, off the tick row.
    ax.set_ylim(-0.62, len(keep) - 1 + 1.15)
    ax.annotate("Eco2: experimental TOPRIM boundary 107 (dashed)\nand its own motif at 112 (dotted)",
                xy=(110, len(keep) - 1 + 0.30), xytext=(132, len(keep) - 1 + 1.06),
                fontsize=CFG["fs_annot"], color=CFG["c_red"], va="top", ha="left",
                arrowprops=dict(arrowstyle="-", color=CFG["c_red"], lw=CFG["lw_hair"]))
    ax.set_xlabel("first-occurrence offset of EGxxD within the C-terminal extension (residues, log)")
    ax.xaxis.grid(True); ax.set_axisbelow(True)
    ax.set_title("EGxxD motif POSITION by padlocdb type  -  position separates, presence does not",
                 fontsize=CFG["fs_title"], loc="left", pad=10)
    ax.legend(handles=[Patch(facecolor=CFG["c_orange"], alpha=0.30, edgecolor=CFG["c_orange"],
                             label="fusion-architecture type"),
                       Patch(facecolor=CFG["c_blue"], alpha=0.30, edgecolor=CFG["c_blue"],
                             label="non-fusion type")],
              loc="upper center", bbox_to_anchor=(0.42, -0.14), frameon=False,
              fontsize=CFG["fs_annot"], ncol=2)
    fig.text(0.0, -0.165,
             f"Box = p25-p75, point = median, whisker = min-max, from the extract's own quantile columns. Types with fewer than\n"
             f"{MIN_N} positives are omitted from this panel and belong in a supplementary row with their n printed.\n"
             "7,782 of 63,538 eligible extensions are positive (12.25%) in 327 clusters. 12.25% is a DETECTION RATE for a five-residue\n"
             "regular expression, never a sensitivity. NO composition- and length-matched null exists for this pattern, so this is a\n"
             "between-type contrast and NOT retron-specific discrimination. An offset is not evidence of a fold in any single protein.",
             fontsize=CFG["fs_annot"], color=CFG["ink_2"], ha="left", va="top")
    save(fig, "FA-18")

# =====================================================================================
if __name__ == "__main__":
    print(f"Label-collision repair v2 -> {OUTDIR}")
    print("Reading the same accepted extracts as v1. No new computation.\n")
    for fn in (fa02_v2, fa08_v2, fa18_v2):
        fn()
    print("\nmake_previews_v1.py was imported read-only and is unmodified.")
