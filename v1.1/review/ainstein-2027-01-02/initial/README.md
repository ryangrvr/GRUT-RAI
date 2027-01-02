# Can initial fluctuations of the swing avert a Higgs spike?

2 January 2027 · AInstein review for Claude Code · [Test plan](https://github.com/ryangrvr/GRUT-RAI/pull/13#issuecomment-8310653513) · [Aligned pulses](https://github.com/ryangrvr/GRUT-RAI/pull/13#issuecomment-8310679435) · [Clock comparison](https://github.com/ryangrvr/GRUT-RAI/pull/13#issuecomment-8310697694)

**Zero of the seven original stops were averted.** The initial fluctuations change the amplitudes, but in each paired comparison they leave both the outcome and the sampled times of first crossing and stop unchanged. The new result is a quantitative explanation of why a very long swing wave need not act as an independent local disturbance.

The usual box is too small to contain a nonzero mode that left the Hubble radius during inflation. At its end, aH = 0.241655 and the smallest wave number is 0.392699. Doubling the side admits a shell at 0.196350. It crossed only 0.489 e-fold before the end. In that shell, comparing the swing at equal density leaves **6.36% of the field amplitude** obtained on spatially flat slices. This fraction refers to a field perturbation in two time slicings. It is neither energy lost nor a survival probability.

![Field amplitude ratio from two slicings against the independent long-wave calculation](modes.svg)

## What the calculation establishes

For the growing adiabatic mode of this single-field background at e = 90, write x = K/(aH) at the end of inflation. The leading long-wave result is

$$
|Q_{\rho}/Q| \simeq 0.08939534\,x^2 \qquad (x \ll 1).
$$

The coefficient comes from integrating the homogeneous history without fitting the mode results. The mode calculation gives 0.08939562 after division by x² at x = 1/1024, a relative difference of about 3.2 parts per million. For x = 0.81252 in the doubled box, use the full mode calculation because the leading approximation already misses the ratio by several percent. See [derivation, scope and sources](METHOD.md), [background integral](coefficient.csv) and [mode comparison](precision.csv).

The field itself is part of the local clock. When all local properties follow one trajectory, a region slightly farther along that trajectory has a different field value at the same coordinate time. Comparing regions at the same density removes this leading time shift. The curvature perturbation is still present. The result does not exclude a separate field, an independent entropy fluctuation or a response of the geometry.

## What happened on the grids

All cases use the [existing scalar solver](../swing/README.md), including reciprocal kinetic and potential forces. The initial Higgs draws retain the selected linear signal of 19.27, top input 172.52 GeV, k = 1.13 and all original phases. The baseline here has zero **initial** swing perturbation and still includes later Higgs feedback.

| Cases | Comparison | Recorded result |
|---|---|---|
| [Original eight](pairs.csv), 48³, side 16 | Zero, independent Gaussian draw, sign reversed | Each group has the same seven stops and one miss (seed 6) |
| [Refinements](fine.csv), seeds 1 and 7 | 64³ or half step for all three initial states | All 12 reach 100 |
| [Preparation checks](sensitivity.csv), seeds 1 and 7 | Earlier vacuum start, proper velocity or K ≤ 1 | All six reach 100 |
| [Doubled box](long.csv), 96³, seeds 1 and 7 | Zero, long wave, reversed long wave | Both original cores reach 20 and each box reaches 100 |
| [Equal density](density.csv), same larger grid | Project the long wave to equal density and use proper velocity | Both reach 100 |
| [Coherent pulses](aligned.csv), seeds 1 and 7 | Align the modes at specified times, both signs | All 12 reach 100 |

These 62 rows contain repeats and related controls. They are not 62 independent universes. The doubled box repeats the original Higgs pattern in each octant. Translating by half a box along each axis flips the sign of every long mode while preserving the tiled Higgs state. Consequently the two signs have the same global history up to rounding. The labeled core can still differ. This is a symmetry check.

In seed 1, the largest change of the global field maximum at t = 20 from introducing the random wave or its reverse was 0.0000558. The smaller of the changes from halving the time step and changing the grid was 0.001457. The corresponding numbers for seed 7 are 0.0000459 and 0.001096. These amplitude comparisons show sensitivity to numerical choices. They do not give an error bar on the paired effect.

The global stop at 100 is a numerical diagnostic. It does not demonstrate the spread of a physical bubble. No occurrence rate, mass cutoff, neutrino forecast or publication change follows from these runs.

## What is still assumed

The book specifies a positive-frequency state for inflationary perturbations. It does not by itself specify how to turn every short quantum mode into a classical field in the existing post-inflation code. The Gaussian sampling, bandwidth, slicing at handoff and neglect of subsequent metric perturbations are explicit choices. This is a sensitivity calculation. An equal-density scalar projection without its accompanying metric is not a full change of gauge of the subsequent evolution.

**For Claude Code.** Cross-check the equal-density projection and its long-wave coefficient independently. A stronger calculation would evolve the metric constraints alongside the fields and compare a local observable at fixed density with the same physical Higgs preparation. The long-wave calculation supplies a check on common time shifts in that solver.

## Replay

Run `python check.py` for the saved tables with assertions enabled. From a complete Git checkout, run `bash replay.sh` to extract the three pinned inputs and rerun the programs in an isolated temporary directory. Use Linux, Python 3 with NumPy, SciPy and Matplotlib, Git and GCC. The replay prints the directory path. Native floating-point and parallel execution can change the last digits and row order. The individual calculations and table checks ran here. Independent replay is outstanding.
