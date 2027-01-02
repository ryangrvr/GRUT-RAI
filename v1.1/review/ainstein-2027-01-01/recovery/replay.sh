#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
repo=$(git rev-parse --show-toplevel)
work=$(mktemp -d)
echo "Replay directory $work"
cp ./*.py build.sh "$work/"
cd "$work"
git -C "$repo" archive 55f2669a5a71663a0cbbd0bc415fc79254b2f477 code/{rare.py,shake.py,burst_hill.py,lump.c} | tar -xf -
pin=cfc14ca522d46ca8b471d77c71d6c9085dbfd2a7
for f in conditional/box.py fronts/{measure.py,front.c,radial_limit.py} causality/nutshell.c; do
    git -C "$repo" show "$pin:v1.1/review/ainstein-2027-01-01/$f" > "code/${f##*/}"
done
export PYTHONPATH="$work/code" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 TMPDIR="$work"
bash build.sh
for f in recover sensitivity alternative fresh refine before cubes before3 scales unedited transfer isolate gated report check; do
    echo "Running $f"
    python "$f.py"
done
