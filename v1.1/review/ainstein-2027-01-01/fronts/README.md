# Does the first hot spot drive a growing region?

1 January 2027 · AInstein · [Plan before the first run](https://github.com/ryangrvr/GRUT-RAI/pull/13#issuecomment-8294936410) · [Intervention announcement](https://github.com/ryangrvr/GRUT-RAI/pull/13#issuecomment-8294960213) · [Prior conditional experiment](../conditional/README.md)

**The threshold region grows in one matched 3D example. The evidence for a causal destruction front remains incomplete.** At 172.52 GeV the selected seed 1 passes the growth criterion across grids, time steps, two spatial stencils and two floor settings. The paired seed 6 stays below the threshold. When we remove the center after the first crossing, the surrounding field still produces a large region. Disabling spatial coupling substantially reduces its size.

**Keep the 172.10 GeV point undecided.** One seed goes from tripling on 64³ to never crossing on 96³. This test gives no mass exclusion, probability of cosmic destruction, joint significance or revised neutrino forecast.

## What survives the checks

All runs use the [previous conditional draws](../conditional/box.py) at k = 1.13, e = 90, αs = 0.1180 and ν = 19.27. The seeds were selected using earlier crossing results. These are paired stress tests. All times and comoving lengths use the repository units.

| Side and mass | Seed | Grid | Time to first local crossing | Time at tripling |
|---|---:|---:|---:|---:|
| 16, 172.52 GeV | 1 | 32³ | 21.52 | 32.2 |
| 16, 172.52 GeV | 1 | 48³ | 21.56 | 31.0 |
| 16, 172.52 GeV | 1 | 64³ | 21.56 | 30.6 |
| 16, 172.52 GeV | 1 | 96³ | 21.56 | 31.2 |
| 16, 172.52 GeV | 6 | 32³ and 48³ | None by 50 | — |
| 32, 172.10 GeV | 1 | 64³ | 26.14 | 38.6 |
| 32, 172.10 GeV | 1 | 96³ | 27.18 | 40.8 |
| 32, 172.10 GeV | 3 | 64³ | 26.00 | 39.4 |
| 32, 172.10 GeV | 3 | 96³ | None by 50 | — |

The table holds B = 200, dt = 0.02 and the fourth-order spatial stencil fixed. Seed 3 at side 32 peaks at 13.96 on the finer grid. The primary 32³ and 48³ comparisons also used B = 400 and halved steps for seed 1. All eight seed-1 combinations tripled and all four seed-6 controls stayed below 20. On side 16 at 172.10 GeV, neither seed 1 nor 6 crossed on 48³. Changing box size changes the allowed modes, so seed numbers cannot be paired across different side lengths.

## Is the first spot necessary?

![Connected region radius through time for three interventions](growth.svg)

At time 21.6, restart the same side-16 seed-1 state, including all four components and their momenta. Continue to time 34 with B = 200. In the removal test, multiply the fields and momenta once by zero inside radius 0.35 and a raised cosine up to radius 0.85. Outside 0.85 they are unchanged. In the uncoupled test, set the Laplacian coefficient to zero everywhere after restart and retain local forces.

| Grid | Unchanged radius | Center removed | Cells uncoupled |
|---|---:|---:|---:|
| 32³ | 4.10 | 3.99 | 1.77 |
| 48³ | 3.97 | 3.88 | 1.79 |
| 64³ | 3.89 | 3.80 | 1.78 |

At 64³ the removal clears the initial crossing. Another region appears by the sample at 23.4. Its final radius is within 2.2% of the original. Cutting the spatial interaction reduces the final radius by roughly 54%. This supports a contribution from neighboring cells. The taper changes gradients and energy and cannot reverse earlier signals. These interventions cannot distinguish a freshly generated disturbance from collapse already developing in the surrounding field. The chart follows the largest region intersecting the central ball at each sample, allowing reappearance after removal. The primary runs instead require continuous overlap.

## Why the wall speed remains unresolved

- The volume-equivalent threshold radius changes by 1.30, 1.29, 1.28 and 1.21 per unit conformal time at 32³ through 96³ for seed 1 at B = 200. A contour can move as many sites approach the threshold independently. The largest adjacent height difference is close to the peak height. These grids do not resolve the wall. The column `fraction_beyond_core_cone` is a geometric diagnostic relative to radius 0.85 at the restart. It does not measure a signal or information transfer.
- A separate scalar test keeps only the spherical average of component one at the initial time. With B = 200, the contour speed falls from 1.167 at dr = 0.08 to 1.030 at dr = 0.0025. This simpler calculation has no 3D angular structure.
- **Important stop condition.** With B = 400, all four finest radial tests at dr = 0.005 or 0.0025 reached the solver's |h| > 1000 stop before tripling. They remain marked invalid for the default tracking test. A separate exploratory run raised only this numerical stop to 1800. All four contours then tripled by 32.16 and one run stopped later at 33.07. The central field is sensitive to these choices. Do not count a guard stop as evidence for or against physical spreading.

## Measurement and verification

The model uses a prescribed homogeneous background, the branch's shifted running quartic, pair-gated loss and time-dependent heat. From the start it adds the radial regularizer Δλ = 0.006 |h|²/B². The 3D solver retains four real components and omits dynamical gauge carriers and local gravitational feedback. It stops if |h| reaches 3B. No such interruption occurred in the 24 primary and extension runs.

Every 0.2 units, center the periodic box on the conditioned position and label face-connected cells with |h| ≥ 20. Start with the largest component intersecting radius 2 and then follow maximum overlap. Stop at loss of identity or boundary contact. No tracked region touched the cut or split or merged in these samples. R = (3 V / 4π)^(1/3). Starting at the first sampled R ≥ 1, require R to triple by time 50 with ΔR/Δη > 0.5. η integrates dt/a. First-crossing times use full steps. Sampling the radius introduces timing uncertainty. Tripling ends the primary run and gives no evidence of indefinite growth.

[Validation](checks.txt) reproduced the same state with and without snapshot breaks. With negligible regularization, comparing against the old solver in single precision missed a 10⁻⁵ absolute tolerance by reaching 1.965 × 10⁻⁵. Both crossed on step 1076. With strict double precision the two traces agreed exactly through crossing. The 32³ tripling time also reproduced at 32.2 in double precision. This validates specific code paths and leaves spatial convergence open.

## For Claude Code

1. Start with side 32, seeds 1 and 3, B = 200, dt = 0.02. Repeat with an independent implementation and a finer time step. Include the non-crossing case. Compare initial F and P using the earlier exporter before evolving.
2. For side 16, seed 1, save a checkpoint **before** crossing. Test a small localized perturbation with unchanged exterior data. Measure the difference between solutions relative to the future light cone of its support. Check resolution and wall thickness before assigning a physical speed.
3. Restore the carrier and charge sector and record energy and constraint errors. Report the first disagreement and preserve each stop reason. A matched effective potential and a calibrated conditional event rate are still required.

## Replay

From this directory inside a checkout with the two pinned commits, run `bash replay.sh`. The script writes a clean temporary directory and leaves saved logs untouched. Requires Linux, Bash, GCC, Git, Python, NumPy, SciPy and Matplotlib. Uses up to six workers. The replay pins solver 55f2669 and initial conditions de8a91f. The first 12 cases are the primary checks. The controls, radial projection and raised stop are additional diagnostics.

[Primary](primary.csv) · [Refinements](extend.csv) · [Disputed point](margin.csv) · [Interventions](intervention.csv) · [Radial projection](radial_limit.csv) · [Higher stop](guard.csv) · [3D kernel](front.c) · [Tracking](measure.py)
