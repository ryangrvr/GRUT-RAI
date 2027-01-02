#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
repo=$(git rev-parse --show-toplevel)
work=$(mktemp -d)
echo "Results in $work"
cp ./*.py "$work/"
cd "$work"
git -C "$repo" archive 55f2669a5a71663a0cbbd0bc415fc79254b2f477 code/{rare.py,shake.py,burst_hill.py,lump.c} | tar -xf -
git -C "$repo" show "c47cfaa05b9b6e9e1293356e720200c3898bc2de:v1.1/review/ainstein-2027-01-01/conditional/box.py" >code/box.py
for f in sphere.py sphere.c torus.py; do
    git -C "$repo" show "24dec6b445e1b927861d539e2ff85558511a35c7:v1.1/review/ainstein-2027-01-02/gravity/$f" >"code/$f"
done
export PYTHONPATH="$work/code" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 TMPDIR="$work"
gcc -O3 -shared -fPIC code/sphere.c -o radial.so -lm
for f in source kinetic moving check; do
    python "$f.py"
done
