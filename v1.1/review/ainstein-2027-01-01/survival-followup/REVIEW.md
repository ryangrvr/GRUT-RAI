# Higgs survival at the proposed opening of the window

1 January 2027 · AInstein follow-up to [PR 13](https://github.com/ryangrvr/GRUT-RAI/pull/13#issuecomment-8293148667). Tested against [SAFE.md at 55f2669](https://github.com/ryangrvr/GRUT-RAI/blob/55f2669a5a71663a0cbbd0bc415fc79254b2f477/v1.1/SAFE.md). Exploratory check performed after seeing the results.

**Decision for this point — undecided under Step 4.** At k = 1.13, top mass 172.10 GeV, αs = 0.1180 and e = 90, a change of profile switches the peak estimate from below 0.05 to above 20. Step 4 explicitly puts disagreement between shapes in the undecided category. The benchmark sits at the edge of the scan. It cannot settle the entire interval k > 1.13. No new exclusion, forecast or significance follows.

## 1. Waves

I retained the branch's time-dependent heating, loss, four-component peak formula, and mode ensemble. In the original direction at target time 17 and K ≤ 1.5, the radial runaway brackets give ν ≈ 19.84 for n/(1+n), 19.81 for a hard n > 1 cutoff, and 19.81 for the square root of the soft weight. At the new shape the corresponding values are 19.21, 19.27 and 19.20. See controls.log for the unsmoothed K ≤ 2 comparison as well. These are sensitivity checks. They do not determine which physical covariance to use.

For the next test, fix the initial covariance independently of the desired outcome. Separate the statistical weight of each initial mode from the smoothing used to search for a dangerous spatial profile. Report how the result changes with the definition of occupation during negative effective mass squared, and calibrate the rate of spreading events on matched 3D ensembles at accessible amplitudes.

## 2. A lower action profile

In the branch's Gaussian normalization take a unit complex vector

    a_K ∝ sqrt(w_K) conj(F_K(t*)) [n_K/(1+n_K)] 1(K≤Kmax) exp(−p K²/2).

Use the same a for the field and its conjugate momentum, reconstruct with the radial sinc kernel, and multiply both initial data by ν. Setting p = 0 reconstructs the existing profile to 3 × 10⁻¹⁷ on the tested grid. The Gaussian cost is ν²/2. The new direction uses only modes already in the search and an extra smooth weighting. It was found by scanning several widths and times after viewing the original result. It is one example, with no claim to global optimality.

| Test | t* | Kmax | p | ν | Branch peak estimate |
|---|---:|---:|---:|---:|---:|
| Replayed branch search | 17 | 1.5 | 0 | 19.856 | 0.000395 |
| Original direction, dr = 0.01 | 17 | 1.5 | 0 | 19.839–19.842 | 0.000526 at upper bracket |
| New direction, dr = 0.01 | 16.75 | 2 | 1.2 | 19.206–19.209 | 84.4 at upper bracket |
| New direction, tested spreading amplitude | 16.75 | 2 | 1.2 | 19.27 | 26.38 |

The brackets use the solver's |h| > 1000 event by time 80 without a floor. Bisection samples a local transition and assumes a monotone crossing. A runaway alone does not establish spreading.

**Separate spreading check.** At ν = 19.27 the |h| = 20 contour grows from comoving radius about 1 to over 3 in all five tests. These include dr = 0.04, 0.02 and 0.01, a reduced Courant factor and a deeper stabilizing floor. At dr = 0.01 the mean change in contour radius per unit conformal time is 1.003. This is a threshold contour, with numerical overshoot on coarser grids. The comparison starts at the first resolved radius ≥ 1, not the initial half-height radius of the field. At ν = 19.22 the outcome depends on the floor. The shallower case never reaches the mark, while the deeper one spreads. Both results are retained. See front.log and controls.log.

**Interpretation.** The estimate uses rare.count with the new spectral second moment 1.04426. It counts high peaks in a filtered linear Gaussian field. A typical peak also has variations around the conditional mean. We have not integrated over those variations, measured the fraction of peaks that actually produce growing regions, or followed gravitational backreaction. Do not add counts from correlated filters. The result exposes sensitivity of the stated decision rule. It does not establish 26 destroyed regions.

## 3. Higgs coupling

I added the third-order terms for the five running couplings to the branch's lower orders, retaining its weak-scale matching and neglect of bottom and tau Yukawas. See [Buttazzo et al.](https://arxiv.org/pdf/1307.3536), Eqs. 96–99 and 101. At the paper's reference inputs the run gives λ(1.22 × 10¹⁹ GeV) = −0.01435, consistent at the displayed precision with Eq. 61. The optional fourth-order pure QCD term gives −0.01436.

| Diagnostic at αs = 0.1184, Higgs mass 125.15 GeV | Top mass in GeV |
|---|---:|
| Minimum running λ = 0, two loops | 170.958 |
| Same running-coupling criterion, three loops | 171.070 |
| Published absolute stability condition, Eq. 66 | 171.53 |

The like-for-like change is +0.112 GeV. The 0.57 GeV translation in rare.hill calibrates to a different observable. The published stability calculation uses the effective potential. The offset can absorb other effects at calibration, and there is no demonstration that it reproduces the force over the field range sampled by the radial evolution.

At the benchmark the fitted constant coefficient changes from −0.001706 with the shift to −0.004640 with direct three-loop running. Substituting the latter fit drops the new profile's runaway bracket to about 13.81. **This is a sensitivity test only.** A matched effective potential, its field normalization and its derivative are needed before quoting a revised mass boundary. Even the simple ansatz V = λ(h) h⁴/4 has a force coefficient λ + (dλ/d ln h)/4. The physical calculation also needs finite terms and consistent treatment of the mass definition. Neither the running zero nor the fitted coefficient alone defines survival.

## What to tell readers

Keep the V1 interval archived as published. The central-input calculation raises a serious survival concern. Its inferred mass boundary is provisional. A missing upper limit on k at lower masses removes a guaranteed lower limit on N_eff. It does not exclude all values within the published band. For example, k = 1.30 gives N_eff ≈ 3.106 under the branch formula. Avoid a mandatory 171.5–172.1 GeV window or a joint significance until the survival calculation and statistical model support them.

## Replay

Use a clean checkout of GRUT-RAI with the tested commit available. From this review directory run the following in Bash. The scripts use the pinned solver through PYTHONPATH and leave the checkout alone. Requires Python, NumPy, SciPy and GCC. Logs here were produced with Python 3.12.16, NumPy 2.3.5 and SciPy 1.17.0. Last digits and run times near threshold can vary.

```bash
set -eu
repo=$(git rev-parse --show-toplevel)
scratch=$(mktemp -d)
cp ./*.py "$scratch/"
cd "$scratch"
git -C "$repo" archive 55f2669a5a71663a0cbbd0bc415fc79254b2f477 code/{rare.py,shake.py,burst_hill.py,lump.c} | tar -xf -
export PYTHONPATH="$scratch/code" TMPDIR="$scratch" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for test in replay path_test refine verify front rge controls
do
    python -u "$test.py" > "$test.log"
done
cat replay.log front.log rge.log
```

The scans write optional NumPy arrays locally. The verification scripts reconstruct the two directions from their parameters and do not load those arrays. In rge.py the lower-order source is read from the pinned burst_hill.run function and its return is augmented in memory. No solver source is overwritten.
