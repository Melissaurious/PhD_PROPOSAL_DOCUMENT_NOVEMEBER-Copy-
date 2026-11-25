#!/usr/bin/env python
# =====================================================================================
#  Task A molecular chapter - EXPLORATORY FIGURE PREVIEWS v1
#  2026-11-25. Authorised at Gate 3: "exploratory, editable previews of the six P1_CORE
#  figures: FA-01, FA-02, FA-03, FA-18, FA-08 and FA-11" plus "FA-17 as a candidate
#  main-text structural figure, potentially replacing FA-11".
#
#  *** THESE ARE PREVIEWS, NOT FINAL LAYOUTS. Aesthetics and scientific visual encoding
#      are the reviewer's call and are NOT settled here. ***
#
#  NO NEW SCIENTIFIC COMPUTATION. Every figure reads an existing source-backed extract,
#  listed in SOURCES below. The only arithmetic is percentages for display and the
#  quantile boxes that the extracts already carry as columns.
#
#  Run:  /home/borg/miniconda3/envs/retrons/bin/python make_previews_v1.py
#        (an existing conda env; nothing was installed)
#  Out:  one PDF (print, vector) + one PNG (screen) per figure, in this directory.
#
#  EDIT EVERYTHING IN THE CONFIG BLOCK. Nothing below it needs changing to restyle.
# =====================================================================================

import csv, os, math
from collections import defaultdict
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Patch
from matplotlib.lines import Line2D
import numpy as np

# =====================================================================================
#  CONFIG - the only block you need to touch
# =====================================================================================
CFG = dict(
    # ---- palette. Validated with the dataviz skill's validate_palette.js:
    #      3-slot all-pairs set PASSES lightness, chroma, CVD (worst dE 9.2) and
    #      normal-vision (worst dE 24.0). Aqua carries a sub-3:1 contrast WARN, so the
    #      relief rule applies: every aqua mark here also carries a visible label.
    c_blue      = "#2a78d6",   # categorical slot 1
    c_orange    = "#eb6834",   # categorical slot 2
    c_aqua      = "#1baf7a",   # categorical slot 3
    c_yellow    = "#eda100",   # slot 4 - adjacent-pairlist use only (bars/stacks)
    c_red       = "#e34948",   # slot 8
    # ---- status (fixed, never themed; always paired with a label)
    s_good      = "#0ca30c",
    s_warning   = "#fab219",
    s_critical  = "#d03b3b",
    # ---- ordinal blue ramp, light mode: start no lighter than step 250 (>= 2:1)
    ramp        = ["#86b6ef", "#5598e7", "#3987e5", "#2a78d6", "#256abf", "#184f95"],
    # ---- chrome & ink
    surface     = "#fcfcfb",
    ink         = "#0b0b0b",
    ink_2       = "#52514e",
    muted       = "#898781",
    grid        = "#e1e0d9",
    axis        = "#c3c2b7",
    # ---- type
    font        = "DejaVu Sans",
    fs_title    = 10.5,
    fs_label    = 8.5,
    fs_tick     = 8.0,
    fs_annot    = 7.5,
    # ---- geometry (inches). Thesis text block ~ 6.0 in; FA-03 is the one full-width figure.
    w_col       = 6.0,
    w_full      = 7.2,
    bar_h       = 0.30,
    lw_mark     = 2.0,
    lw_hair     = 0.6,
    ms_point    = 8.0,
    dpi_png     = 200,
    # ---- output
    outdir      = os.path.dirname(os.path.abspath(__file__)),
    save_pdf    = True,
    save_png    = True,
)

# =====================================================================================
#  SOURCES - every input is an existing file. Nothing is generated.
# =====================================================================================
FD  = "/home/borg/retron-rt-ncrna-compatibility-FINAL/REVIEW/OVERLEAF_TASK_A/05_VISUALS_AND_FEATURES/figure_data_thesis_FD"
S0  = "/home/borg/retron-rt-ncrna-compatibility-FINAL/REVIEW/task_a_scientific_refinement_2026-11-25/STAGE0_v1/tables"
SOURCES = {
    "FA-01": f"{FD}/FD06_evidence_tiers.tsv",
    "FA-02": f"{FD}/FD10_rvt1_state_conservation.tsv",
    "FA-03": "recounts B-1/R-1/R-2 + S0H_s1_01_fulllength_fusion_by_label.tsv + P3 + FD03b (see FA03_DATA)",
    "FA-08": f"{FD}/FD19_p1_monophyly_support.tsv + {FD}/FD18_p1_reference_feasibility.tsv",
    "FA-11": f"{S0}/S0B_population_matched_models.tsv",   # frozen-census totals are constants below
    "FA-17": f"{FD}/FD03b_fold_assignment_by_representative.tsv",
    "FA-18": f"{FD}/FD02b_egxxd_offset_by_type_canonical.tsv",
}

def tsv(path):
    """Read a TSV, skipping '#' comment lines. Returns list[dict]."""
    with open(path, encoding="utf-8") as fh:
        rows = [l for l in fh if not l.startswith("#")]
    return list(csv.DictReader(rows, delimiter="\t"))

def style():
    plt.rcParams.update({
        "font.family": CFG["font"], "font.size": CFG["fs_label"],
        "figure.facecolor": CFG["surface"], "axes.facecolor": CFG["surface"],
        "savefig.facecolor": CFG["surface"],
        "axes.edgecolor": CFG["axis"], "axes.linewidth": CFG["lw_hair"],
        "axes.labelcolor": CFG["ink_2"], "axes.titlecolor": CFG["ink"],
        "xtick.color": CFG["muted"], "ytick.color": CFG["muted"],
        "xtick.labelsize": CFG["fs_tick"], "ytick.labelsize": CFG["fs_tick"],
        "grid.color": CFG["grid"], "grid.linewidth": CFG["lw_hair"],
        "axes.spines.top": False, "axes.spines.right": False,
        "pdf.fonttype": 42, "ps.fonttype": 42,   # editable text in the PDF
        "figure.autolayout": False,
    })

def finish(fig, fid, note):
    fig.text(0.005, 0.004, f"PREVIEW {fid} - not a final layout - {note}",
             fontsize=6.0, color=CFG["muted"], ha="left", va="bottom")
    for ext, on in (("pdf", CFG["save_pdf"]), ("png", CFG["save_png"])):
        if on:
            fig.savefig(os.path.join(CFG["outdir"], f"{fid}_preview_v1.{ext}"),
                        bbox_inches="tight", dpi=CFG["dpi_png"] if ext == "png" else None)
    plt.close(fig)
    print(f"  wrote {fid}_preview_v1.pdf / .png")

# =====================================================================================
#  FA-01 - the evidence gap. Horizontal strip, log axis, grouped by EVIDENCE CLASS.
#  Pitfall enforced: NOT a funnel. Classes are overlapping evidence types, not stages.
#  Cluster count printed beside every protein count.
# =====================================================================================
def fa01():
    rows = {r["tier"]: r for r in tsv(SOURCES["FA-01"])}
    # (label, n_proteins, n_clusters, evidence class, colour)
    EXP, ANN, PRED, NOT = "experiment", "profile annotation", "prediction", "not an RT"
    bars = [
        ("Deposited structure, sequence-identical",
         int(rows["1_EXPERIMENTALLY_SUPPORTED_RETRON_RT"]["n_canonical"]),
         int(rows["1_EXPERIMENTALLY_SUPPORTED_RETRON_RT"]["n_clusters_030_canonical"]), EXP),
        ("Fused effector domain at a curated threshold",
         int(rows["2_STRONG_LINEAGE_ARCHITECTURE_EVIDENCE"]["n_canonical"]),
         int(rows["2_STRONG_LINEAGE_ARCHITECTURE_EVIDENCE"]["n_clusters_030_canonical"]), ANN),
        ("Generic RT evidence, retron association unresolved",
         int(rows["3_GENERIC_RT_RETRON_ASSOCIATION_UNRESOLVED"]["n_canonical"]),
         int(rows["3_GENERIC_RT_RETRON_ASSOCIATION_UNRESOLVED"]["n_clusters_030_canonical"]), ANN),
        # Tier 4 is TWO rows in the extract with OVERLAPPING cluster sets: 2,332 + 1,309 = 3,641
        # incidences against a distinct union of 3,303 (N.TIER.4). They are shown separately and
        # NEVER summed - the same incidence-versus-union trap the reviewer caught in N.ARCH.19.
        ("Not assessable: no RT domain at the curated threshold",
         int(rows["4_NOT_ASSESSABLE_NO_RT_DOMAIN_AT_GA"]["n_canonical"]),
         int(rows["4_NOT_ASSESSABLE_NO_RT_DOMAIN_AT_GA"]["n_clusters_030_canonical"]), ANN),
        ("Not assessable: an exact substring of a longer corpus RT",
         int(rows["4_NOT_ASSESSABLE_FRAGMENT"]["n_canonical"]),
         int(rows["4_NOT_ASSESSABLE_FRAGMENT"]["n_clusters_030_canonical"]), ANN),
        ("Exact full-length predicted model", 6172, 877, PRED),       # N.EST.1
        ("AlphaFold3 model extracted", 19, None, PRED),               # N.AF3.1 / CL-29
        ("Accessory protein, not an RT",
         int(rows["5_ACCESSORY_OR_NOT_AN_RT"]["n_canonical"]),
         int(rows["5_ACCESSORY_OR_NOT_AN_RT"]["n_clusters_030_canonical"]), NOT),
    ]
    col = {EXP: CFG["c_red"], ANN: CFG["c_blue"], PRED: CFG["c_orange"], NOT: CFG["muted"]}
    style()
    fig, ax = plt.subplots(figsize=(CFG["w_col"], 0.46 * len(bars) + 1.45))
    y = np.arange(len(bars))[::-1]
    for yi, (lab, n, nc, cls) in zip(y, bars):
        ax.barh(yi, n, height=CFG["bar_h"] * 2, color=col[cls], zorder=3,
                edgecolor=CFG["surface"], linewidth=1.0)
        txt = f"{n:,}" + (f"   ({nc:,} clusters)" if nc else "   (clusters n/a)")
        ax.text(n * 1.25, yi, txt, va="center", ha="left",
                fontsize=CFG["fs_annot"], color=CFG["ink"])
    ax.set_yticks(y); ax.set_yticklabels([b[0] for b in bars], fontsize=CFG["fs_label"],
                                         color=CFG["ink_2"])
    ax.set_xscale("log"); ax.set_xlim(1, 2.2e6)
    ax.set_xlabel("canonical proteins (log scale)  -  denominator 78,287 in 5,598 clusters")
    ax.xaxis.grid(True, zorder=0); ax.set_axisbelow(True)
    ax.set_title("Evidence classes supporting 78,287 canonical retron-labelled RTs",
                 fontsize=CFG["fs_title"], loc="left", pad=10)
    ax.legend(handles=[Patch(facecolor=col[k], label=k) for k in (EXP, ANN, PRED, NOT)],
              loc="upper center", bbox_to_anchor=(0.5, -0.16), frameon=False,
              fontsize=CFG["fs_annot"], ncol=4)
    fig.text(0.0, -0.165,
             "Overlapping evidence types, NOT successive filters, and the cluster counts are NOT additive - the two\n"
             "not-assessable rows share clusters (2,332 + 1,309 incidences against 3,303 distinct). 6,172 predicted models\n"
             "are hypotheses, not support. Eco2 (9I2G) and Ec86 (8QBK) are not members of this population.",
             fontsize=CFG["fs_annot"], color=CFG["ink_2"], ha="left", va="top")
    finish(fig, "FA-01", "4 experimentally supported proteins in 2 clusters")

# =====================================================================================
#  FA-02 - 205-state conservation + entropy track + the coverage band.
#  Two stacked panels sharing x. NOT a dual axis.
# =====================================================================================
def fa02():
    rows = tsv(SOURCES["FA-02"])
    st  = np.array([int(r["rvt1_state"]) for r in rows])
    cons= np.array([float(r["modal_frac_of_assessable"]) for r in rows])
    ent = np.array([float(r["shannon_entropy_bits"]) for r in rows])
    qual= np.array([r["column_quality"] for r in rows])
    style()
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(CFG["w_col"], 4.1), sharex=True,
                                   gridspec_kw=dict(height_ratios=[2.1, 1.0], hspace=0.12))
    # --- the Eco2 coverage band: RVT_1 covers 58.4% of the experimental RT domain (N.RT.14).
    #     EDITABLE: the band is indicative of WHICH PART is covered, not a measured interval.
    ax1.axvspan(1, 205, color=CFG["c_blue"], alpha=0.05, zorder=0)
    for a in (ax1, ax2):
        for s in (154, 155):
            a.axvline(s, color=CFG["c_red"], lw=CFG["lw_hair"] * 2, ls="-", alpha=0.55, zorder=1)
        for s in st[qual == "LOW"]:
            a.axvline(s, color=CFG["muted"], lw=0.4, alpha=0.18, zorder=0)
    ax1.plot(st, cons, color=CFG["c_blue"], lw=CFG["lw_mark"], zorder=3)
    ax1.set_ylim(0, 1.04); ax1.set_ylabel("modal-residue fraction\nof the assessable set")
    ax1.yaxis.grid(True); ax1.set_axisbelow(True)
    for s, lab in ((154, "D 0.9992"), (155, "D 0.9953")):
        ax1.annotate(f"state {s}\n{lab}", xy=(s, 1.0), xytext=(s - 46, 0.60),
                     fontsize=CFG["fs_annot"], color=CFG["ink"],
                     arrowprops=dict(arrowstyle="-", color=CFG["c_red"], lw=CFG["lw_hair"]))
    ax1.annotate("state 74\nD 0.9990 (non-catalytic control)", xy=(74, 0.999), xytext=(14, 0.26),
                 fontsize=CFG["fs_annot"], color=CFG["ink_2"],
                 arrowprops=dict(arrowstyle="-", color=CFG["muted"], lw=CFG["lw_hair"]))
    ax1.set_title("Residue conservation across the 205 RVT_1 match states",
                  fontsize=CFG["fs_title"], loc="left", pad=8)
    ax2.plot(st, ent, color=CFG["c_orange"], lw=CFG["lw_mark"], zorder=3)
    ax2.set_ylabel("Shannon entropy\n(bits)"); ax2.set_xlabel("RVT_1 match state  (1-205)  -  MATCH STATES, NOT RESIDUES")
    ax2.yaxis.grid(True); ax2.set_axisbelow(True); ax2.set_xlim(0, 206)
    fig.text(0.0, -0.045,
             "Assessable in 67,821 of 78,287 proteins (86.63%) across 3,684 of 5,598 clusters; each state has its own denominator.\n"
             "Grey hairlines mark the 23 of 205 columns failing two-alignment concordance. The frame covers 58.4% of Eco2's\n"
             "experimentally defined RT domain and the region of highest observed RNA contact (auth 263-368) lies OUTSIDE it.",
             fontsize=CFG["fs_annot"], color=CFG["ink_2"], ha="left", va="top")
    finish(fig, "FA-02", "match-state frame; absence of an assessment is coverage")

# =====================================================================================
#  FA-03 - the 4x5 instrument x class matrix. THE HEADLINE EXHIBIT, full width.
#  Pitfall enforced: NO shared numeric axis across instruments - the five columns have
#  four different units, so each cell carries its own n/N text and an OUTCOME glyph.
#  Provenance of every cell is in the FA03_DATA table below.
# =====================================================================================
FA03_COLS = [
    ("Pfam 6-model panel\nat per-model GA\n(protein)",            "canonical protein"),
    ("Complete 21,979-profile\nlibrary, full length\n(protein)",  "canonical protein"),
    ("InterProScan\n14 member databases\n(protein x db x sig)",   "annotation concordance"),
    ("HH-suite HMM-HMM\nvs UniRef30\n(query profile)",            "query profile"),
    ("Predicted-model fold\nassignment\n(representative)",        "modelled representative"),
]
# outcome classes -> (colour, label). Status colours; always paired with the text.
OUT = {
    "det":  (CFG["c_blue"],   "detected"),
    "sup":  (CFG["s_good"],   "supported by this instrument"),
    "nd":   (CFG["c_orange"], "not detected by this instrument"),
    "na":   ("#e8e7e1",       "not run on this class"),
}
#            label              col0                 col1                col2                   col3                        col4
FA03_DATA = [
 ("XII  RT-TIR",       ("det","1,023 / 1,879\n54.44%"), ("det","995 / 2,228\n44.66%"), ("sup","6 databases\n2 structure-derived"), ("sup","controls pass\n98.2-98.3%"), ("sup","6 of 7 reps\ncanonical stratum")),
 ("XI   RT-Protease",  ("det","1,551 / 5,967\n25.99%"), ("det","1,509 / 6,158\n24.50%"), ("sup","5 databases\n+ His active site\nn=98"), ("sup","controls pass\n99.4 / 99.9%"), ("sup","6 of 9 reps")),
 ("I-C  RT-Toprim",    ("nd", "2 / 7,898\n0.03%"),      ("nd", "2 / 8,760\n0.02%"),     ("na", "not run"),                         ("sup","Eco2 control 95.7%\ngenuine remote test"), ("sup","11 of 11 reps\nmargin 0.24-0.39")),
 ("VII-A1 RT-DUF3800", ("nd", "0 / 267\n0.00%"),        ("nd", "0 / 257\n0.00%"),       ("na", "not run"),                         ("sup","family association\n9 of 16 vs 0 of 16"), ("nd", "0 of 3 reps\nmargin 0.07-0.08")),
]
def fa03():
    style()
    nrow, ncol = len(FA03_DATA), len(FA03_COLS)
    fig, ax = plt.subplots(figsize=(CFG["w_full"], 0.98 * nrow + 2.0))
    ax.set_xlim(0, ncol); ax.set_ylim(0, nrow); ax.invert_yaxis(); ax.axis("off")
    for j, (hdr, _) in enumerate(FA03_COLS):
        ax.text(j + 0.5, -0.10, hdr, ha="center", va="bottom",
                fontsize=CFG["fs_annot"] - 0.8, color=CFG["ink"], linespacing=1.5)
    for i, row in enumerate(FA03_DATA):
        ax.text(-0.06, i + 0.5, row[0], ha="right", va="center",
                fontsize=CFG["fs_label"], color=CFG["ink"], family="monospace")
        for j, (cls, txt) in enumerate(row[1:]):
            c, _ = OUT[cls]
            ax.add_patch(Rectangle((j + 0.03, i + 0.06), 0.94, 0.88,
                                   facecolor=c, alpha=0.16 if cls != "na" else 1.0,
                                   edgecolor=c if cls != "na" else "#d9d8d2",
                                   linewidth=1.1, zorder=2))
            ax.text(j + 0.5, i + 0.5, txt, ha="center", va="center",
                    fontsize=CFG["fs_annot"], color=CFG["ink"] if cls != "na" else CFG["muted"],
                    linespacing=1.5, zorder=3)
    ax.set_title("The four asserted RT-fused effector classes, across five instruments",
                 fontsize=CFG["fs_title"], loc="left", pad=52)
    ax.legend(handles=[Patch(facecolor=OUT[k][0], alpha=0.16 if k != "na" else 1.0,
                             edgecolor=OUT[k][0] if k != "na" else "#d9d8d2", label=OUT[k][1])
                       for k in ("det", "sup", "nd", "na")],
              loc="upper center", bbox_to_anchor=(0.5, -0.03), frameon=False,
              fontsize=CFG["fs_annot"], ncol=4)
    fig.text(0.0, -0.135,
             "Each cell carries the denominator that instrument actually searched; the five columns have four different counting\n"
             "units and NO shared numeric scale. Detection at a curated gathering threshold tracks the breadth of the curated model,\n"
             "not the presence of the domain. Multi-database agreement is annotation-level concordance, not independent biochemical\n"
             "validation. A predicted fold is a computational hypothesis. No cell is experimental evidence.",
             fontsize=CFG["fs_annot"], color=CFG["ink_2"], ha="left", va="top")
    finish(fig, "FA-03", "XI is 1,551 (erratum E-01), not 1,554")

# =====================================================================================
#  FA-18 - EGxxD offsets by type, with the two Eco2 reference lines.
#  Boxes built from the quantile columns the extract already carries.
# =====================================================================================
def fa18():
    rows = [r for r in tsv(SOURCES["FA-18"]) if r["n_egxxd_positive"] not in ("", "0")]
    MIN_N = 30                     # EDITABLE: main-panel inclusion threshold
    FUSION = {"RT-Toprim_I-C", "RT-TIR_XII", "RT-Protease_XI", "RT-DUF3800_VII-A1"}
    keep = [r for r in rows if int(r["n_egxxd_positive"]) >= MIN_N]
    keep.sort(key=lambda r: float(r["median_first_offset"]))
    style()
    fig, ax = plt.subplots(figsize=(CFG["w_col"], 0.40 * len(keep) + 2.0))
    for i, r in enumerate(keep):
        y = i
        fu = r["padloc_best_role"] in FUSION
        c = CFG["c_orange"] if fu else CFG["c_blue"]
        q1, med, q3 = float(r["p25_first_offset"]), float(r["median_first_offset"]), float(r["p75_first_offset"])
        lo, hi = float(r["min_first_offset"]), float(r["max_first_offset"])
        ax.plot([lo, hi], [y, y], color=c, lw=CFG["lw_hair"] * 2, alpha=0.5, zorder=2)
        ax.add_patch(Rectangle((q1, y - 0.19), max(q3 - q1, 0.8), 0.38, facecolor=c,
                               alpha=0.30, edgecolor=c, linewidth=1.0, zorder=3))
        ax.plot([med], [y], "o", ms=CFG["ms_point"], color=c, zorder=4,
                markeredgecolor=CFG["surface"], markeredgewidth=1.2)
        ax.text(1.015, y, f"n={int(r['n_egxxd_positive']):,} / {int(r['n_with_O3_ge_30aa']):,}"
                          f"  ({float(r['pct_of_O3_ge30_positive']):.1f}%)  {int(r['n_clusters_030_positive'])} cl",
                transform=ax.get_yaxis_transform(), va="center", ha="left",
                fontsize=CFG["fs_annot"] - 0.5, color=CFG["ink_2"])
    ax.axvline(107, color=CFG["c_red"], ls="--", lw=CFG["lw_hair"] * 2.5, zorder=1)
    ax.axvline(112, color=CFG["c_red"], ls=":", lw=CFG["lw_hair"] * 2.5, zorder=1)
    ax.annotate("Eco2: experimental TOPRIM boundary 107 (dashed)\nand its own motif at 112 (dotted)",
                xy=(110, -0.78), xytext=(118, -1.05), fontsize=CFG["fs_annot"], color=CFG["c_red"],
                annotation_clip=False,
                arrowprops=dict(arrowstyle="-", color=CFG["c_red"], lw=CFG["lw_hair"]))
    ax.set_yticks(range(len(keep)))
    ax.set_yticklabels([r["padloc_best_role"] for r in keep], fontsize=CFG["fs_label"])
    ax.set_xscale("log"); ax.set_xlim(8, 1400)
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
    finish(fig, "FA-18", "between-type position contrast; no matched null")

# =====================================================================================
#  FA-08 - two panels: support beside its method control, and reference feasibility.
#  Pitfall enforced: the control is NEVER omitted; the nine zero-reference families are
#  drawn as explicit zeros.
# =====================================================================================
def fa08():
    sup = tsv(f"{FD}/FD19_p1_monophyly_support.tsv")
    fea = tsv(f"{FD}/FD18_p1_reference_feasibility.tsv")
    style()
    fig, (axA, axB) = plt.subplots(1, 2, figsize=(CFG["w_full"], 3.6),
                                   gridspec_kw=dict(width_ratios=[1.18, 1.0], wspace=0.42))
    # ---- Panel A: SH-aLRT vs UFBoot per tree, retron vs the group II intron control
    fam_c = {"retron": CFG["c_blue"], "group_II_intron": CFG["c_orange"]}
    fam_l = {"retron": "retron (subject)", "group_II_intron": "group II intron (method control)"}
    for fam in ("retron", "group_II_intron"):
        xs = [float(r["closest_split_sh_alrt"]) for r in sup if r["family_group"] == fam and r["closest_split_sh_alrt"]]
        ys = [float(r["closest_split_ufboot"]) for r in sup if r["family_group"] == fam and r["closest_split_ufboot"]]
        mk = ["o" if r["meets_joint_support_criterion"] == "yes" else "X"
              for r in sup if r["family_group"] == fam and r["closest_split_sh_alrt"]]
        for x, y, m in zip(xs, ys, mk):
            axA.plot([x], [y], m, ms=CFG["ms_point"] + (1.5 if m == "o" else 0.5),
                     color=fam_c[fam], markeredgecolor=CFG["surface"], markeredgewidth=1.0,
                     zorder=4, alpha=0.9)
        n_meet = sum(1 for r in sup if r["family_group"] == fam and r["meets_joint_support_criterion"] == "yes")
        n_tot  = sum(1 for r in sup if r["family_group"] == fam and r["closest_split_sh_alrt"])
        axA.plot([], [], "o", color=fam_c[fam], label=f"{fam_l[fam]}:  {n_meet} of {n_tot} meet both")
    axA.axvline(80, color=CFG["c_red"], ls="--", lw=CFG["lw_hair"] * 2, zorder=2)
    axA.axhline(95, color=CFG["c_red"], ls="--", lw=CFG["lw_hair"] * 2, zorder=2)
    axA.add_patch(Rectangle((80, 95), 25, 10, facecolor=CFG["s_good"], alpha=0.07, zorder=0))
    axA.text(81.5, 96.5, "meets the declared\njoint criterion", fontsize=CFG["fs_annot"] - 0.5,
             color=CFG["ink_2"], va="bottom")
    axA.set_xlim(20, 102); axA.set_ylim(10, 103)
    axA.set_xlabel("SH-aLRT of the closest split"); axA.set_ylabel("UFBoot of the closest split")
    axA.grid(True); axA.set_axisbelow(True)
    axA.set_title("A  Support, subject beside its control", fontsize=CFG["fs_title"], loc="left", pad=8)
    axA.legend(loc="lower left", frameon=False, fontsize=CFG["fs_annot"] - 0.5)
    # ---- Panel B: independent clusters per comparator family, with the >=10 bar
    fea.sort(key=lambda r: int(r["n_independent_clusters_030"] or 0))
    y = np.arange(len(fea))
    for yi, r in zip(y, fea):
        n = int(r["n_independent_clusters_030"] or 0)
        ok = r["comparison_capable_ge10_clusters"] == "yes"
        c = CFG["c_blue"] if ok else CFG["muted"]
        axB.barh(yi, n, height=0.58, color=c, zorder=3, edgecolor=CFG["surface"], linewidth=0.8)
        axB.text(n + 0.9, yi, f"{n}", va="center", fontsize=CFG["fs_annot"], color=CFG["ink"])
    axB.axvline(10, color=CFG["c_red"], ls="--", lw=CFG["lw_hair"] * 2, zorder=4)
    axB.text(10.6, 1.2, "Gate 0 bar:\n>= 10 clusters", fontsize=CFG["fs_annot"] - 0.5,
             color=CFG["c_red"], va="bottom")
    axB.set_yticks(y); axB.set_yticklabels([r["family_group"] for r in fea], fontsize=CFG["fs_tick"])
    axB.set_xlabel("independent 30%-identity clusters available")
    axB.set_xlim(0, 42); axB.xaxis.grid(True); axB.set_axisbelow(True)
    axB.set_title("B  Which comparators can be compared at all", fontsize=CFG["fs_title"], loc="left", pad=8)
    fig.text(0.0, -0.10,
             "A: ten trees over two independently constructed alignments, three masks and two reference compositions. Filled circles meet\n"
             "both thresholds, crosses do not. THE CONTROL IS RECOVERED LESS RELIABLY THAN THE SUBJECT, which localises the limit to the\n"
             "information content of ~150 reliably homologous columns rather than to anything specific to retrons.\n"
             "B: nine of twelve family groups have NO reference independent of the mining instrument and are drawn as explicit zeros, so no\n"
             "statement about retron versus those families is possible in either direction.",
             fontsize=CFG["fs_annot"], color=CFG["ink_2"], ha="left", va="top")
    finish(fig, "FA-08", "control plotted with equal prominence")

# =====================================================================================
#  FA-11 - the unit collapse. A GENUINELY NESTED set of units, unlike FA-01.
#  Each step names its own counting unit.
# =====================================================================================
def fa11():
    rows = tsv(SOURCES["FA-11"])
    files = sum(int(r["n_structure_files"]) for r in rows)
    prot  = len(rows)
    clus  = len({r["cluster_rep_030"] for r in rows})
    steps = [  # (value, unit label, source)
        (44608, "readable files in the frozen census",            "frozen 97-collection census"),
        (20501, "L3 sequence multisets",                          "frozen census, reproduced exactly"),
        (20280, "distinct chain sequences",                       "frozen census"),
        (files, "structure files for matched proteins",            "S0B, summed"),
        (prot,  "distinct canonical Task A proteins",              "S0B"),
        (clus,  "30%-identity clusters",                           "S0B"),
    ]
    style()
    fig, ax = plt.subplots(figsize=(CFG["w_col"], 0.52 * len(steps) + 2.2))
    y = np.arange(len(steps))[::-1]
    ramp = CFG["ramp"]
    for i, (yi, (v, unit, src)) in enumerate(zip(y, steps)):
        ax.barh(yi, v, height=0.52, color=ramp[min(i, len(ramp) - 1)], zorder=3,
                edgecolor=CFG["surface"], linewidth=1.0)
        ax.text(v * 1.14, yi, f"{v:,}", va="center", fontsize=CFG["fs_annot"], color=CFG["ink"])
        ax.text(1.15, yi, unit, va="center", ha="left", fontsize=CFG["fs_annot"],
                color=CFG["ink"] if i < 3 else "#ffffff", zorder=5)
    ax.set_yticks([]); ax.set_xscale("log"); ax.set_xlim(1, 1.6e5)
    ax.set_xlabel("count (log scale)  -  SIX DIFFERENT COUNTING UNITS, NEVER POOLED")
    ax.xaxis.grid(True); ax.set_axisbelow(True)
    ax.set_title("The structure estate: what is on disk, what is distinct, what is usable",
                 fontsize=CFG["fs_title"], loc="left", pad=10)
    cz = [f"{files:,} files / {prot:,} proteins = {files/prot:.4f} files per protein",
          "no PAE anywhere: no orientation-CONFIDENCE estimate for any model",
          "1,397 of 5,109 models C-terminally truncated at exactly 398 residues",
          "AlphaFold3: 30,289 flagged, 19 extracted, and biased by type"]
    for k, t in enumerate(cz):
        ax.text(1.15, -0.95 - 0.42 * k, "-  " + t, transform=ax.get_yaxis_transform(),
                fontsize=CFG["fs_annot"], color=CFG["ink_2"], va="top")
    ax.text(1.15, -0.55, "CEILINGS", transform=ax.get_yaxis_transform(),
            fontsize=CFG["fs_annot"], color=CFG["ink"], va="top", weight="bold")
    finish(fig, "FA-11", "availability is not support")

# =====================================================================================
#  FA-17 - candidate main-text structural figure (may replace FA-11).
#  Paired panels, one measure each: TM to the expected target, and the assignment margin.
# =====================================================================================
def fa17():
    rows = tsv(SOURCES["FA-17"])
    EXPECT = {"I-C": "ECO2_TOPRIM", "XI": "TRYPSIN_4INL_A", "XII": "TIR2_8ISZ_B",
              "VII-A1": "RNASEHII_2ETJ_A", "ECO2": "ECO2_TOPRIM"}
    def grp(s):
        if s.startswith("ECO2"): return "Eco2 control"
        if s.startswith("I-C"):  return "I-C"
        if s.startswith("XI_") or s == "XI": return "XI"
        if s.startswith("XII"):  return "XII"
        if s.startswith("VII"):  return "VII-A1"
        return s
    order = ["Eco2 control", "I-C", "XI", "XII", "VII-A1"]
    byg = defaultdict(list)
    for r in rows:
        byg[grp(r["stratum"])].append(r)
    style()
    fig, (axL, axR) = plt.subplots(1, 2, figsize=(CFG["w_full"], 3.9), sharey=True,
                                   gridspec_kw=dict(width_ratios=[1.0, 1.0], wspace=0.08))
    ylab, yi = [], 0
    for g in order:
        rs = byg.get(g, [])
        if not rs: continue
        for r in sorted(rs, key=lambda r: -float(r["TM_tnorm_assigned"])):
            exp = EXPECT.get(g, "")
            hit = (r["assigned_target"] == exp) and g != "VII-A1"
            c = CFG["c_blue"] if hit else CFG["c_orange"]
            axL.plot([float(r["TM_tnorm_assigned"])], [yi], "o", ms=CFG["ms_point"], color=c,
                     markeredgecolor=CFG["surface"], markeredgewidth=1.0, zorder=4)
            axR.plot([float(r["margin_over_runner_up"])], [yi], "o", ms=CFG["ms_point"], color=c,
                     markeredgecolor=CFG["surface"], markeredgewidth=1.0, zorder=4)
            ylab.append(f"{g}  {r['predictor'][:6]}")
            yi += 1
        ylab.append(""); yi += 1
    for ax, xl, tt in ((axL, "target-normalised TM to the assigned target", "A  Structural similarity"),
                       (axR, "margin over the next-best of four candidate targets", "B  Assignment margin")):
        ax.set_xlabel(xl); ax.grid(True); ax.set_axisbelow(True)
        ax.set_title(tt, fontsize=CFG["fs_title"], loc="left", pad=8)
    axR.axvline(0.10, color=CFG["c_red"], ls="--", lw=CFG["lw_hair"] * 2)
    axR.text(0.105, yi - 1.5, "VII-A1's best candidate sits\nbelow any assignment margin\n(0.075-0.082)",
             fontsize=CFG["fs_annot"] - 0.5, color=CFG["ink_2"], va="top")
    axL.set_yticks(range(len(ylab))); axL.set_yticklabels(ylab, fontsize=CFG["fs_tick"] - 1.2)
    axL.set_ylim(-1, yi); axL.set_xlim(0.40, 1.02); axR.set_xlim(0, 0.52)
    axL.legend(handles=[Line2D([], [], marker="o", ls="", color=CFG["c_blue"],
                               label="assigned to the class's expected target"),
                        Line2D([], [], marker="o", ls="", color=CFG["c_orange"],
                               label="assigned elsewhere, or no assignment")],
               loc="lower left", frameon=False, fontsize=CFG["fs_annot"] - 0.5)
    fig.text(0.0, -0.065,
             "One point per modelled representative. ESMFold and AlphaFold3 are POOLED and are not independent of one another; the\n"
             "representatives are a DESIGNED SELECTION, so these are not class rates. A PREDICTED FOLD IS A COMPUTATIONAL HYPOTHESIS,\n"
             "not an experimental determination. Only four candidate targets were offered, which bounds what could be assigned at all.\n"
             "The Eco2 control recovers its own TOPRIM domain at TM 0.972; predicted Eco2 agrees with deposited 9I2G at TM 0.921\n"
             "full-length and 0.974 over the core, which bounds the method. Name the stratum: type XII is 6 of 7 canonical, 6 of 10 pooled.",
             fontsize=CFG["fs_annot"], color=CFG["ink_2"], ha="left", va="top")
    finish(fig, "FA-17", "representative unit; prediction, not experiment")

# =====================================================================================
if __name__ == "__main__":
    print("Task A figure previews v1 - reading existing extracts only, no new computation\n")
    for fn in (fa01, fa02, fa03, fa18, fa08, fa11, fa17):
        try:
            fn()
        except Exception as e:
            print(f"  !! {fn.__name__} FAILED: {type(e).__name__}: {e}")
    print("\nSources read:")
    for k, v in SOURCES.items():
        print(f"  {k}: {v}")
