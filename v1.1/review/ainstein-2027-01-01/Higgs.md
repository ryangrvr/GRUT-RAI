# GRUT 1.1 | Does a lattice runaway destroy the observable universe?

Review of the testing branch, 1 January 2027. Exploratory numerical diagnostics. No forecast change.

**Recommendation.** Test the fate of the late k = 1.45 excursion before estimating a probability over cosmic volumes. The published three-seed classification concerns a finite box and time. The experimental question concerns a fatal region inside the past light cone. A calculation still has to connect them.

## What was checked

I used the [heat report](https://github.com/ryangrvr/GRUT-RAI/blob/testing_v1.1/v1.1/HEAT.md) and the associated code on testing_v1.1. The project’s original charge-balance validation at zero phenomenological damping works in the reported survivors. Extending the same check to the simulations used to infer the physical boundary gives a different result. The numbers below use the program's two normalized RMS residuals. A pointwise bound would require an additional diagnostic.

| Damping and run | Survivors with both residuals printed | Within 1% for both | Weak residual range | Hypercharge residual range |
|---|---:|---:|---:|---:|
| None, 60 | 6 | 6 | 0.298–0.505% | 0.095–0.290% |
| Constant 0.02, 60 | 12 | 0 | 17.6–22.9% | 16.3–21.6% |
| Variable, 60 | 8 | 0 | 2.93–3.25% | 2.79–3.09% |
| Variable, finer and larger, 60 | 5 | 0 | 2.82–3.10% | 2.66–2.95% |
| Variable, 150 | 6 | 0 | 3.72–4.19% | 3.55–3.98% |

Source logs are heat_scan.txt and heat_more.txt. A FALLS exit bypasses these diagnostics in shake_all.c. Missing measurements have been excluded. A stable-looking box cut off at 60 is not an independent trial when that very same seed and box are continued to 150. The two resolutions also change the box length from 16 to 20, so they do not isolate discretization error.

## Why charge appears to disappear

Let F be the local four-component Higgs field and P* the canonical momentum after the kick, before damping. The program sets P_new = z P* with z = exp(−Γ Δt). Each local matter charge Q(F,P) is linear in P. During the split damping substep the electric flux does not change. The removed charge is therefore (1−z) Q(F,P*). This applies to all three weak components and to hypercharge using the program's signs.

The diagnostic accumulates those four quantities at their sites in the simulation's fixed temporal gauge. It compares the old residual with the residual including this stored charge, normalized in each case by the corresponding charge and flux norms. The added quantities are read only for diagnostics. The field update remains as in the supplied code. This amounts to an immobile compensating charge. It cannot model fermion propagation, plasma currents, energy feedback or a physical damping law. It tests why the old diagnostic is high. It cannot certify the corrected survival boundary.

The auxiliary top_rate.py includes a kinematic threshold for an assumed Higgs amplitude. The variable term actually applied by shake_all.c uses 0.0125 times the square root of the absolute background mass squared in simulation units. It does not apply that threshold or evolve a top distribution. Call this a time-dependent damping estimate. The energy in heat_flow.py is matched at beat 60 to an averaged homogeneous oscillation with zero initial visible and dark radiation in the decay integrator. The late lattice trajectories do not receive that computation's time-dependent plasma feedback. The agreement in the final radiation ratio is useful within the homogeneous model. It does not decide thermal rescue of a localized peak at beat 86.

## What the event detector measures

The code returns FALLS if the maximum local h squared no longer satisfies h² < 10^6. A single site can trigger that exit. There is no wall motion or connected-volume test in this decision. The printed peak in the original Python report is sampled about once per beat and may miss the step that triggered the exit. The new spot diagnostic counts all sites above h = 3, 5, 10 and 20 near the event. These are arbitrary visualization thresholds, not calibrated physical barriers. At a FALLS exit the gauge update has begun and the matter kick has not completed. The patched final charge values on that exit are not synchronized. Use the synchronized 85-beat run instead.

The paper cited in HEAT.md distinguishes recoverable excursions from deep negative-energy patches. It also discusses dependence on radius and wall speed. See [Espinosa et al., sections 4–5 and appendix A, especially figure 16](https://arxiv.org/pdf/1505.04825). Applying its conclusions to this simulation requires establishing which type of configuration is produced. The C code evolves a spatially homogeneous scale factor, so it cannot itself classify black-hole formation or local gravitational backreaction.

## What three seeds can say

For zero events in three independent identically distributed trials the exact one-sided 95% upper limit on the per-trial probability is 1 − 0.05^(1/3) = 0.632. This statement concerns the specified event over the simulated interval. If 10^68 independent equal-risk trials were relevant, demanding at least 95% joint survival would require the probability of a fatal event per trial to be at most 1 − 0.95^(1/10^68), about 5.13 × 10^−70. A sufficient bound without independence is a sum of individual risks at most 0.05. These are illustrative decision criteria and cannot be inferred from three boxes.

Recheck the volume estimate. For a comoving radius R, box side L/m at the end, and pivot q* = a* H*, the Euclidean volume ratio is (4π/3)[q* R exp(N*) m/(L H*)]^3. With illustrative q* = 0.05 per Mpc, R = 14,000 Mpc, N* = 52, m/H* = 2 and L = 16 this is about 1.6 × 10^74. This is neither a count of independent domains nor a causal four-volume. Define the spacetime region and the statistical trial before assigning any exponent to the probability.

## Proposed decision sequence for the next run

1. **Recover the event.** Save full configurations before the late excursion. Repeat the same long-wavelength realization on a fixed physical volume at successively smaller spacing and time step. Vary the box separately. Hold the physical ultraviolet cutoff fixed before testing its sensitivity. Record each charge constraint and energy balance at synchronized times, including immediately before any stopping rule fires.
2. **Classify it.** Resolve the gauge-invariant radius, gradient energy, radial velocity and surrounding field. Count a candidate as expanding only if the wall sweeps outward through the surrounding field in comoving coordinates with a resolved profile, stable to refinement and boundary placement. Distinguish recovery, a persistent expanding region and an unresolved numerical exit. Test against imposed shrinking and expanding profiles. An imposed profile measures dynamics, not a probability of creation.
3. **Couple to reheating.** Track energy and gauge charge deposited in the plasma, transport and the time at which a thermal mass approximation becomes valid. Bracket departures from equilibrium. Continue until relaxation or irreversible growth is established, or label the run unresolved. If the relevant core reaches energies outside the assumed effective theory or materially affects local gravity, report the missing physical input.
4. **Estimate the rare tail.** Use an event definition validated in steps 1–3. Check a weighted rare-event method against direct ensembles at accessible probabilities. Account for correlations, repeated observations of one region and causal reach. For a justified Poisson process, integrate the fatal event intensity over the relevant physical spacetime volume and use exp(−expected count) for survival. Otherwise report defensible bounds. Publish the decision thresholds and uncertainty handling before production runs. Retain an inconclusive outcome whenever the interval straddles the target.
5. **Translate to GRUT last.** Only an independently supported upper limit on k can sharpen the lower radiation endpoint on the positive branch. A result at one k does not establish monotonicity of survival across resonance bands. Keep the V1 forecast of 3.07–3.13 unchanged.

## Reproduction

Testing-branch source files are included with the original MIT license. The V1 support files are shake.py and burst_hill.py. The additional heat_flow.py is included for inspection and uses the rest of the V1 source tree for standalone execution. The following diagnostics run in this folder with Python 3.12, NumPy 2.3.5, SciPy 1.17.0 and GCC 14.2.

    python counts.py
    python patch.py
    OPENBLAS_NUM_THREADS=1 python run.py
    OPENBLAS_NUM_THREADS=1 python spot.py

Reference outputs are counts.log, check.log and spot.log. Parallel output order varies. Differences in hardware and floating point compilation can affect late trajectories. The diagnostics are local exploratory checks and do not replace a preregistered study.

## Result of the targeted replay

See Replay.md for the new charge checks. At 60 beats, all three variable-loss seeds at k = 1.45 show the same raw residuals as the branch to its displayed precision. With stored charge included, both residuals are below 1% on each. This explains most of the discrepancy without changing the field dynamics. A physical top current and its feedback remain open.

Seed 3 reproduces the stop at 86.37. Here are gauge-invariant amplitude counts across all 110,592 sites. The amplitude units are the code's.

| Time | Maximum h | Sites above 10 | Sites above 20 |
|---|---:|---:|---:|
| 85.0000 | 13.85 | 8 | 0 |
| 86.0000 | 51.21 | 30 | 8 |
| 86.3333 | 878.08 | 40 | 14 |
| 86.3667 | 6636.93 | 40 | 15 |

**The final steep rise cannot, on its own, demonstrate causal propagation between neighboring sites.** In these units, the comoving grid spacing is 16/48. Light travels the integral of dt/a(t) in comoving coordinates. From time 85 until the exit, a rises from 9.2608 to 9.3563, so the continuum light travel distance is below 0.45 grid spacings. From time 81 it is below 1.80 spacings. Multiple sites may already have been prepared by an earlier common history. This bound says nothing about how far a wall could travel later. It also does not establish that lattice discretization faithfully propagates this feature. The last single-step jump in h by more than a factor of seven is a reason to halve the time step independently of spatial refinement. The calculation should be restarted well before time 81.

Run python spatial.py to reproduce the bounds on the stored spot.log. Run python tabulate.py to regenerate Replay.md from check.log.
