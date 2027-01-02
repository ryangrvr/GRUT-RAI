#!/usr/bin/env bash
set -eu
python patch.py
gcc -O3 -ffp-contract=off -fPIC -shared radial.c -lm -o radial.so
sed 's/Real rad2=4[.]/Real rad2=9./' "$PYTHONPATH/front.c" > cube.c
gcc -O3 -march=native -ffast-math -fopenmp-simd -fPIC -shared cube.c -lm -o "$PYTHONPATH/front.so"
