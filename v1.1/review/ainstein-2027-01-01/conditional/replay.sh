#!/usr/bin/env bash
# Run in the review directory of a Git checkout that contains the tested solver commit.
set -euo pipefail
repo=$(git rev-parse --show-toplevel)
work=$(mktemp -d)
echo "Writing fresh outputs in $work"
cp ./*.py box.c "$work/"
cd "$work"
git -C "$repo" archive 55f2669a5a71663a0cbbd0bc415fc79254b2f477 code/{rare.py,shake.py,burst_hill.py,lump.c} | tar -xf -
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 TMPDIR="$work" PYTHONPATH="$work/code"
flags=(-O3 -march=native -ffast-math -fopenmp-simd -fPIC -shared)
gcc "${flags[@]}" box.c -lm -o kernel.so
gcc "${flags[@]}" -DFP64 box.c -lm -o box64.so
python checks.py | tee checks.txt
python radial.py > radial.csv
python box.py > box.csv
python isolate.py > isolate.csv
python domains.py > domains.csv
python finer.py > finer.csv
python mass.py 172.52 > heavy.csv
python mass.py 172.00 > light.csv
python summarize.py | tee summary.txt
