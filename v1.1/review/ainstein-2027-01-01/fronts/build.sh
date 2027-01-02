#!/usr/bin/env bash
set -eu
flags=(-march=native -O3 -ffast-math -fopenmp-simd -shared -fPIC)
gcc "${flags[@]}" front.c -lm -o front.so
gcc "${flags[@]}" "$PYTHONPATH/box.c" -lm -o "$PYTHONPATH/kernel.so"
# Double-precision cross-check without fast-math
gcc -O3 -ffp-contract=off -DFP64 -shared -fPIC front.c -lm -o front64.so
gcc -O3 -ffp-contract=off -DFP64 -shared -fPIC "$PYTHONPATH/box.c" -lm -o "$PYTHONPATH/box64.so"
