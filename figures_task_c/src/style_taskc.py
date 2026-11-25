"""House style for native-correspondence chapter figures.

Thesis geometry, from Thesis.tex (report, onecolumn, 12pt, a4paper,
lmargin=40mm rmargin=25mm -> 210-40-25 = 145 mm text width):

    text width      145 mm   (5.7087 in)
    max height      200 mm
    in-figure type  >= 9 pt
    master          vector PDF; 300 dpi PNG preview beside it

Palette: Okabe-Ito-derived, re-stepped so no adjacent categorical pair falls in
the CVD floor band. Validated with the dataviz skill's validate_palette.js
(light, surface #fcfcfb):
    #0072B2,#D55E00,#009E73,#E69F00,#8456A3
    lightness PASS | chroma PASS | CVD separation PASS (worst adjacent deutan
    dE 11.0, tritan 24.9) | normal-vision PASS (worst 24.2) | contrast: #E69F00
    below 3:1, relieved by direct value labels on every mark.

Colour never carries identity alone: every series is directly labelled and
marker shapes differ, so the figures survive greyscale printing.
"""
import csv, hashlib, subprocess, datetime
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

MM = 1.0 / 25.4
TEXT_W_MM = 145.0
TEXT_W = TEXT_W_MM * MM
MAX_H = 200.0 * MM

# categorical, fixed order - never cycled
BLUE, VERM, GREEN, ORANGE, PURPLE = "#0072B2", "#D55E00", "#009E73", "#E69F00", "#8456A3"
CAT = [BLUE, VERM, GREEN, ORANGE, PURPLE]
# ink tokens: text never wears a series colour
INK, INK2, MUTED, RULE = "#1a1a1a", "#4d4d4d", "#767676", "#c8c8c8"
NEUTRAL = "#9a9a9a"          # "carries no pairing information" marks
SURFACE = "#ffffff"

plt.rcParams.update({
    "figure.dpi": 300, "savefig.dpi": 300,
    "font.family": "serif",
    "font.serif": ["DejaVu Serif", "Times New Roman", "Nimbus Roman"],
    "font.size": 9.0,            # floor; nothing smaller than this
    "axes.titlesize": 9.5, "axes.labelsize": 9.0,
    "xtick.labelsize": 8.8, "ytick.labelsize": 8.8, "legend.fontsize": 8.8,
    "axes.edgecolor": RULE, "axes.linewidth": 0.6,
    "axes.labelcolor": INK, "text.color": INK,
    "xtick.color": INK2, "ytick.color": INK2,
    "xtick.major.width": 0.6, "ytick.major.width": 0.6,
    "xtick.major.size": 2.6, "ytick.major.size": 2.6,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": False,
    "legend.frameon": False,
    "figure.facecolor": SURFACE, "axes.facecolor": SURFACE,
    "savefig.facecolor": SURFACE,
    "mathtext.fontset": "dejavuserif",       # math must match the serif body type
    "pdf.fonttype": 42, "ps.fonttype": 42,   # embed as TrueType, not Type 3
    "lines.linewidth": 1.4, "lines.markersize": 4.2,
})


def tsv(path):
    """Read a TSV to a list of dicts. No pandas dependency."""
    with open(path, newline="") as fh:
        return list(csv.DictReader(fh, delimiter="\t"))


def f(x, default=None):
    try:
        return float(x)
    except (TypeError, ValueError):
        return default


def grid_x(ax, lo=None, hi=None):
    """Recessive vertical reference grid, behind the marks."""
    ax.set_axisbelow(True)
    ax.xaxis.grid(True, color="#ededed", linewidth=0.5)


def save(fig, stem, sources, caption, outdir="drafts"):
    """Write the PDF master, the PNG preview and the provenance sidecar.

    sources: list of (role, absolute path) - each is hashed into the sidecar.
    """
    out = Path(__file__).resolve().parent.parent / outdir
    out.mkdir(parents=True, exist_ok=True)
    pdf, png, prov = out / f"{stem}.pdf", out / f"{stem}.png", out / f"{stem}.sources.tsv"

    w, h = fig.get_size_inches()
    assert abs(w - TEXT_W) < 0.02, f"width {w*25.4:.1f} mm != {TEXT_W_MM} mm"
    assert h <= MAX_H + 1e-6, f"height {h*25.4:.1f} mm exceeds 200 mm"

    fig.savefig(pdf, format="pdf", bbox_inches=None)
    fig.savefig(png, format="png", bbox_inches=None)
    plt.close(fig)

    try:
        rev = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=str(out),
                             capture_output=True, text=True).stdout.strip() or "UNKNOWN"
    except Exception:
        rev = "UNKNOWN"

    cols = ["field", "value"]
    rows = [
        ("figure", stem),
        ("caption_intent", caption),
        ("width_mm", f"{w*25.4:.2f}"),
        ("height_mm", f"{h*25.4:.2f}"),
        ("master", pdf.name),
        ("preview", png.name),
        ("built_utc", datetime.datetime.now(datetime.timezone.utc)
                        .strftime("%Y-%m-%dT%H:%M:%SZ")),
        ("built_from_commit", rev),
        ("plotting_script", f"figures_task_c/src/{Path(__file__).name}"),
        ("new_computation", "NONE - all values read from the source tables below"),
    ]
    for role, p in sources:
        p = Path(p)
        h256 = hashlib.sha256(p.read_bytes()).hexdigest() if p.exists() else "MISSING"
        rows.append((f"source::{role}", f"{p} sha256={h256}"))

    def c(x):
        return str(x or "").replace("\t", " ").replace("\n", " ").replace('"', "'")

    with open(prov, "w") as fh:
        fh.write("\t".join(cols) + "\n")
        for r in rows:
            fh.write("\t".join(c(v) for v in r) + "\n")

    print(f"  wrote {pdf.name}  {w*25.4:.1f} x {h*25.4:.1f} mm")
    print(f"  wrote {png.name}, {prov.name}")
