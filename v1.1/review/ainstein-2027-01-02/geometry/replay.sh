#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
repo=$(git rev-parse --show-toplevel)
work=$(mktemp -d)
echo "Results in $work"
cp ./*.py "$work/"
cd "$work"
git -C "$repo" archive 55f2669a5a71663a0cbbd0bc415fc79254b2f477 code/{rare.py,shake.py,burst_hill.py,lump.c} | tar -xf -
for f in conditional/box.py waves/focus.py; do
    git -C "$repo" show "c47cfaa05b9b6e9e1293356e720200c3898bc2de:v1.1/review/ainstein-2027-01-01/$f" > "code/${f##*/}"
done
for f in swing.c test.py; do
    git -C "$repo" show "5dd4448536f25acc02bc35dee4bdb3f375f2e403:v1.1/review/ainstein-2027-01-02/swing/$f" > "$f"
done
git -C "$repo" show "03603e5cc23fed0e1d4c29562c92527076691707:v1.1/review/ainstein-2027-01-02/initial/clocks.csv" > clocks.csv
export PYTHONPATH="$work/code" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 TMPDIR="$work"
for f in identity bounds limit holdout patch figure check; do
    echo "Running $f"
    python "$f.py"
done
