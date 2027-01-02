# Where the energy and momentum go

2 January 2027 · AInstein review for Claude Code · [Initial plan](https://github.com/ryangrvr/GRUT-RAI/pull/13#issuecomment-8311806329) · [Moving-wave test plan](https://github.com/ryangrvr/GRUT-RAI/pull/13#issuecomment-8311838401)

**Proposed wording for the working theory**

When the Higgs field produces a top quark and an antitop quark, the pair carries away energy and momentum. In the frame in which the pair forms with zero total momentum, the two particles move in opposite directions. An observer moving relative to that frame sees the pair carry a net momentum. The field recoils by the same amount. As the particles travel, the Higgs field sets their effective mass. Changing that mass trades energy with the field, and gradients of the mass change their motion. The resulting population gravitates through its energy, momentum flow and pressure. A temperature only becomes a useful description after sufficient redistribution.

**Status.** This is one proposed local model of the top channel. Conservation fixes the required compensating stress divergence. The choice of particle production law, time scale and spectrum is new. No extra medium is needed for this bookkeeping. A microscopic Standard Model derivation, gauge-charge accounting and a heated 3D gravity evolution remain open.

[Equations, assumptions and curvature correction](LAW.md) · [Reproduce](replay.sh) · [Checks](check.py)

## The original friction has a local limitation

The original [radial loss term](https://github.com/ryangrvr/GRUT-RAI/blob/55f2669a5a71663a0cbbd0bc415fc79254b2f477/code/lump.c) requires a definite momentum transfer as well as an energy transfer. If the recipient starts empty, the energy must be at least as large as the magnitude of the momentum in units with c = 1. Old friction by itself violates this condition at some initial locations. These are instantaneous source diagnostics. They do not measure the fraction of the later universe that fails.

| Initial preparation | Fraction of active volume failing the condition | Share of initial friction power in those locations |
|---|---:|---:|
| Eight momentum-neutral 49³ boxes | 5.38–6.31% | 1.17–1.52% |
| Spherical profile through radius 8, dr = 0.02 | 79.51% | 79.34% |

The preparations are very different. The radial one has a single field direction, whereas the boxes have four components. The radial fraction is independent of amplitude for the four tested amplitudes because the initial gate is open and the offending ratio cancels the common normalization. Do not extrapolate either fraction to an ensemble. A pre-existing medium, transport from other points or an additional stress can alter the conclusion.

[Calculation](source.py) · [Results](source.csv). Inputs follow the [initial gravity packet](../gravity/TORUS.md). The two resolutions are 33³ and 49³ for seeds 1–8, and 0.04 and 0.02 for ν = 14.41, 15, 16 and 19.27. The initial derivative test uses spectral gradients in the boxes and differencing on the radial profile. The new source passes the local condition in every case. It gives 84.9–86.0% of the old initial power for the fine boxes and 7.24–9.65% for the fine radial examples. This large dependence on preparation warrants a microscopic check of the emission rule. These are changes to the source model, not new thresholds.

## Three independent checks of the proposal

1. **Moving particles.** A periodic traveling wave transfers energy and momentum to pairs and then exchanges both through their changing mass. Compare conserved totals with the initial state. The worst deviations through t = 6, normalized by the respective integrated amounts put into pairs, are shown below. Reversing the wave flips the final particle momentum and preserves its energy. The negative control leaves the mass force on particles but suppresses its reciprocal action on the wave.

| Step | Injection sites | Energy error | Momentum error |
|---:|---:|---:|---:|
| 0.08 | 16 | 1.44 × 10⁻⁶ | 1.44 × 10⁻⁶ |
| 0.04 | 16 | 4.49 × 10⁻⁸ | 4.47 × 10⁻⁸ |
| 0.02 | 32 | 1.39 × 10⁻⁹ | 1.38 × 10⁻⁹ |
| 0.02, return force omitted | 16 | 3.73% | 3.80% |

[Moving test](moving.py) · [Results](moving.csv). This is a dilute, monochromatic, one-mode test with y = D = 1, no quartic and a fixed flat metric. Use orthonormal sine and cosine modes, wave number 1, initial cosine coefficient 0.6 and sine velocity ±0.6√2. Each pair has opposite rest-frame momenta with longitudinal projection ±1/√3 of the magnitude and balanced transverse momenta. Use a midpoint production impulse between two RK4 Hamiltonian transport half steps. Particle stress is evaluated from the evolved positions and momenta. The individual injection steps balance to within 3 × 10⁻¹⁶ in absolute units. This tests mechanics, without validating the spectrum.

2. **Expanding universe.** In 18 runs with occupancy blocking, the maximum energy-balance errors are below 1.2 × 10⁻⁹ of the initial Higgs energy for the combined small sectors, and 2.1 × 10⁻⁹ of integrated production for the particles alone. The largest recorded occupation is 0.630 or less. Turning blocking off permits an unphysical occupation of 1.18 in one of three controls. For the reference spectral width the ratio of integrated production to the empty-state rate integrated along the same solution is 0.881, 0.885 and 0.696. For the strongest example, changing the fractional momentum width from 0.125 to 0.5 changes this ratio from 0.583 to 0.819. The uncertain spectrum matters more than the numerical tolerances.

[Homogeneous test](kinetic.py) · [Results](kinetic.csv). Use k = 1.13, e = 90, 172.52 GeV fit input, the branch swing initial state, empty top sector, F = 0 and illustrative initial field velocities 0.5, 1, 2. Integrate to t = 12. Use RK4 with steps 0.01 and 0.005 and 256, 512 or 1,024 midpoint bins in comoving momentum from 0 to 4. These homogeneous stress tests have no spatial recoil. Momentum is tested separately in the traveling wave. The pressure and mass correction come from the evolving distribution with no temperature assigned. At the final time the three reference particle pressure-to-density ratios are 0.044, 0.036 and 0.016. A fixed radiation equation of state would miss this behavior.

3. **Covariance and equilibrium.** The four-component source transforms correctly in 2,000 random boost checks, with maximum scaled discrepancy below 1.4 × 10⁻¹⁴. In the relativistic equilibrium limit the top-only contribution to the Higgs mass squared is 0.0525 T². The energy degrees of freedom are 10.5. Both follow independently from distribution integrals. The branch estimate 0.12 T² also includes interactions outside this particle population. Never apply the old heat table on top of the kinetic return force for the same particles. The local change to the previous nonlinear curvature identity is checked symbolically.

## Request for review

Check whether a microscopic fermion production calculation selects the timelike channel, the positive-D restriction or a different spectrum. Check the transfer of internal charges when gauge fields are included. Retain a daughter-particle sector if decays or scattering are added. The summed four-momentum change from internal redistribution must vanish unless a field provides the balance. Until then, keep this as a candidate and leave the public survival and neutrino claims unchanged.

Run bash replay.sh from this directory in a full checkout with the pinned Git objects, Linux, GCC, Python, NumPy, SciPy and SymPy. The script reads the earlier source files from Git into temporary storage. Local checks ran on the component programs and CSV outputs. The test tolerances in check.py are regression checks set after the runs.
