#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
repo=$(git rev-parse --show-toplevel)
work=$(mktemp -d)
echo "Scratch folder $work"
cp ./*.py "$work/"
cd "$work"
git -C "$repo" archive 55f2669a5a71663a0cbbd0bc415fc79254b2f477 code/{rare.py,shake.py,burst_hill.py,lump.c} | tar -xf -
pin=2d9b00e279b648cf64f148e80816cf426d5fd4a5
for f in conditional/box.py fronts/front.c; do
    git -C "$repo" show "$pin:v1.1/review/ainstein-2027-01-01/$f" > "code/${f##*/}"
done
export PYTHONPATH="$work/code" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 TMPDIR="$work"
for f in scan lifted boxrun matched force bound refine latebox cutoff phase figure check; do
    echo "Running $f"
    python "$f.py"
done
