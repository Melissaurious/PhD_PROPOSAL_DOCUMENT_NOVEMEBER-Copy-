#!/usr/bin/env python
# =====================================================================================
#  FA-08_v3 - PRUNED versus UNPRUNED retron monophyly.   2026-11-25.
#
#  Authorised 2026-11-25. Reads ONLY the paired extract FD19b, which is itself a join of
#  three existing accepted tables. NO NEW PHYLOGENETIC ANALYSIS, no recomputation.
#
#  FA-08_v1 and FA-08_v2 are preserved untouched. This is an ALTERNATIVE for review and
#  is deliberately NOT referenced by the LaTeX manuscript.
#
#  WHAT THE FIGURE MUST KEEP SEPARATE, and does:
#    * topological clade recovery (panel A)  vs  branch support (panels B and C)
#    * SH-aLRT (panel B) vs UFBoot (panel C) - never merged into one "support" axis
#    * RC_A and RC_B reference compositions - drawn as separate blocks, never pooled
#    * retron SUBJECT vs group II intron METHOD CONTROL - both always shown
#    * unpruned vs pruned - open mark vs filled mark, the same way in every panel
#
#  THE CAVEAT THAT GOVERNS PANELS B AND C: the pruned table carries the FULL TREE's
#  support for whichever split is closest after pruning. Support was NOT re-estimated.
#  A change between open and filled therefore means THE CLOSEST SPLIT CHANGED IDENTITY,
#  not that a branch was rescored. This is printed on the figure.
#
#  EDIT THE CFG BLOCK. Nothing below it needs changing to restyle.
#  Run: /home/borg/miniconda3/envs/retrons/bin/python make_fa08_v3.py
# =====================================================================================
import csv, os, sys, importlib.util
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SRC  = os.path.join(HERE, "figure_data_v3", "FD19b_monophyly_pruned_vs_unpruned.tsv")
OUT  = os.path.join(HERE, "figures_v3_fa08")
os.environ["SOURCE_DATE_EPOCH"] = "1795996800"
os.makedirs(OUT, exist_ok=True)

spec = importlib.util.spec_from_file_location("make_previews_v1",
                                              os.path.join(HERE, "make_previews_v1.py"))
mp = importlib.util.module_from_spec(spec); sys.modules["make_previews_v1"] = mp
spec.loader.exec_module(mp)                       # read-only import for the palette
plt, Patch, Line2D = mp.plt, mp.Patch, mp.Line2D

# =====================================================================================
#  CFG - the only block you need to touch
# =====================================================================================
CFG = dict(
    c_subject = mp.CFG["c_blue"],      # retron
    c_control = mp.CFG["c_orange"],    # group II intron
    c_thresh  = mp.CFG["c_red"],
    ink       = mp.CFG["ink"], ink_2 = mp.CFG["ink_2"], muted = mp.CFG["muted"],
    surface   = mp.CFG["surface"], grid = mp.CFG["grid"], axis = mp.CFG["axis"],
    font      = mp.CFG["font"],
    fs_title  = 10.0, fs_label = 8.5, fs_tick = 7.8, fs_annot = 7.2,
    figw      = 8.6, row_h = 0.40, pad_h = 3.05,
    ms_glyph  = 8.5, ms_dumb = 7.0, lw_dumb = 1.6, lw_hair = 0.6,
    block_gap = 0.95,                  # vertical gap between the RC_A and RC_B blocks
    fam_off   = 0.165,                 # vertical offset separating the two families
    width_ratios = (1.30, 1.28, 1.28),
    dpi_png   = 300,
)
CONFIG_ORDER = ["ALN1_PROFILE_ANCHORED / MASK_A", "ALN1_PROFILE_ANCHORED / MASK_B",
                "ALN1_PROFILE_ANCHORED / MASK_C", "ALN2_DE_NOVO / M_GATEARM",
                "ALN2_DE_NOVO / trimal_gt08"]
COMPS = [("RC_A_POPULATION_FREE",  "RC_A  population-free composition"),
         ("RC_B_FULL_INDEPENDENT", "RC_B  full independent composition")]
SHORT = {"ALN1_PROFILE_ANCHORED / MASK_A": "ALN1 profile-anchored / mask A",
         "ALN1_PROFILE_ANCHORED / MASK_B": "ALN1 profile-anchored / mask B",
         "ALN1_PROFILE_ANCHORED / MASK_C": "ALN1 profile-anchored / mask C",
         "ALN2_DE_NOVO / M_GATEARM":       "ALN2 de novo / gate-arm mask",
         "ALN2_DE_NOVO / trimal_gt08":     "ALN2 de novo / trimAl gt08"}
FAMS = [("retron", "c_subject", "retron (subject)"),
        ("group_II_intron", "c_control", "group II intron (method control)")]

def load():
    rows = [l for l in open(SRC, encoding="utf-8") if not l.startswith("#")]
    return list(csv.DictReader(rows, delimiter="\t"))

def style():
    plt.rcParams.update({
        "font.family": CFG["font"], "font.size": CFG["fs_label"],
        "figure.facecolor": CFG["surface"], "axes.facecolor": CFG["surface"],
        "savefig.facecolor": CFG["surface"], "axes.edgecolor": CFG["axis"],
        "axes.linewidth": CFG["lw_hair"], "axes.labelcolor": CFG["ink_2"],
        "axes.titlecolor": CFG["ink"], "xtick.color": CFG["muted"],
        "ytick.color": CFG["muted"], "xtick.labelsize": CFG["fs_tick"],
        "ytick.labelsize": CFG["fs_tick"], "grid.color": CFG["grid"],
        "grid.linewidth": CFG["lw_hair"], "axes.spines.top": False,
        "axes.spines.right": False, "pdf.fonttype": 42, "figure.autolayout": False,
    })

def main():
    R = load()
    idx, labels = {}, []
    y = 0.0
    for ci, (comp, _) in enumerate(COMPS):
        for cfg in CONFIG_ORDER:
            idx[(comp, cfg)] = y; labels.append((y, SHORT[cfg])); y += 1.0
        y += CFG["block_gap"]
    ytop = y - CFG["block_gap"] - 0.4

    style()
    fig, (axA, axB, axC) = plt.subplots(
        1, 3, figsize=(CFG["figw"], CFG["row_h"] * len(idx) + CFG["pad_h"]),
        gridspec_kw=dict(width_ratios=CFG["width_ratios"], wspace=0.30))

    # ---------- Panel A : topology only -------------------------------------------
    XP = {("retron", "unpruned"): 0.0, ("retron", "pruned"): 1.20,
          ("group_II_intron", "unpruned"): 2.75, ("group_II_intron", "pruned"): 3.95}
    for r in R:
        yy = idx[(r["composition"], r["tree_config"])]
        for fam, ckey, _ in FAMS:
            if r["family_group"] != fam: continue
            for state in ("unpruned", "pruned"):
                v = r[f"{state}_verdict"]
                filled = (v == "IS_A_CLADE")
                axA.plot(XP[(fam, state)], yy, "s", ms=CFG["ms_glyph"],
                         color=CFG[ckey] if filled else CFG["surface"],
                         markeredgecolor=CFG[ckey], markeredgewidth=1.3, zorder=3)
    axA.set_xticks(list(XP.values()))
    axA.set_xticklabels(["unpruned", "pruned", "unpruned", "pruned"],
                        fontsize=CFG["fs_annot"], rotation=38, ha="right")
    axA.set_xlim(-0.85, 4.75)
    # the y-axis is inverted, so the TOP of the panel is the SMALLEST y
    axA.text(0.60, -0.82, "retron", ha="center", va="bottom", fontsize=CFG["fs_annot"],
             color=CFG["c_subject"], fontweight="bold")
    axA.text(3.35, -0.82, "GII control", ha="center", va="bottom", fontsize=CFG["fs_annot"],
             color=CFG["c_control"], fontweight="bold")
    axA.set_title("A  Clade recovery (topology)", fontsize=CFG["fs_title"], loc="left", pad=16)

    # ---------- Panels B and C : the two support statistics, never merged ----------
    for ax, col, thr, name in ((axB, "sh_alrt", 80, "SH-aLRT"),
                               (axC, "ufboot", 95, "UFBoot")):
        for r in R:
            yy = idx[(r["composition"], r["tree_config"])]
            for fam, ckey, _ in FAMS:
                if r["family_group"] != fam: continue
                off = -CFG["fam_off"] if fam == "retron" else CFG["fam_off"]
                u, p = float(r[f"unpruned_{col}"]), float(r[f"pruned_{col}"])
                if abs(u - p) > 1e-9:
                    ax.plot([u, p], [yy + off] * 2, "-", color=CFG[ckey],
                            lw=CFG["lw_dumb"], alpha=0.55, zorder=2)
                ax.plot(u, yy + off, "o", ms=CFG["ms_dumb"], color=CFG["surface"],
                        markeredgecolor=CFG[ckey], markeredgewidth=1.3, zorder=3)
                ax.plot(p, yy + off, "o", ms=CFG["ms_dumb"], color=CFG[ckey],
                        markeredgecolor=CFG[ckey], markeredgewidth=1.3, zorder=4)
        ax.axvline(thr, color=CFG["c_thresh"], ls="--", lw=CFG["lw_hair"] * 2, zorder=1)
        ax.text(thr - 1.5, -0.82, f"declared bar {thr}", color=CFG["c_thresh"],
                fontsize=CFG["fs_annot"], ha="right", va="bottom")
        ax.set_xlim(0, 104); ax.xaxis.grid(True); ax.set_axisbelow(True)
        ax.set_xlabel(f"{name} of the closest split")
        ax.set_title(f"{'B' if col=='sh_alrt' else 'C'}  {name}",
                     fontsize=CFG["fs_title"], loc="left", pad=16)

    for ax in (axA, axB, axC):
        ax.set_ylim(-0.95, ytop + 0.45); ax.invert_yaxis()
        ax.set_yticks([p for p, _ in labels])
        ax.set_yticklabels([t for _, t in labels] if ax is axA else [],
                           fontsize=CFG["fs_tick"])
        for ci, (comp, _) in enumerate(COMPS):
            lo = idx[(comp, CONFIG_ORDER[0])] - 0.5
            hi = idx[(comp, CONFIG_ORDER[-1])] + 0.5
            ax.axhspan(lo, hi, color=CFG["grid"], alpha=0.30, zorder=0)
    for comp, lab in COMPS:
        axA.text(-0.72, idx[(comp, CONFIG_ORDER[0])] - 0.72, lab,
                 fontsize=CFG["fs_annot"], color=CFG["ink"], fontweight="bold",
                 ha="left", va="center")

    # ---------- counts ------------------------------------------------------------
    def cnt(fam, comp, key, want):
        s = [r for r in R if r["family_group"] == fam and r["composition"] == comp]
        return sum(1 for r in s if r[key] == want), len(s)
    lines = []
    for fam, _, nm in FAMS:
        for comp, clab in COMPS:
            cu, n = cnt(fam, comp, "unpruned_verdict", "IS_A_CLADE")
            cp, _ = cnt(fam, comp, "pruned_verdict", "IS_A_CLADE")
            ju, _ = cnt(fam, comp, "unpruned_meets_joint", "yes")
            jp, _ = cnt(fam, comp, "pruned_meets_joint", "yes")
            lines.append(f"{nm:<34}{clab[:4]}   clade {cu}/{n} -> {cp}/{n}"
                         f"      joint criterion {ju}/{n} -> {jp}/{n}")
    # Descriptive wording only: states what the panels show, and does NOT assert that
    # pruning establishes monophyly or that the configurations are replicates.
    fig.suptitle("With and without the single retroviral reference: clade recovery "
                 "changes, the declared support criterion does not",
                 fontsize=CFG["fs_title"] + 1.0, x=0.012, ha="left", y=1.012)

    handles = [Line2D([], [], marker="s", ls="", ms=8, color=CFG["ink_2"],
                      markeredgecolor=CFG["ink_2"],
                      label="A:  filled = is a clade,  open = not a clade"),
               Line2D([], [], marker="o", ls="", ms=7, color=CFG["ink_2"],
                      markeredgecolor=CFG["ink_2"],
                      label="B, C:  filled = pruned,  open = unpruned"),
               Patch(facecolor=CFG["c_subject"], label="retron (subject)"),
               Patch(facecolor=CFG["c_control"], label="group II intron (method control)")]
    fig.legend(handles=handles, loc="upper left", bbox_to_anchor=(0.0, -0.002),
               bbox_transform=fig.transFigure, ncol=2, frameon=False,
               fontsize=CFG["fs_annot"])

    fig.text(0.0, -0.055, "\n".join(lines), fontsize=CFG["fs_annot"],
             color=CFG["ink"], ha="left", va="top", family="DejaVu Sans Mono")
    fig.text(0.0, -0.145,
        "The pruned taxon is the single retroviral reference (MMLV, PDB 5VBS), the recurrent obstruction in every RC_B tree and the most distant\n"
        "sequence in the set; 37 taxa remain after pruning. *** SUPPORT WAS NOT RE-ESTIMATED AFTER PRUNING. *** Panels B and C carry the FULL\n"
        "TREE's support for whichever split is closest, so a line between an open and a filled mark means THE CLOSEST SPLIT CHANGED IDENTITY, not\n"
        "that a branch was rescored; where no line is drawn the value is identical. CLADE RECOVERY IS NOT SUPPORT: in RC_B the retron arm moves\n"
        "from not-a-clade to a clade in all five trees with every support value UNCHANGED, and it still meets the declared joint criterion in only\n"
        "one. The group II intron control is unaffected by pruning in all ten trees, which is what makes the dependence specific to this reference\n"
        "rather than general. *** THE TEN TREES ARE NOT INDEPENDENT BIOLOGICAL REPLICATES *** - they are re-analyses of ONE reference set under\n"
        "different alignment, mask and composition choices, so counts out of ten describe method sensitivity, never evidential weight. The five\n"
        "RC_C_RETRON_ONLY trees are excluded: a family that is the whole tree has no separating bipartition and is NOT_TESTABLE, not negative.\n"
        "This comparison is DESCRIPTIVE. It does not establish retron monophyly, and pruning an obstructing outgroup cannot establish it.",
        fontsize=CFG["fs_annot"], color=CFG["ink_2"], ha="left", va="top")

    p = os.path.join(OUT, "FA-08_v3.png")
    fig.savefig(p, bbox_inches="tight", dpi=CFG["dpi_png"], metadata={"Software": None})
    plt.close(fig)
    print(f"  wrote {p}")

if __name__ == "__main__":
    print("FA-08_v3 - paired pruned/unpruned. Reads FD19b only; no new computation.\n")
    main()
