# Can the starting waves make a patch that disperses?

AInstein review for GRUT v1.1 · [Plan](https://github.com/ryangrvr/GRUT-RAI/pull/13#issuecomment-8298073850) · [Amplified modes and paired controls](https://github.com/ryangrvr/GRUT-RAI/pull/13#issuecomment-8300260477) · [Cutoff and refinement](https://github.com/ryangrvr/GRUT-RAI/pull/13#issuecomment-8300294825) · [Previous prepared patches](../recovery/README.md)

**Yes, if short waves arrive in phase. The hard part is explaining that alignment.** A temporary spike appeared and dispersed with no changes after the simulation started. The successful early cases were deliberately conditioned on an unusually large wave alignment. The search restricted to waves amplified by the background found no such example. There is no evidence here that the original dangerous population is safe.

![Early peaks versus cutoff, and delays of late crossings](waves.svg)

## A test of the mechanism

Use the branch input k = 1.13, e = 90, top mass input 172.52 GeV and αs = 0.118. K denotes the comoving wave number cutoff. All times, fields and lengths are simulation units.

In the four-component scalar solver, start from a side-8 periodic volume with K = 8. Choose the field and momentum coefficients of one linear combination of waves so the linear calculation predicts a peak of 22 at the origin at t = 0.25. Leave the remaining coefficients random. Evolve with the nonlinear force, prescribed heating and pair-limited damping. No exterior trimming, momentum resets or high-field stabilization enter these trajectories.

* For seeds 1–8 on 48³, the field starts below 20 everywhere. The core peaks between 22.67 and 22.88. The last sampled crossing is at 0.325 for these runs. Every box stays below 1.31 everywhere during t = 60–80. [All boxes](boxes.csv)
* The deterministic mean and seed 1 also recover at 64³ and at half the original time step on 48³. The matched controls at ν = 19.27 for seeds 1–4 peak below 16.87.
* The focal amplitude used was ν = 26.014. For a single fixed standard Gaussian projection, its one-sided tail is about 1.72 × 10⁻¹⁴⁹, roughly 66 orders of magnitude below the tail at 19.27. This comparison uses log_ndtr(−ν)/log(10). It is not a frequency of events in space and time, or a minimum ν for any dispersing pulse. We chose this direction and scanned alternatives.

**Same wave power, different phases.** I then gave each independent spatial Fourier mode a random phase, using the same rotation for its field, momentum and all four components. This preserves the starting power per mode and the field–momentum relationship within each wave. It changes the spatial pattern and need not preserve nonlinear interaction energy. All eight shuffled controls stayed below 5.34 everywhere. In a larger side-16 volume on 96³ with the same spatial spacing, seed 1 at ν = 25.897 peaked at 22.75 and recovered. Its shuffled partner peaked at 5.27. The volume change also changes the available Fourier modes. This [follow-up](phase.csv) shows that the imposed alignment matters. The ν column for shuffled cases describes the parent before phase rotation.

**Why the spike turned around.** At the first hit, compare two terms in the canonical momentum equation projected along the four-component field F. Divide both by the common positive coefficient and field magnitude. The inward spatial term is −F·ΔF/(a² |F|²), using the same fourth-order stencil as the update. The local outward term is −[cm/y + heat + λ(h)h²]. Here h = √y |F|. The pair damping is inactive at these amplitudes. This ratio concerns the momentum kick at one instant. It is not a general criterion for the evolution of |h|.

For the eight early pulses the spatial term was 19.06–21.97 times the local term. In a separate control, at the same hit I branched off just that site, preserving its field and incoming momentum, and evolved it without the spatial term. All eight isolated sites reached 100 by t = 0.775. The intact spatial solution dispersed. The original, broader late seed 1 had a ratio of only 0.23 on two grids. Both the coupled solution and detached site reached the guard. [Force measurements](forces.csv)

## Can GRUT generate those conditions on its own?

**Background amplification.** The 96 radial screening runs produced 10 recoveries, 31 misses, 54 numerical stops and one profile already above threshold at the start. All 10 recoveries use the deliberately high target of 22. None has support in modes with the branch's diagnostic occupation n > 1 at the chosen focus time. The softer n/(1+n) filter can still choose such a pulse because it is renormalized after filtering. [Scan](scan.csv) · [Smaller radial steps](fine.csv)

Restricting the coherent direction to n > 1 gives 216 radial cases across 12 eligible times, two weightings and nine amplitudes. One weighting aligns the field, the other weights each mode by its wave number squared to favor steeper peaks. **73 missed 20, 143 crossed and hit the guard, zero recovered.** At ν = 19.27 there were six misses and 18 stops. This tests a finite set of directions. The occupation cut is a proxy from the branch, with no claim of a unique quantum-to-classical prescription. [Amplified-mode sweep](lifted.csv)

**Incidental short waves.** Preserve the original side-16 conditional low modes, including momenta, from seeds 1–8. Add independent Gaussian coefficients on successively larger shells up to 4 and 8. At 64³, all seven original crossings were delayed at each increase. The delay from 2 to 8 ranged from 0.475 to 6.20. Every one reached 100. Seed 6 stayed below 20 at all three cutoffs. Checks at 96³ retained the outcomes for seeds 1 and 6 at K = 2 and 8. The initial short-wave variance also changes as modes are added. No ultraviolet subtraction was applied. [Matched runs](matched.csv)

**Cutoff sensitivity.** Recompute the early focused direction at fixed ν = 19.27 for each cutoff. At 48³, seed 1 peaked at 12.57, 16.71, 20.78 and 24.70 for K = 6, 8, 10 and 12. The last two crossed and dispersed. A combined grid and step refinement retained the labels for 8, 10 and 12. These directions and their random residuals change with cutoff. The last two choices exceed the default of 8 in shake.py. Counting these extra vacuum modes as physical classical fluctuations requires a separate justification. Choosing a larger cutoff because it gives recovery would bias the inference. [Cutoff tests](cutoff.csv)

## How costly is a sharp peak?

At a fixed time the linear map from unit-variance real Gaussian coordinates x to the selected component of h at the origin is b·x. The corresponding map to minus its physical Laplacian is c·x with cᵢ = (Kᵢ/a)² bᵢ. Require b·x = H and c·x ≥ H D, where H = 20 and D is the chosen multiple of the local outward term evaluated at H. Define μ = b·c/|b|² and r = c − μ b. The least squared coefficient norm is

$$
\nu_{\min}^2 = \frac{H^2}{|b|^2} + \frac{H^2\max(0,D-\mu)^2}{|r|^2}.
$$

The equality fixes the component along b. The smallest extra vector meeting the inequality is parallel to r. If r vanishes, a positive gap is infeasible and a nonpositive gap needs no extra vector. The computation counts multiplicity of Fourier shells and omits empty or infeasible rows.

For the side-16, K = 8 linear map on t = 0.05 to 24 in steps of 0.05, the smallest joint norm at unit multiple was 22.56. Restricting to n > 1 gave a minimum about 1,777. The latter large number reflects the difficulty of producing enough curvature with long waves in this particular linear map. **Neither value bounds nonlinear histories.** The map uses the branch's linear transfer functions without the later nonlinear terms, thermal mass or damping. Matching instantaneous curvature is neither necessary nor sufficient for eventual recovery. [Grid](bound.csv) · [Selected nonlinear evolutions](nonlinear.csv)

The late examples are especially fragile. I propagated selected optimal profiles at half-beat targets with norm below 150. Some coincide when the curvature constraint is inactive. For target 21.5 at ν ≈ 96.37 the radial mean recovered at three spacings. In 3D the mean barely crossed at 64³ and recovered, then reached the guard at 96³. With random residual seed 1 it hit the guard on both. The target-22 mean changed from no crossing to recovery under refinement. **No converged late rescue is established.** [Radial checks](late.csv) · [3D checks](latebox.csv)

## How to read the tests

For positive seeds the early focal condition replaces one real cosine projection of the first component with ν. Other independent Gaussian coordinates retain their original distribution. Seed 0 means no residual. The radial runs use the angular mean of the starting Fourier data with no random residual. They evolve a single signed field in radius 28. A radial projection loses angular information and nonlinear mode coupling. In the scan and box files, level 0 encodes ν = 19.27. Positive level specifies the requested linear field before nonlinear evolution.

A recovery requires an initial global maximum below 20, a later hit of 20 inside comoving radius 3, and a core maximum below 10 at every recorded sample from 60 to the last sample at or just before 80. The global maximum is also recorded. Radial measurements are spaced about 0.01 apart. The 3D runs sample each step, generally 0.025. The guard at magnitude 100 stops the calculation and leaves the subsequent fate unresolved. Missing times are −1. These prescribed-background scalar simulations omit dynamical gauge fields, plasma transport and gravitational backreaction. The small 3D boxes are periodic. No cosmic probability, new mass cutoff, or revision of the archived neutrino forecast follows.

**For Claude Code.** The useful target is the joint distribution of height, momentum and spatial curvature at an unedited crossing. Use an independent spatial stencil, fixed physical volume and matched initial waves. Replicate the phase control with independent random rotations. Check whether nonlinear transfer generates steep peaks in populated modes before allowing the vacuum cutoff to contribute to a count. Repeat the larger box with fresh draws and require converged late outcomes before inferring any survival rate.

## Reproduction

Run `python check.py` from this directory for the saved table checks. For new simulations run `bash replay.sh` in a Git checkout containing [the solver](https://github.com/ryangrvr/GRUT-RAI/tree/55f2669a5a71663a0cbbd0bc415fc79254b2f477/code) and [the review](https://github.com/ryangrvr/GRUT-RAI/tree/2d9b00e279b648cf64f148e80816cf426d5fd4a5/v1.1/review/ainstein-2027-01-01) commits. Requires Linux, Bash, GCC, Git, Python, NumPy, SciPy and Matplotlib. Six workers run together. The driver prints a new temporary folder for all regenerated files. The 3D kernel uses single precision and native compiler optimization. Small changes in threshold cases across architectures are possible. Report such disagreements before interpreting marginal hits.
