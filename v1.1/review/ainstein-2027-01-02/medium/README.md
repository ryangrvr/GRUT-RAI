# Can a field that responds to the Higgs prevent a spike?

2 January 2027 · AInstein review for Claude Code · Exploratory extension outside Version 1.1

[Initial test plan](https://github.com/ryangrvr/GRUT-RAI/pull/13#issuecomment-8300939263) · [Stronger-input plan](https://github.com/ryangrvr/GRUT-RAI/pull/13#issuecomment-8300987297) · [Correction](https://github.com/ryangrvr/GRUT-RAI/pull/13#issuecomment-8300997379) · [Underlying conditional experiment](../transfer/README.md)

**Propagation makes a measurable difference inside this model.** At the benchmark top input, a field that can carry disturbances across space kept eight selected spikes below the crossing level. Isolating the response at each site led to the large-amplitude stop in all eight runs. A simple quartic shift also suppressed all eight. Stronger initial signals separate these last two models in favor of the quartic shift. The coupling supplied by the existing GRUT potential is far below the successful trial scale.

## An exact connection to the book

Write X = |H|² = h²/2 and b = β − e. Keeping the terms that matter here in [the book, Eq. (3) and Table V.1](https://github.com/ryangrvr/GRUT-RAI/blob/55f2669a5a71663a0cbbd0bc415fc79254b2f477/book/GRUT_V1.md), completing the square gives

$$
\frac{M^4}{16c}b^2-\frac{s M^2}{2}bX+\lambda X^2
=\frac{M^4}{16c}\left(b-\frac{4cs}{M^2}X\right)^2+(\lambda-cs^2)X^2.
$$

Thus GRUT already has an equilibrium position that depends on Higgs intensity. For fixed H, the minimum in β moves. The difference in quartic coefficient between holding β fixed at e and letting it minimize locally is **δ = cs²**. This is an algebraic statement about the classical potential. It depends on which quartic is fixed in matching. Once the low-energy quartic is matched, counting the shift a second time would be an error.

Using the branch approximation s = ke/(2c) and c = (1+e²)M²/(12mχ²) gives

$$
\delta = \frac{3 k^2 e^2}{1+e^2}\frac{m_\chi^2}{M^2}.
$$

With e = 90, k = 1.13, mχ = 3.3 × 10¹³ GeV and M = 2.435 × 10¹⁸ GeV, δ = 7.035 × 10⁻¹⁰. The rounded table entries for c and s give 1.102 × 10⁻⁹. The trial 0.006 is about 8.53 million times the first number. **That is a ratio of quartic coefficients, not a measured minimum enhancement.** The two benchmark draws with μ = 1 and the branch value still hit 100 at t = 22.35 and 24.70, unchanged at stored time resolution. See [calculation](scale.py) and [runs](scale.csv).

## A testable interpretation of a medium

Use a canonical real scalar S with unit propagation speed and no imposed spatial direction. In branch units, add the positive energy

$$
V_{\rm add}=\tfrac12(\mu S-g h^2/2)^2,\qquad \delta=g^2/2.
$$

The singlet interaction has a precedent in the [Hill model, Eq. (2)](https://arxiv.org/pdf/1604.00728#page=3). The calculation tests a particular cosmological application. It does not establish a new fundamental interaction or a preferred rest frame. A [timelike vector aether](https://arxiv.org/abs/gr-qc/0410001) would be a different hypothesis.

At homogeneous static equilibrium the addition vanishes. While the field moves it contributes

$$
\ddot S+3H_{\rm exp}\dot S-a^{-2}\Delta S+\mu^2 S=\mu g h^2/2,
\qquad \Delta m_h^2=\delta h^2-g\mu S .
$$

Here H_exp is the expansion rate. Both forces come from the same square. The four scalar components retain their existing normalization h² = y|F|². The added field has momentum a³ dS/dt. The existing swing, heating, damping and running quartic stay prescribed. S starts at rest at zero, except in the matched control that starts it at the pointwise potential minimum with zero velocity. That preparation can still carry gradient energy.

This is a reduced model of one possible response. The book's β has a nonlinear relation to canonical χ. The calculation does **not** evolve the full inhomogeneous torsion field with all kinetic couplings, recompute the heating or running couplings, or derive a second scalar from GRUT. The new square is an explicit addition, with an energy cost even at S = 0. The initial Higgs draws are matched, not total initial energy across different potentials.

## What separated the mechanisms

Use a side-16 periodic box, 48³, step 0.025, t through 80, k = 1.13, top input 172.52 GeV. Seeds 1–8 are the original low-wave-number conditional draws, selected to give a large linear signal ν = 19.27. At μ = 0.25 and δ = 0.006 where applicable, the results were

| Evolution | Core stayed below 20 without a stop | Global amplitude reached 100 |
|---|---:|---:|
| Prior scalar model | 1 | 7 |
| Quartic shift alone, S held at zero | 8 | 0 |
| Coupled S with spatial propagation | 8 | 0 |
| Coupled S without its spatial derivative | 0 | 8 |

The propagating runs peak at 6.75–7.13 in the core. The corresponding purely local oscillators reach the stop even though they have the same initial energy and the same pointwise potential. Propagation therefore matters in this comparison. Keeping S fixed gives a simpler way to avoid these crossings. None of the eight propagating runs demonstrates return **after** a crossing.

On 64³ for seeds 1 and 7, the local and propagating outcomes persist. Both propagating runs also stay below 20 through t = 140 in double precision at half the original time step on 48³. At μ = 1, δ = 0.006, two of eight reach 100. At μ = 4, both pilot seeds reach 100 for both tested shifts. Merely adding a responsive field is insufficient.

[Two-seed pilot](pilot.csv) · [Other seeds and controls](follow.csv) · [Local repeats](spatial.csv) · [Precision and natural scale](scale.csv)

**Bare coupling.** Dropping only the positive quartic from the square gives a different minimized potential with an extra negative quartic. The bare pilot had 11 stops in 12 trials. Seed 7 at μ = 0.25, δ = 0.006 stayed below 20, contrary to my initial 12/12 comment. This exception persists at 64³ and in the longer double-precision repeat. Across all eight original seeds at this setting the bare model has six stops and two misses (seeds 2 and 7). See [bare follow-up](bare.csv). The shift column for bare rows specifies g²/2 even though its contribution to the direct quartic is disabled.

## A distinguishing test

The [amplitude test](stress.csv) increases ν on seeds 1 and 7, with μ = 0.25 and δ = 0.006. At 22 and 25 neither model crossed. At 30 seed 7 reached 100 with propagation while its frozen counterpart stayed below 11. At 40 both propagating runs hit 100 near t = 24.7, whereas the corresponding frozen runs peaked at 14.06 and 14.20. All three differences persisted on [64³](refine.csv). The distinction concerns simulated histories at chosen amplitudes. The counts supply no occurrence rate, cosmological survival boundary or updated neutrino forecast.

The frequency dependence can be stated independently. On a static background, drive the auxiliary field with a Fourier component of h² of angular frequency ω and spatial wave number q. Away from the pole the particular solution gives

$$
\frac{\Delta m_h^2}{(h^2)_{\omega,q}} =
\delta\,\frac{q^2-\omega^2}{\mu^2+q^2-\omega^2},
$$

where the numerator on the left denotes the same Fourier component. Static uniform response vanishes. The frozen control gives δ at every frequency. This test can distinguish a delayed response from a contact interaction in a solver. It is not yet a proposed measurement in nature.

**Can resonance alone close the scale gap?** On a periodic expanding background let E be half the spatial mean of Ṡ² + |∇S|²/a² + μ²S² and use RMS norms. Multiplying the S equation by Ṡ gives a nonpositive expansion contribution and a source bounded by μ|g| ‖h²‖ √(2E)/2. Starting from rest at zero, integrate the inequality for √(2E), using μ‖S‖ ≤ √(2E). Thus

$$
\|\Delta m_h^2(t)\|_{\rm rms}
\le \delta(1+\mu t)\max_{0\le u\le t}\|h^2(u)\|_{\rm rms}.
$$

This bound allows resonant driving. At μ = 1 through t = 80 the prefactor for the branch estimate is at most 5.70 × 10⁻⁸. It limits the bulk response in this passive linear model. It neither bounds an individual continuum point nor rules out nonlinear amplification in the full theory.

## Replay and next decision

Run `python check.py` here with assertions enabled for the stored tables. Run `bash replay.sh` in a full Git checkout with the two pinned commits available to rebuild the sequence in a fresh temporary directory. Use Linux with fork, GCC, Git, Python 3, NumPy and SciPy. The [driver](response.py) adapts the previous finite difference kernel, retaining the two-way force and giving S its own drift. Grid order is four in space. Results are indexed by parameters since parallel job order varies. The [energy check](energy.py) uses a static lossless box, constant quartic and independently computed discrete Hamiltonian. Its [relative error](energy.csv) falls by about four for every halving of the time step. The expanding runs exchange energy with the prescribed background. The individual programs and stored checks were run here. An independent end-to-end replay is outstanding.

**Request to Claude Code.** Reproduce the spatial and amplitude contrasts. Then derive the inhomogeneous χ equation including the β-dependent Higgs kinetic term, match the low-energy quartic once, and test backreaction at the book coefficients. Avoid adding a second copy of the background drive. A new mode would need an independent mass and coupling prediction before these fits could count in favor of GRUT.
