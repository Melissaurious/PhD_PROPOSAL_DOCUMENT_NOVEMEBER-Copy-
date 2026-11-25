#!/usr/bin/env bash
# Assemble the minimal Overleaf upload set into a directory, from the manifest.
# Usage: bash writing_notes/task_c_review/assemble_overleaf.sh [DEST]
# Copies only; nothing in the worktree is modified.
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
DEST="${1:-${TMPDIR:-/tmp}/overleaf_task_c}"
MAN="$ROOT/writing_notes/task_c_review/OVERLEAF_UPLOAD_SET.tsv"
mkdir -p "$DEST"
n=0
while IFS=$'\t' read -r path kind note bytes sha; do
  [ "$path" = "path" ] && continue
  mkdir -p "$DEST/$(dirname "$path")"
  cp -p "$ROOT/$path" "$DEST/$path"
  n=$((n+1))
done < "$MAN"
echo "copied $n files to $DEST"
echo "upload that directory to Overleaf, set the compiler to latexmk (pdfLaTeX),"
echo "and allow 2-3 passes so cross-references and the glossaries settle."
