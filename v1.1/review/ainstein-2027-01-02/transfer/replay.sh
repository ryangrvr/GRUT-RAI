#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
repo=$(git rev-parse --show-toplevel)
work=$(mktemp -d)
echo "Scratch directory $work"
cp ./*.py "$work/"
cd "$work"
git -C "$repo" archive 55f2669a5a71663a0cbbd0bc415fc79254b2f477 code/{rare.py,shake.py,burst_hill.py,lump.c} | tar -xf -
pin=c47cfaa05b9b6e9e1293356e720200c3898bc2de
for f in conditional/box.py fronts/front.c waves/{focus.py,scan.py}; do
    git -C "$repo" show "$pin:v1.1/review/ainstein-2027-01-01/$f" > "code/${f##*/}"
done
export PYTHONPATH="$work/code" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 TMPDIR="$work"
for f in sim fresh spatial cone center envelope constants verify strong edge finer candidates tune transfer sweep sweep3 cluster intervention signs outward second spectral isolate figure check; do
    echo "Running $f"
    python "$f.py"
done
