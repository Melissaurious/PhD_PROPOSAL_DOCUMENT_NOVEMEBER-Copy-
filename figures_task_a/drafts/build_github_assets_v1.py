#!/usr/bin/env python
# =====================================================================================
#  Task A molecular chapter - GitHub / Overleaf DRAFT FIGURE ASSETS, v1
#  2026-11-25.
#
#  WHAT THIS IS. A thin driver over the existing Stage 4 plotting script
#  make_previews_v1.py. It imports that script as a module and calls its seven figure
#  functions unchanged, so the scientific content, the denominators, the unit labels
#  and the caveat footnotes are EXACTLY those of the approved Stage 4 previews.
#
#  WHAT IT CHANGES, and only this:
#    1. the output directory      -> figures_task_a_v1/
#    2. the file names            -> FA-xx_draft_v1.pdf / .png   (versioned, stable)
#    3. the PNG resolution        -> 300 dpi (print floor) instead of the 200 dpi screen preview
#    4. the corner stamp         -> REMOVED (it collided with the x-axis label); the
#                                    draft marker moves to the file name, the PDF /Title
#                                    and the LaTeX caption instead
#    5. SOURCE_DATE_EPOCH        -> fixed, so a rebuild is BYTE-IDENTICAL and the
#                                    sha256 in the manifest is reproducible
#
#  WHAT IT DOES NOT DO. No new scientific computation. No change to any extract, any
#  register, any caption text, any figure geometry or any visual encoding. It does not
#  write to make_previews_v1.py and does not touch the seven *_preview_v1.* files.
#
#  Run: /home/borg/miniconda3/envs/retrons/bin/python build_github_assets_v1.py
# =====================================================================================

import os, sys, json, hashlib, importlib.util, subprocess

HERE    = os.path.dirname(os.path.abspath(__file__))
SCRIPT  = os.path.join(HERE, "make_previews_v1.py")
OUTDIR  = os.path.join(HERE, "figures_task_a_v1")
VERSION = "v1"
DATE    = "2026-11-25"

# Fixed epoch -> deterministic PDF /CreationDate. 2026-11-25T00:00:00Z.
os.environ["SOURCE_DATE_EPOCH"] = "1795996800"

os.makedirs(OUTDIR, exist_ok=True)

# ---- import the Stage 4 script as a module, WITHOUT running its __main__ block -------
spec = importlib.util.spec_from_file_location("make_previews_v1", SCRIPT)
mp   = importlib.util.module_from_spec(spec)
sys.modules["make_previews_v1"] = mp
spec.loader.exec_module(mp)

# ---- redirect output, raise PNG to print resolution ---------------------------------
mp.CFG["outdir"]  = OUTDIR
mp.CFG["dpi_png"] = 300

WRITTEN = {}

def finish_asset(fig, fid, note):
    """Replacement for make_previews_v1.finish(). Same figure canvas, new name.

    *** NO IN-FIGURE STAMP. ***  The Stage 4 preview drew a corner stamp at
    y=0.004, which bbox_inches="tight" then lifts into the x-axis label because the
    caveat block below it extends the saved box downward. That collision is visible
    in FA-02, FA-08 and FA-18 of the preview set. Rather than reposition artists on
    an approved figure, the draft marker is carried OFF the canvas:
      - in the file name          FA-xx_draft_v1.pdf
      - in the PDF /Title         "FA-xx - Task A chapter DRAFT v1 - not approved"
      - in the LaTeX caption      \textbf{[DRAFT v1 ...]} in figure_includes_task_a.tex
      - in the manifest
    The drawn content is therefore the approved Stage 4 preview, unmodified.
    """
    out = []
    for ext in ("pdf", "png"):
        p = os.path.join(OUTDIR, f"{fid}_draft_{VERSION}.{ext}")
        if ext == "pdf":
            meta = {"Title": f"{fid} - Task A chapter DRAFT {VERSION} - not approved - {note}",
                    "Creator": "make_previews_v1.py via build_github_assets_v1.py",
                    "Subject": f"Task A molecular chapter draft figure. {note}",
                    "Keywords": f"Task A, {fid}, draft {VERSION}, {DATE}, visual encoding not approved",
                    "CreationDate": None}
        else:
            meta = {"Software": None}
        fig.savefig(p, bbox_inches="tight",
                    dpi=mp.CFG["dpi_png"] if ext == "png" else None,
                    metadata=meta)
        out.append(p)
    mp.plt.close(fig)
    WRITTEN[fid] = {"note": note, "files": out}
    print(f"  wrote {fid}_draft_{VERSION}.pdf / .png")

mp.finish = finish_asset          # module-global lookup inside fa01()... so this binds

# ---- render -------------------------------------------------------------------------
print(f"Task A draft figure assets {VERSION} -> {OUTDIR}")
print("Reading existing extracts only. No new computation.\n")

ORDER = [("FA-01", mp.fa01), ("FA-02", mp.fa02), ("FA-03", mp.fa03),
         ("FA-08", mp.fa08), ("FA-11", mp.fa11), ("FA-17", mp.fa17),
         ("FA-18", mp.fa18)]

failed = []
for fid, fn in ORDER:
    try:
        fn()
    except Exception as e:
        failed.append((fid, f"{type(e).__name__}: {e}"))
        print(f"  !! {fid} FAILED: {type(e).__name__}: {e}")

# ---- record ------------------------------------------------------------------------
def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as fh:
        for b in iter(lambda: fh.read(1 << 16), b""):
            h.update(b)
    return h.hexdigest()

rec = {"version": VERSION, "date": DATE, "outdir": OUTDIR,
       "driver": os.path.basename(__file__), "plot_script": os.path.basename(SCRIPT),
       "source_date_epoch": os.environ["SOURCE_DATE_EPOCH"],
       "sources": mp.SOURCES, "figures": {}}

for fid, d in WRITTEN.items():
    rec["figures"][fid] = {
        "note": d["note"],
        "files": [{"name": os.path.basename(p), "bytes": os.path.getsize(p),
                   "sha256": sha(p)} for p in d["files"]],
    }

with open(os.path.join(OUTDIR, "_build_record.json"), "w") as fh:
    json.dump(rec, fh, indent=2, sort_keys=True)

print(f"\n{len(WRITTEN)} figures rendered, {len(failed)} failed")
if failed:
    for fid, e in failed:
        print(f"  FAILED {fid}: {e}")
    sys.exit(1)
print("build record: _build_record.json")
