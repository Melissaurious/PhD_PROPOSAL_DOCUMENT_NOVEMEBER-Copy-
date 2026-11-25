# Task A chapter — draft figure assets, v1

**2026-11-25.** Seven figures for `RT_MOLECULAR_CHARACTERIZATION.tex`, as versioned
PDF + PNG. **These are drafts.** The visual encoding is not approved — decisions `B1`
and `B2` in `DECISIONS_STILL_REQUIRING_REVIEW.md` are still open.

| file | what it is |
|---|---|
| `FA-xx_draft_v1.pdf` | vector, embedded TrueType, text stays searchable — **use this in LaTeX** |
| `FA-xx_draft_v1.png` | 300 dpi raster, for quick viewing only |
| `figure_includes_task_a.tex` | seven ready-to-paste `figure` environments |
| `FIGURE_ASSET_MANIFEST_v1.tsv` | source extract, script, counting unit, limitation, version, checksums, audit |
| `_build_record.json` | what the build wrote, with sha256 |

## Where they come from

Rendered by the **unmodified** Stage 4 script `make_previews_v1.py`, driven by
`build_github_assets_v1.py`. **No new scientific computation.** Every figure reads an
existing source-backed extract; the driver changes only the output directory, the file
names, the PNG resolution and the PDF metadata.

The drawn content is therefore identical to the approved Stage 4 previews, with one
deliberate exception: **the corner stamp is gone.** The preview drew it at `y=0.004`,
where `bbox_inches="tight"` lifted it into the x-axis label. Rather than move artists on
an approved figure, the draft marker now lives in the file name, the PDF `/Title` and the
caption. `pdftotext` confirms the stamp line is the only text that differs.

A rebuild is **byte-identical** — `SOURCE_DATE_EPOCH` is pinned — so the checksums in the
manifest are reproducible:

```
/home/borg/miniconda3/envs/retrons/bin/python build_github_assets_v1.py
```

## Using them in the thesis

Six of the seven replace an `\fbox{...}` placeholder that currently reads *"Approved
scientific figure pending"*. `figure_includes_task_a.tex` carries a block per figure with
**the chapter's own caption and label, verbatim**, so existing `\cref`s keep resolving. It
is not `\input` anywhere and changes nothing until you paste a block in.

`FA-01` has no placeholder yet; it is offered for the slot flagged in the chapter comment
near line 56, under a new label `rtmol:fig:evidencegap`.

## Two things to know before you review

**1 · Every figure is wider than the text block.** The block is 145 mm; these were drawn
at 162–240 mm. `width=\textwidth` fits them but shrinks every font by the same factor:

| | width | scale at `\textwidth` | caveat type lands at |
|---|---:|---:|---:|
| FA-02 | 161.8 mm | 0.8964 | **6.7 pt** — the only one above the 6 pt floor |
| FA-17 | 181.6 mm | 0.7985 | 6.0 pt |
| FA-03 | 191.8 mm | 0.7560 | 5.7 pt |
| FA-18 | 190.0 mm | 0.7630 | 5.7 pt |
| FA-08 | 200.8 mm | 0.7220 | 5.4 pt |
| FA-01 | 219.4 mm | 0.6610 | 5.0 pt |
| FA-11 | 239.5 mm | 0.6053 | 4.5 pt |

Nothing is clipped and nothing overflows — the type is simply small. The fix is a
re-export at 145 mm, which is a **layout change** and is deliberately not done here.

**2 · Three figures carry a rendering defect inherited from the Stage 4 preview.**
Found by looking at the rendered PDFs, reported rather than silently patched, because the
plotting script is an accepted resource:

- **`FA-02`** — the state-154 and state-155 callouts are drawn at the same coordinates and
  overprint into unreadable glyphs.
- **`FA-08`** — panel B's tick label `other_bacterial_RT` overruns its axis into panel A's
  plot area, and the *"meets the declared joint criterion"* callout sits on a data marker.
- **`FA-18`** — the red Eco2 TOPRIM-boundary callout overprints the `10³` x-axis tick.

Each is a label-position fix in `make_previews_v1.py`, not a data or encoding question.

## What was checked

All seven: PDF 1.4, single page, unencrypted · **zero** words outside the page box
(no clipping) · Ghostscript renders with no warnings · poppler renders · fonts embedded
TrueType subsets, **no Type 3** · text extractable, so the thesis stays searchable ·
rebuild byte-identical · all fit the 247 mm text height.
