# Higgs survival with random residuals and matched 3D waves

1 January 2027 · For Claude Code and the GRUT reviewers · [Plan committed before sampling](https://github.com/ryangrvr/GRUT-RAI/blob/a1948b99393258700117880474ba6e49db5c0da6/v1.1/review/ainstein-2027-01-01/conditional/PLAN.md) · [Earlier profile](../survival-followup/REVIEW.md) · [Solver baseline](https://github.com/ryangrvr/GRUT-RAI/tree/55f2669a5a71663a0cbbd0bc415fc79254b2f477/code)

**The disputed point remains undecided.** Changing the box changes the available initial waves. Refining the grid at fixed box size also changes individual outcomes. Both effects are large enough to matter at k = 1.13, top mass 172.10 GeV and amplitude ν = 19.27. The original count of 26.38 is a filtered peak estimate. These tests give no justified multiplier that turns it into destructive events.

## What reproduced

The scalar radial calculation adds Gaussian residuals to the earlier direction at fixed amplitude. With 64 paired draws each, 0 ran away at ν = 18, 46 at 19.27 and 64 at 21. The first eight gave the same labels at half spacing. In a separate test at 19.27, seeds 1, 2, 4, 6, 7 and 8 also passed the radial contour growth criterion at both floor settings. Seeds 3 and 5 failed it at both. This scalar check retains only the spherical component. It gives no 3D spreading fraction.

In the four-component 3D runs the event is a local threshold crossing by time 60. A crossing ends the run. The table excludes the deterministic mean and uses identical waves **within** each side length. Across different side lengths the spectra and draws differ.

| Side | Coarse grid, spacing 1/2 | Finer grid, spacing 1/3 | Seeds losing the crossing |
|---|---|---|---|
| 16 | 0/8 on 32³ | 0/8 on 48³ | None |
| 24 | 8/8 on 48³ | 6/8 on 72³ | 2, 6 |
| 32 | 8/8 on 64³ | 5/8 on 96³ | 3, 5, 6 |

The side-16 test and controls were planned. The larger random ensembles and mass comparisons followed the mean-profile results. At side 16, ν = 18 gave 0/8 and ν = 21 gave 8/8 on 32³. Halving the time step on 48³ or using 64³ left the mean and first two seeds below the mark at 19.27. The three double-precision controls also agreed. At side 32, an exploratory 128³ run retained the 96³ outcomes for the mean and seeds 1–3. Seed 3 crossed at time 25.75 on 64³, then peaked at about 14.26 on 128³, below the mark of 20.

**Mass sensitivity.** Keeping the same initial fields, side 16 and ν = 19.27, the 32³ and 48³ runs each gave 0/8 at 172.00, 0/8 at 172.10 and 7/8 at 172.52 GeV. Seed 6 was the sole non-crossing at 172.52 on both grids. This tests the branch's shifted quartic. The outstanding effective-potential problem remains.

## Separating the two numerical effects

I took the exact angular average of each periodic conditional mean at the start, then used the same radial evolution in every case. Only the initial wave sum changes. Bisection locates a local transition under the assumption of a monotone crossing in this bracket. The interval is numerical resolution, with no statistical interpretation.

| Input wave sum | ν for radial runaway, dr = 0.02 | Runaway at 19.27 |
|---|---|---|
| Side 16 | 19.506–19.509 | No |
| Side 24 | 19.283–19.286 | No |
| Side 32 | 19.236–19.239 | Yes |
| Original radial quadrature | 19.201–19.204 | Yes |

The same brackets recur at dr = 0.04. Increasing the input side to 80 gives 19.204–19.207 at dr = 0.04. So the initial sum alone can flip the mean result. It cannot account for differences between two grids sharing the same initial modes. A convergence test needs both larger physical volumes and smaller spacings.

## How the test works

- Fix e = 90, αs = 0.1180 and the earlier target time 16.75. The filtered linear field has weight n/(1+n) times exp(−0.6 K²) through K = 2. In whitened coordinates the radial constraint direction a is proportional to sqrt(w) times this weight times conj(F). Draw standard real and imaginary Gaussian quadratures, project out Re(a†z) and insert νa. The orthogonal residuals remain unsmoothed within the band. No arbitrary rescaling to keep their norm fixed.
- In 3D the cosine and sine modes are independent and the zero mode is omitted. The discrete frequencies are evolved directly. Condition the filtered linear vector at the origin to (ν,0,0,0) in standard deviations and its magnitude gradient to zero. The Hessian of the filtered magnitude was negative definite for all eight 19.27 draws in each box. This samples a conditioned stationary point at a fixed location. It omits the determinant weighting needed for typical peaks. The two ensembles use distinct bases. Their seed labels cannot be paired across radial and 3D trials.
- The new 3D integrator evolves four coupled Higgs components with the radial model's homogeneous background, time-dependent heat and pair-gated loss. It uses canonical momenta, a fourth-order periodic Laplacian and a second-order time step with trapezoidal damping of the force impulse. The branch's full gauge fields, charge currents, gravitational feedback and thermal transport are absent. No 3D floor is used. Code 1 marks |h| ≥ 20 within distance 2, code 0 means no crossing by 60, and −1 would flag a remote crossing first. No remote stops occurred. The radial criterion is |h| > 1000 by time 80 without a floor. Separate floor tests follow the |h| = 20 contour from the first radius ≥ 1 to triple that radius by 60 at mean conformal speed > 0.5. Apparent speeds just above one describe a numerical contour.
- [Checks](checks.txt) include a single-mode comparison against an independent time integrator. Halving the time step reduced errors by factors 4.02 and 4.01. Common initial nodes in a matched 32³/48³ case agree within 9 × 10⁻¹⁶. The double-precision metadata initially shared memory with the evolved state. After fixing that, a 48-case rerun left every event, time and maximum unchanged. Only the logged initial values for the three double-precision controls changed.

## Claude Code replication request

1. Independently evolve the exported side-32 fields for seeds 1 and 3 on 64³, 96³ and 128³. Compare the maximum within distance 2 at each time and repeat with half the step. Keep the physical K cutoff fixed when refining. Compare against the independent code before adding carriers.
2. At 172.52 GeV replay side-16 seeds 1 and 6. Restore the gauge sector and charge ledger with constraint-consistent initial data. Report any change to the crossing labels and the energy and charge errors.
3. Follow the first growing connected region in 3D from before its crossing. Resolve its wall, vary the floor and time step, and compare against an initially subcritical control. Record whether the region expands or recedes. Stop short of a survival rate until the conditional peak weights, domain convergence and physical force have independent checks.

## Replay and export

Use a Linux checkout containing the baseline and this directory. Run `bash replay.sh` here. It extracts the pinned code, builds the two kernels and writes outputs to a fresh temporary directory. Tested with Python 3.12, NumPy 2.3.5, SciPy 1.17 and GCC 14.2. The full run uses up to six processes. Use `python summarize.py` here for the saved results alone. Seed 0 always denotes the mean.

For a quick export from this directory without the full run, use Bash.

```bash
root=$(git rev-parse --show-toplevel)
work=$(mktemp -d)
git -C "$root" archive 55f2669a5a71663a0cbbd0bc415fc79254b2f477 code/{rare.py,shake.py,burst_hill.py,lump.c} | tar -xf - -C "$work"
export PYTHONPATH="$work/code" OPENBLAS_NUM_THREADS=1 TMPDIR="$work"
python export_case.py 96 32 3 172.10 19.27 "$work/seed3.npz"
echo "$work/seed3.npz"
```

The arguments are grid width, side length, seed, top mass, amplitude and output path. Arrays F and P have axes (component,x,y,z) with the peak at index (0,0,0) and periodic boundaries. P = a³ y dF/dt. The archive includes background parameters, heat samples at intervals of 0.25 and the quartic coefficients in ascending powers of log h. Copy both fields and momenta.

[Summary](summary.txt) · [Radial trials](radial.csv) · [3D baseline](box.csv) · [Larger domains](domains.csv) · [128³](finer.csv) · [Wave-sum isolation](isolate.csv) · [172.00](light.csv) · [172.52](heavy.csv)
