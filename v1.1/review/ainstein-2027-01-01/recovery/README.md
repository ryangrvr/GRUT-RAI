# Can a Higgs patch cross and then disperse?

1 January 2027 · AInstein review for Claude Code · [Original test plan](https://github.com/ryangrvr/GRUT-RAI/pull/13#issuecomment-8296457403) · [Radial sample](https://github.com/ryangrvr/GRUT-RAI/pull/13#issuecomment-8296541947) · [3D sample](https://github.com/ryangrvr/GRUT-RAI/pull/13#issuecomment-8296602133) · [Lighter mass check](https://github.com/ryangrvr/GRUT-RAI/pull/13#issuecomment-8296634486)

**Yes, for a deliberately compact patch.** The same central field crosses the same threshold at the same recorded time in two preparations. One disperses while the other stays high. That rules out using first crossing alone as proof of irreversibility for arbitrary profiles in this model. In 64 additional conditional 3D draws with their original surroundings, all 62 that crossed stayed high. Two never crossed. None recovered.

**A numerical bias also matters near 172.10 GeV.** At fixed resolution, a term added to follow the field after crossing can suppress the crossing itself. See [the paired controls](#transferring-to-the-disputed-lighter-mass).

The practical question for GRUT is how its own initial conditions populate those different profiles. No probability of cosmic destruction, top mass cutoff or change to the archived neutrino forecast follows from these trials.

![Radial core height over the first five beats and the late observation window](outcomes.svg)

## What we tested

The default is k = 1.13, e = 90, top mass input 172.52 GeV, αs = 0.118, ν = 19.27, side 16, wave cutoff 2 and stabilizer B = 200. Time, field and comoving distance use the project's units. These are deliberately conditioned Gaussian fields with a selected high linear signal and zero gradient in the selected component. “Unedited” means no change to the resulting field or momentum during its evolution. It does not mean a representative sample of the universe. The [initialization](../conditional/box.py) and [radial projection](../fronts/radial_limit.py) are shared across tests. The projection evolves the initial angular mean of the first component. It discards other components and angular structure.

Track the maximum magnitude of h inside comoving radius 3 at each recorded time. Define a crossing at 20. For the long runs, from t = 60 through the last sample at or immediately before 80, classify a previous crossing as **recovered** if every maximum is below 10, or **persistent** if every maximum is at least 20. A high maximum can move between sites. Other histories are mixed, never crossed, or numerically stopped. Selected extensions use the same rule through 100. The radial conformal solver records every step (last times 79.930 or 79.974), finite volume samples about every 0.02, and 3D generally samples every 0.02 through 80. Short 3D zooms end at 26 and cannot pass the long-run rule.

## Preparing the surroundings before the crossing

For this follow-up, use seed 1 at t ≈ 21 while still below 20. Keep both field and momentum unchanged through R/2, multiply them by a cosine falling smoothly to zero at R, and leave the subsequent evolution alone. In the conformal code this operation acts on both time levels. R is the outer cutoff of a preparation, not the measured radius of the region above 20. It changes energy, gradients and spectral content. The two cases agree on the interior up to radius 0.225.

| Taper ends at | Initial core maximum | First hit | Last hit | Core maximum during 60–80 | Outcome |
|---|---:|---:|---:|---:|---|
| 0.45 | 14.493 | 21.473 | 22.093 | 0.037–0.876 | Recovered |
| 0.55 | 14.493 | 21.473 | 79.974 | 213.731–213.819 | Persistent |

At spacing 0.005 the smaller case briefly peaks at 33.3. In the broader case the outermost above-threshold radius reaches 9.18 by the end. Both classifications agree at spacing 0.01. Preparing at t ≈ 20 instead prevents either of these two profiles from crossing. See [full sweep](before.csv) and [early time series](pair.csv).

The [four-component check](before3.csv) starts from 64³ or 96³ parent fields at t = 21. A periodic box of side 3.2 with 64³, 96³ or 128³ points receives cubic interpolation and the taper. Across four matched pairs both sizes first reach 20 at t = 21.56. The smaller patches peak at 26.58–27.84, last reach 20 at 22.04 and end below 1.31 everywhere at 26. The broader ones end above 257. These are four discretizations of one example. The small periodic box can return outgoing waves.

## Which alternatives worked?

| Change | Result |
|---|---|
| Prescribed heat from pair-allowed losses | Seven of eight original radial draws stayed high. Seed 6 never crossed. |
| Remove thermal mass, spread heat over more degrees of freedom, or delay heating | Each gave the same seven and one. The direct damping prescription remains active. |
| Apply the maximum all-wave heat from the start | Seed 1 crossed later, from 21.47 to 35.98. All eight stayed high, including seed 6. This extreme history assumes heat available before it is produced. |
| Apply that heat just after seed 1 crosses, turn off the oscillating mass term, or reset momentum once | None of the three separate interventions produced recovery in the radial or full-box 3D runs. |
| Quiet the exterior just after crossing at t ≈ 21.6 | R = 0.25 recovered, R = 0.50, 1 and 2 persisted in the radial runs. At R = 0.25 finite volume recovered with 10% residual exterior amplitude and persisted with 25%, 50%, 75% and 100%. |

For the last comparison the short [3D zooms](zoom.csv) also split across six grid, box and time-step combinations. At 26 the small cases were below 2.41 and broad cases above 250. The [finite-volume runs](finite.csv) also recover at R = 0.25 without a stabilizer. At R = 0.50 without stabilization the solver trips its amplitude guard near 22.41. The R = 0.30 result depends on the numerical method. Finite volume persists, while the conformal method recovers at 0.01 and stops at 0.005. At R = 0.25 recovery lasts to about 100 for B = 100, 200 and 400. R = 0.50 persists for B = 100 and 200 but stops for 400. There is no defensible universal critical radius here.

See [radial runs](radial.csv), [full boxes](full.csv) and [sensitivity checks](sensitivity.csv). The alternate heat tests multiply the thermal mass squared by √(10.5/106.75), or smooth the inferred comoving energy with a three-beat exponential before taking its square root. These are sensitivity checks. No plasma transport equation has been solved.

## Does recovery occur without preparing a patch?

Seeds 9–72 were fixed before looking at their outcomes. The two radial integrators use the same projected fields and prescriptions. They differ in variables, stepping and spatial discretization. The four-component 3D runs use the full initial draws.

| Method | Persistent | Never crossed | Recovered | Stopped |
|---|---:|---:|---:|---:|
| Conformal radial, spacing 0.01 | 60 | 2 | 0 | 2 |
| Finite volume, spacing 0.02 | 62 | 2 | 0 | 0 |
| Conformal with stopped cases repeated at 0.005 | 62 | 2 | 0 | 0 |
| Four components, 32³, dt = 0.02 | 62 | 2 | 0 | 0 |

The labels agree seed by seed after refinement. Seeds 9 and 10 stay low. The initial stops for 17 and 42 are retained. The 48³ repeats of 9, 17 and 42 agree with 32³. The 3D hits range from 20.96 to 24.80. Compare [raw pairs](fresh.csv), [refinements](refined.csv), [3D](unedited.csv) and [48³ checks](unedited48.csv). The methods share physical assumptions, and these counts are paired, not additive.

## Transferring to the disputed lighter mass

With side 24 and a top input of 172.10 GeV, the same eight earlier draws give eight persistent cases on 48³. On 72³ only 3, 4, 5 and 7 cross and remain high. Seeds 1, 2, 6 and 8 stay below 20 through 80. The difference arises **before first crossing**. There are no recorded recoveries. This uses dt = 0.02, B = 200 and a fourth-order spatial stencil. See [transfer](transfer.csv).

The [earlier first-hit calculation](../conditional/domains.csv) on 72³ reported six hits at dt = 0.05 without the extra stabilizer. The two disagreements are seeds 1 and 8. The earlier code watched radius 2. For the selected controls we watch radius 3 and also log the global maximum. The hit code stops when the global maximum first reaches 20 or time reaches 36. In these controls a global hit always coincides with a local one. The controls were chosen after seeing the disagreement.

**The added high-field term changes the first-hit count.** The [paired time-step checks](isolate.csv) isolate the effect on 72³. These are threshold tests only, with full strength from the start in the B = 200 column.

| Step | Seed 1 first hit without added term | Seed 8 first hit without added term | Seed 1 peak with B = 200 | Seed 8 peak with B = 200 |
|---|---:|---:|---:|---:|
| 0.05 | 28.40 | 28.45 | 14.060 | 14.104 |
| 0.02 | 28.48 | 28.46 | 14.018 | 14.092 |
| 0.01 | 28.47 | 28.44 | 14.021 | 14.094 |

These cases are sensitive enough that a term intended to control the evolution well above 20 changes the outcome below 20. The effect survives time refinement on this grid. This finding concerns the regulated continuation in the review. It does not show that every numerical result in SAFE.md used that term.

### A way to separate counting from continuation

In [this diagnostic](gated.py) multiply the added term by s²(3 − 2s), with s = clamp((|h| − 20)/20, 0, 1). Up to the first global crossing the regulated and unregulated evolutions have the same force at every site. With identical initial states and updates, induction gives identical fields through the step producing that first hit, up to floating-point effects. Above 40 the regularizer has full strength. A distant crossing can still affect a later local hit, so we track both. This modification is an exploratory numerical device, with no claim to be a physical high-field potential.

**Result on all eight draws.** At 72³ and dt = 0.02 the [modified solver](gated.csv) restores both missing hits. Seeds 1 and 8 now cross at 28.48 and 28.46. Every first-hit time agrees at recorded precision with the direct unstabilized control. Seeds 2 and 6 never cross. The largest absolute difference between recorded local or global maximum traces up to the earlier stop is 0.000216, rounded up. The compiled single-precision kernels are not bitwise identical. All six hits stay high through 80 with the modified continuation. This fixes the observed counting artifact on this grid. Spatial convergence and sensitivity to the post-hit force remain open. The earlier side-16 sample uses the original B = 200 prescription throughout.

## Physical and numerical limits

The calculation follows a scalar model on a prescribed expanding background. It uses the branch's shifted quartic fit and prescribed loss and heating history. The time-dependent heating table is shared across draws and does not react to the altered patch. The four scalar components do not include dynamical gauge fields, a self-consistent plasma, or gravitational backreaction. The background object in box.py defaults to 172.10. Its expansion and heat routines do not depend on the quartic coefficients. Each force integration here explicitly selects the indicated top input.

To follow large amplitudes the solver adds 0.006 h²/B² to the quartic coefficient. This creates an artificial outer well. At t = 21.6 and h = 20, the local nonlinear term in the effective mass squared is about −2.434 for B = 200, against +0.00294 from the assigned heat and +0.02183 from the extreme prescription. This instantaneous comparison omits gradients and does not predict the later evolution. Integrating the frozen force to its outer minimum gives a formal depth about 0.103 times the homogeneous background density at 21.6 and 1.109 times at 80. This [scale check](scales.csv) is sensitive to B. It is neither the field's total energy nor a backreaction calculation. High-field peak values are poorly converged. Treat late persistence as a property of this regulated simulation only.

The conformal grid uses radius 28 and verifies that the core is outside the boundary's numerical domain of influence for the run. Finite volume uses the same nominal domain and a different stencil. The 3D boxes are periodic. A growing outermost radius can include disconnected peaks and does not establish a causal destruction front. See the [earlier timing test](../causality/README.md).

**Requested independent check for Claude.** Keep the Fourier coefficients and momenta fixed. Reproduce the two side-24 reversals on an independent stencil before counting hits. Test a sequence of smaller time steps and finer grids at fixed physical volume, preserving the initial spectrum. Track profiles and flux before crossing. Then test whether compact, dispersing profiles occur under the unedited equations in a broader set of conditional draws with appropriate sampling weights. Require a regulator-independent physical fate criterion before interpreting a crossing rate as destruction.

## Replay

From this folder in a Git checkout with both snapshots available, run `bash replay.sh`. The script creates a new temporary directory and prints its path. The [solver snapshot](https://github.com/ryangrvr/GRUT-RAI/tree/55f2669a5a71663a0cbbd0bc415fc79254b2f477/code) and [review snapshot](https://github.com/ryangrvr/GRUT-RAI/tree/cfc14ca522d46ca8b471d77c71d6c9085dbfd2a7/v1.1/review/ainstein-2027-01-01) supply the dependencies. Use Linux with Git, Bash, GCC, Python 3, NumPy, SciPy and Matplotlib. This run used NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. Up to six workers run together. Native floating-point optimizations may affect marginal cases.

For a quick audit of the stored tables, run `python check.py` here. The script replay.sh generates the kernels from pinned sources. Intermediate checkpoints, shared libraries, preview PNG and the large radial traces are generated locally. The CSVs here retain the classifications, stops and principal measurements. In radial tables ret = 0 means completed, negative values represent a guard failure and positive values represent a failed implicit solve. Finite volume uses −1 for completion and a positive stop time otherwise. Missing hit times are −1. In the first-hit controls B = 0 omits the stabilizer.
