#!/usr/bin/env bash
# Run in this review directory inside a checkout containing both pinned commits.
set -euo pipefail
repo=$(git rev-parse --show-toplevel)
work=$(mktemp -d)
echo "Fresh replay directory $work"
cp *.py build.sh front.c "$work/"
cd "$work"
git -C "$repo" archive 55f2669a5a71663a0cbbd0bc415fc79254b2f477 code/{rare.py,shake.py,burst_hill.py,lump.c} | tar -xf -
for f in box.c box.py
do
  git -C "$repo" show "de8a91f62f118336b48054237ac344e8f57cd808:v1.1/review/ainstein-2027-01-01/conditional/$f" > "code/$f"
done
export PYTHONPATH="$work/code" TMPDIR="$work" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
bash build.sh
python measure.py
python extend.py
python margin.py
python intervention.py
python radial_limit.py
python guard.py
python validate.py | tee checks.txt
python figure.py
