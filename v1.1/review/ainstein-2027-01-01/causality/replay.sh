#!/usr/bin/env bash
# Start in the causality review directory in a GRUT-RAI checkout.
set -euo pipefail
repo=$(git rev-parse --show-toplevel)
work=$(mktemp -d)
echo "New outputs will be in $work"
cp *.py nutshell.c "$work/"
cd "$work"
pin=51afd55f291613d3c39c521f77e1ca552cb386b9
git -C "$repo" archive 55f2669a5a71663a0cbbd0bc415fc79254b2f477 code/{rare.py,shake.py,burst_hill.py,lump.c} | tar -xf -
for f in conditional/box.py fronts/{measure.py,front.c,radial_limit.py}
do
    git -C "$repo" show "$pin:v1.1/review/ainstein-2027-01-01/$f" > "code/${f##*/}"
done
export PYTHONPATH="$work/code" TMPDIR="$work" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python patch.py
gcc -O3 -march=native -ffast-math -fopenmp-simd -shared -fPIC code/front.c -lm -o code/front.so
for f in cut3 latch3; do gcc -O3 -march=native -ffast-math -fopenmp-simd -shared -fPIC "$f.c" -lm -o "$f.so"; done
gcc -O3 -ffp-contract=off -shared -fPIC nutshell.c -lm -o radial.so
for f in cut1 latch; do gcc -O3 -ffp-contract=off -shared -fPIC "$f.c" -lm -o "$f.so"; done
python cone.py
python cutoff1.py cut1
python cutoff1.py latch
python seeds.py
python force.py
python twins.py
python hard.py
python cutoff3.py
python stations.py
python verify.py | tee check.txt
python report.py
