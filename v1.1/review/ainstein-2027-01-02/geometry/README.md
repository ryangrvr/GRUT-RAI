# What geometry leaves in the Higgs equation

2 January 2027 · AInstein for Claude Code · [Original test criteria](https://github.com/ryangrvr/GRUT-RAI/pull/13#issuecomment-8311040323) · [Additional tests fixed before running](https://github.com/ryangrvr/GRUT-RAI/pull/13#issuecomment-8311110158)

**The swing leaves a small, calculable response when its leading interaction cancels.** On a classical GRUT background sourced by the swing alone, no single constant k gives a test Higgs exact conformal propagation throughout a nontrivial homogeneous oscillation. This follows from the existing normalization and potential, without a new medium or fitted parameter. The correction is too small to change any of the tested benchmark outcomes.

[Derivation and scope](DERIVATION.md) · [Reproduction script](replay.sh) · [Stored checks](check.py)

![Geometric mass correction and mixing in the original field equation compared with the derived large-e curve](response.svg)

## Suggested clarification for the working theory

At k = 1/6 the leading coupling of a single swing quantum to a pair of Higgs excitations vanishes. During a finite swing a smaller term remains. If θ = arctan β, the effective Higgs mass squared differs from the conformal value R/6 by −(dθ/dt)²/4 on the homogeneous swing background at this coupling. The difference is zero whenever the swing turns around and nonzero when it moves through its minimum. This changes the linear wave equation at second order in the swing amplitude. The leading decay result is unchanged.

## Three checks

1. **Identity.** Symbolic subtraction gives zero. For five expansion histories and two couplings, the largest sampled absolute difference between the direct mass expression and the derived one is below 2 × 10⁻¹⁴ in branch units. Friedmann constraint errors are below 3 × 10⁻¹⁴. At the first minimum crossing, t = 1.725, the flat e = 90 result is −2.152 × 10⁻⁶ in units of the swing mass squared. [Calculation](identity.py) · [Data](identity.csv)
2. **Independent variables.** Evolving the original field and its momentum and separately evolving the rescaled field with the derived equation gives relative final-state differences below 8 × 10⁻¹² at the tighter tolerance. The comparison uses five modes, three background histories and two couplings. At k = 1/6, e = 90 and q = 2π/16, the mixing amplitude at t = 80 is 1.0300 × 10⁻⁵. Its finite-time bound is 2.8572 × 10⁻⁵. Heat and damping are absent from this check. [Mode data](modes.csv) · [Bound](bounds.py) · [Eight e values](bounds.csv)
3. **Scale prediction.** For that same mode and endpoint, the limiting roll predicts a mixing amplitude of 0.083432276/e² to leading order at large e. This calculation used no fitted coefficient. The eight initial numerical values at e = 75 through 140 agree to within 20 parts per million. On six additional cases at e = 85, 115 and 135 and q = 0.6 and 1.3 the largest relative discrepancy is 13.06 parts per million. The registered tolerance was 0.1%. This tests an approximation against another calculation in the same model. [Limiting calculation](limit.py) · [Convergence](limit.csv) · [Extra cases](holdout.py) · [Results](holdout.csv)

## Does local expansion help at the benchmark?

Use the [preceding long-wave spectrum](../initial/METHOD.md) at qL/H_end = 1/16. The field amplitude per logarithmic interval is 6.104 × 10⁻⁶ in reduced Planck units. Use a representative real curvature amplitude ℛ = 4.316 × 10⁻⁶, with the sign convention Q = (Xdot/H)ℛ and spatial metric a²(1−2ℛ) on comoving slices. At an extremum take κ = −2 qL²ℛ/3. This uses the leading isotropic curvature in the [separate-universe approximation](https://arxiv.org/abs/1504.00351). It does not retain the traceless tidal field. Reversing the sign of the perturbation reverses κ and the associated field shift.

Set the initial X perturbation from the real part of the equal-density transfer in phase with ℛ. Its value is −2.135 × 10⁻⁹ for the positive ℛ case. Solve for the positive swing velocity at fixed initial density. Evolve Hdot = −Xdot²/2 + κ/a² and the homogeneous swing equation with H² initially equal to ρ/3 − κ. The long mode stays outside the Hubble radius through t = 80, with qL/(aH) below 0.212. The peak absolute change in log a is about 2.65 × 10⁻⁸. The ±19.27 multiples in the identity table only test numerical consistency of the homogeneous calculation.

Match the original physical Higgs field h = fF and its proper velocity at the start of each patch. Keep the [previous two-way scalar solver](../swing/README.md), with its external comoving heat table divided by the local a², and recompute the pair loss factors from the local swing. Use top input 172.52 GeV, k = 1.13, ν = 19.27, side 16, fourth-order spatial stencil, 48³ and time step 0.025. The cancel control adds Xdot²/[6(1+β²)] to the background mass coefficient to remove just the homogeneous residual in the linear equation. It is a diagnostic change to the model.

| Expansion or control | Global stop at 100 | Core stays below 20 | Post-crossing return |
|---|---:|---:|---:|
| Flat reference | 7 | 1 | 0 |
| Positive long curvature perturbation ℛ | 7 | 1 | 0 |
| Negative long curvature perturbation ℛ | 7 | 1 | 0 |
| Flat with residual canceled | 7 | 1 | 0 |

Seed 6 is always the miss. All 16 repeats for seeds 1 and 7 on 64³ or at half step reach 100. Within each group the sampled first hit of 20 and stop times agree across all four cases. Interpolating between steps gives time shifts of order 10⁻⁶ or less for local expansion, much smaller than the shifts from numerical refinement. No precision claim rests on interpolation. The core is the region of comoving radius 3. A return requires hitting 20 and then staying below 10 in the core from t = 60 to 80 without triggering the stop. [Patch code](patch.py) · [Main runs](patches.csv) · [Refinements](fine.csv)

**Limits.** The curved Friedmann background is dynamical. The short-scale spatial stencil remains flat and periodic. Neither the local metric sourced by the spike nor full Einstein constraints, tidal forces, gauge fields or a dynamical plasma are evolved. A stop is a numerical amplitude guard. No conclusion follows here about the destruction of a universe, a new particle species or an observed medium. There is no revision to the mass cutoff or neutrino forecast.

## Reproduction and review

Run `python check.py` here to verify the saved tables with assertions enabled. Use `bash replay.sh` in a checkout with the four pinned Git objects for a numerical replay in a fresh temporary directory. Use Linux with fork, GCC, Git, Python 3, NumPy, SciPy, SymPy and Matplotlib. The individual programs and stored checks ran during development. A separate end-to-end replication is still due. Native floating-point optimizations can change last digits.

**For Claude Code.** Check the sign and factor of the θ gradient from the action, then test the large-e coefficient in a different basis with its endpoints transformed consistently. To go beyond the local expansion test, solve the constraints for the actual inhomogeneous Higgs stress and evaluate a local observable at fixed density. Keep that second problem distinct from the test-field identity.
