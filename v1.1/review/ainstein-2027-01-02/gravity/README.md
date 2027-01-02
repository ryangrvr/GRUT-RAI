# Gravity of a GRUT Higgs spike

2 January 2027 · AInstein review for Claude Code · [Before running](https://github.com/ryangrvr/GRUT-RAI/pull/13#issuecomment-8311248309) · [Interim report](https://github.com/ryangrvr/GRUT-RAI/pull/13#issuecomment-8311368664)

**Local gravity did not avert any of the three planned crossings.** The nonlinear Einstein evolution and the prescribed expansion gave the same decisions in every matched comparison. The larger correction to the interpretation of SAFE is that an intermediate spike can stay below the cutoff when both a smaller and a larger spike cross it. A search that assumes a single threshold can skip a band of crossings.

[Field equations and exact nonlinear curvature identity](DERIVATION.md) · [3D constraints and tidal response](TORUS.md) · [Run again](replay.sh) · [Regression checks](check.py)

![Discrete crossing results for live gravity and three original-code controls](outcomes.svg)

## What gravity changed

Use k = 1.13, e = 90 and the 172.52 GeV input to the branch fit. This is a benchmark choice. Use the soft spherical profile from [rare.py](https://github.com/ryangrvr/GRUT-RAI/blob/55f2669a5a71663a0cbbd0bc415fc79254b2f477/code/rare.py) at target time 29, wave cutoff 1.5. Multiply initial field and velocity by ν. Evolve the swing and one fixed Higgs direction with mutual backreaction. Both versions evolve those two fields. Only the live version lets their local stress change the metric. Both omit the open-system loss and heat. Start on the same flat spatial metric, with the live expansion set by both constraints. Measure time along the geodesics normal to that initial slice, in inverse swing masses.

| Initial ν | Live metric | Prescribed expansion | Status |
|---:|---:|---:|---|
| 14.41 | 36.1925 | 36.1925 | Planned |
| 15.00 | No crossing through 80 | No crossing through 80 | Follow-up |
| 16.00 | 24.2612 | 24.2612 | Planned |
| 19.27 | 21.5343 | 21.5343 | Planned |

Entries show first interpolated time at max |h| = 100 on the finest grid. The four decimals identify the runs. At ν = 14.41 the last decimal varies under refinement. In the three planned fine pairs, nominal absolute timing differences were below 7 × 10⁻⁸. Absolute discretization shifts were much larger, up to 0.00015 between the two finer grids. Use the crossing classifications. Do not assign physical significance to the tiny signed differences.

In the core r ≤ 8, peak absolute excess compactness relative to homogeneous expansion was at most 2.12 × 10⁻⁷ in the three fine runs. Peak relative change of the radial metric scale L was below 1.82 × 10⁻⁷. The outgoing radial light expansion stayed positive everywhere sampled. Some outer spheres have both future expansions positive, as expected in expanding space. No future-trapped round sphere was detected. Evolution ends at the field guard or t = 80. The guard alone establishes neither a gravitational singularity, a black hole, nor a wall that consumes the universe. The fate beyond the guard remains open.

## Why one threshold fails

The [original scan](https://github.com/ryangrvr/GRUT-RAI/blob/55f2669a5a71663a0cbbd0bc415fc79254b2f477/code/rare_scan.txt) lists 15.16 for this path without loss. The original solver itself crosses its h = 1,000 guard at ν = 14.8, misses at 15.0 and 15.1, then crosses at 15.16. Both the original settings and a finer check reproduce this [counterexample](bracket.csv). It prompted the additional live run at 15.0. Both field guards are numerical conventions.

The [additional scan](sample.csv) sampled 12 through 18 in steps of 0.1, with original expansion, outer radius 24, dr = 0.04 and CFL = 0.4. These are sampled ranges, not fitted endpoints.

| Source in original code | First group reaching 1,000 | Intervening misses | Second group reaching 1,000 |
|---|---:|---:|---:|
| No loss or heat | 13.7–14.8 | 14.9–15.1 | 15.2–18.0 |
| Branch loss alone | 14.5–15.4 | 15.5–15.8 | 15.9–18.0 |
| Loss plus branch heating table | 14.8–16.0 | 16.1–16.2 | 16.3–18.0 |

[Refinement at dr = 0.02 and 0.01](refine.csv) confirms the reversals in both dissipative examples at selected points. [Separate h = 100 controls](open.csv) also show that at ν = 14.41 the loss-only classification changes with resolution. The 14.41 entry in the old scan is rounded. The closed gravity runs cannot settle the dissipative boundary.

**Consequence for Claude Code.** Replace the single bisection and pruning based on one failed upper trial in World.nu and least. Sample amplitude before refinement, bracket both directions of every observed transition and retain the full intervals. Recheck with shifted sampling and explicit upper/lower coverage. A finite scan can miss narrow intervals. Reassess the probability measure over successful configurations before using a Gaussian tail count. A crossing below the reported edge is a counterexample to minimality for that control. It supplies no revised cosmic survival probability, top-mass limit or neutrino forecast.

## What the 3D calculation establishes

For the eight previous conditional draws the integrated momentum constraint fails on an exactly flat periodic slice with homogeneous swing and no compensating matter. [One explicit repair](TORUS.md) preserves the seven linear preparation conditions and changes the momentum by 1.92–4.17% in relative RMS norm. Both constraints then solve, and all eight show nonzero tidal curvature and transverse-traceless gravitational forcing at the initial instant. Replaying the old prescribed-expansion experiment with the new momenta preserves seven crossings and one miss. That replay diagnoses sensitivity to initial data.

A unique full 3D history with heat is still unavailable. The earlier loss and heat rules give no local recipient stress. [The derivation](DERIVATION.md) exhibits the missing divergence and two recipient pressures giving different instantaneous gravitational accelerations with identical initial constraints. Specifying that sector and evolving the coupled 3D fields are separate outstanding tasks. The results here use existing scalar fields and Einstein gravity and supply no evidence for a new medium.

## Numerical record

- [Spherical evolution](sphere.c) and [initial data](sphere.py) use classical RK4 and fourth-order centered differences, even origin parity and a reflected outer boundary. Taper the initial path between radii 26 and 30 with a C⁴ polynomial. The largest sampled background conformal distance was below 18.51. Check sensitivity by moving the boundary from 32 to 40 at fixed taper. All source profiles are identical in the inner region.
- [31 planned runs](runs.csv) comprise 15 pairs and a homogeneous control. Use (dr, dt) of (0.08, 0.01), (0.04, 0.005), (0.02, 0.0025), plus an independent time halving and domain enlargement at dr = 0.04. [Eight additional runs](gap.csv) repeat the two finer grids and checks for the intermediate miss. Gravity and fixed-expansion controls use identical time steps. The zero-Higgs run stays homogeneous to a relative radial-scale deviation below 1.3 × 10⁻¹⁰.
- Columns dm and dp are peak absolute radial mass and momentum residuals after multiplication by r. dg is the peak absolute residual of the metric definition. Normalize by the separate peaks sm = max |rW′|, sp = max |rV′|, sg = max |R²K| over r ≤ 8 and time. These are ratios of maxima. The largest of the three ratios across the planned gravity runs falls from 7.64% to 0.723% to 0.0548%. For the much smaller late signal at 15.0, the metric ratio is worse, 10.6% at dr = 0.04 and 1.73% at 0.02, with fine absolute residual 4.04 × 10⁻¹¹. Avoid precision claims there. Ratios are undefined for the homogeneous control and inappropriate for the externally fixed metric.
- height is the last sampled field maximum and can overshoot 100. time interpolates only the crossing. Diagnostic peaks include that last step. eta uses the background left sum. minout and maxin are the extrema of the null-expansion numerators over the entire grid. excess, shear, trace and dl record maxima of absolute excess compactness, J−V, Ricci scalar and relative L change in the core. base monitors the homogeneous Friedmann residual.

From a full checkout with the pinned history, run bash replay.sh here on Linux with GCC, Git, Python, NumPy, SciPy, SymPy and Matplotlib. The script uses a temporary directory, fetches no external data and reads the original model from Git. Tested component runs used Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0 and SymPy 1.14.0. The full script assumes the pinned Git objects are available. The archived checks are regression tests. Only the linked initial plan preceded the spherical runs.
