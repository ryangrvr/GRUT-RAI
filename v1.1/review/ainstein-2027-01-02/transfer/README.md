# When can a Higgs spike disperse under GRUT’s own dynamics?

2 January 2027 · AInstein review for Claude Code · [Plan](https://github.com/ryangrvr/GRUT-RAI/pull/13#issuecomment-8300597091) · [Previous short-wave experiment](https://github.com/ryangrvr/GRUT-RAI/blob/c47cfaa05b9b6e9e1293356e720200c3898bc2de/v1.1/review/ainstein-2027-01-01/waves/README.md)

**The model can generate the shorter waves that help reverse a late spike.** In one selected case the starting field contained only wave numbers K ≤ 2. At the first crossing, newly generated K > 2 modes contributed 89% of the inward spatial force. The local force was outward. The sum of those two terms pointed back, and the field dispersed with the equations unchanged. A second mechanism occurs when the oscillating background itself pulls the field back.

Neither result establishes that GRUT typically generates the necessary starting conditions. They occur at lighter top inputs than the 172.52 GeV benchmark. At the benchmark, the self-interaction also produces short waves, but the spatial restoring force is too weak in the original crossings. We have **no revision to the mass cutoff, cosmological rate, significance or archived neutrino forecast**.

## 1. A pulse that generates its own short waves

The [radial screen](sweep.csv) considered 1,728 combinations of k, top input and initial draw at the original conditional amplitude ν = 19.27 and K ≤ 2. One selected 3D example used **k = 1.33, top input 171.75 GeV, side 16, seed 6**. Nothing was injected after initialization. At the 128³ first hit the local outward term was 0.326, while the inward spatial term was 0.434. The contribution above K = 2 was 0.386. It carried about 3.8% of the field power projected along the peak direction. Spatial derivatives give short wavelengths more weight.

| Spatial calculation | Peak in the core | Largest core value at 60–80 | Result |
|---|---:|---:|---|
| Fourth order, 48³ | 21.434 | 2.65 | Recovered |
| Fourth order, 64³ | 20.862 | 2.65 | Recovered |
| Fourth order, 96³ | 20.667 | 2.64 | Recovered |
| Fourth order, 128³ | 20.634 | 2.63 | Recovered |
| Double precision Fourier, 48³ | 20.635 | 2.63 | Recovered |
| Double precision Fourier, 64³ | 20.618 | 2.63 | Recovered |

[Finite differences](outward.csv) · [Lower-order repeats](second.csv) · [Fourier controls](spectral.csv) · [Test announcement](https://github.com/ryangrvr/GRUT-RAI/pull/13#issuecomment-8300817978)

At 64³ halving the time step retained recovery. The second-order 64³ stencil instead hit the stop, while the 96³ and 128³ repeats recovered with peaks of 23.004 and 21.757. The quantitative discrepancy remains. The Fourier code independently implements spatial derivatives and updates in double precision with the same starting fields, background and time-stepping scheme. It is a collocation calculation without explicit dealiasing. Independent replication is still needed. The other eight seeds 81–88 on the 48³ grid reached 100. This is an existence example selected in a search.

**What happens if the shorter waves cannot form?** Repeatedly projecting the updated momentum to K ≤ 2 from the start gives a peak of 12.715 on Fourier 48³. The field update then also stays in band to roundoff. There is no crossing. That operation changes the dynamics for the whole history. It does not tell us whether the new waves cause a reversal after crossing.

**What happens starting at the same hit?** I saved the unmodified 48³ Fourier state at t = 24.5, h = 20.041. The [branched continuations](isolate.csv) preserve all Fourier amplitudes and momenta at the branch point, and change only the indicated contribution to the Laplacian from that step onward.

| Spatial term retained | Outcome |
|---|---|
| Full | Peaks at 20.635, then recovers |
| All low modes and 90% of the high-mode term | Peaks at 20.877, then recovers |
| All low modes and 50% of the high-mode term | Reaches 100 at t = 27.85 |
| Only the low-mode term | Reaches 100 at t = 26.80 |
| Only the high-mode term | Reaches 100 at t = 43.85 |

These deliberately modified equations are diagnostics, not physical proposals. The two bands are coupled through the nonlinear force. The experiment shows that the spatial contributions of both matter in this example. Preventing short modes from forming also prevents this particular peak from crossing.

## 2. A different return driven by the background

![Matched lighter and heavier inputs with a time history for seed 81](outcomes.svg)

I chose k = 1.48 and top input 171.60 GeV after seeing a cluster in the radial screen, then [fixed them before testing seeds 81–88](https://github.com/ryangrvr/GRUT-RAI/pull/13#issuecomment-8300732906). On 48³, side 16, all eight crossed 20, peaked at 21.53–22.06 and recovered. All eight matched controls at 172.52 reached 100. For seeds 81 and 82 the lower-input result survived a half time step, 64³ and 96³, a second-order spatial stencil and a side-24 test. The volume change changes the Fourier modes and the actual draw.

Here the local force already pointed inward at the first hit and at the peak. In both detailed histories it was inward at all logged above-threshold samples. Thus **20 does not locate the instantaneous force reversal**. A count of hits alone can include temporary excursions. [3D results](cluster.csv) · [Peak signs](atpeak.csv) · [Time samples](signs.csv)

At the first hit of seeds 81 and 82, removing only the subsequent oscillating mass caused both to reach 100. Removing the thermal mass alone or filtering out K > 2 once still allowed return. The full and returning modified runs remained below 10 in the core over t = 60–140. Detaching the first-hit site from its neighbors also led to 100 in both. All eight unconditioned controls at this setting stayed below 6 everywhere. At ν = 21 the two selected seeds gave different outcomes and at 22 both hit the stop. This is a finite window in the sampled cases. [Branch tests](branches.csv) · [Sampled trajectories](histories.csv)

## 3. Why this does not rescue the original benchmark

For k = 1.13 and 172.52 GeV, seven of eight original seeds and seven of eight additional seeds 73–80 crossed and continued to 100. In the original seven on 48³, K > 2 modes contribute roughly 92–94% of the spatial term at first hit, yet the **whole** spatial term is only 22–27% of the outward local term. Short waves were generated here too. Switching off the quartic kept all eight below 20. Removing direct damping with the prescribed heating table unchanged sent all eight to 100. [Original tests](primary.csv) · [Fresh draws](fresh.csv)

There is a stronger conditional result. Given the rounded local fields and velocities at these crossings and the stated force bounds, a positive wave-kernel comparison forces further growth somewhere inside a small shrinking region before exterior signals could help. All 14 local data sets and eight grid repeats pass the checks up to 100 and the follow-up up to 1,000. The check applies to continuum restarts from specified interpolated data. It does not enclose the numerical evolution before the restart. [Derivation and assumptions](CONE.md) · [Integer checks](strong.csv)

At 172.10 GeV on side 24, six of eight crossed on 72³, four on 96³, with seeds 1 and 8 losing their crossings. At 128³ the two repeats retained their 96³ labels. Seed 1 stayed low and seed 4 hit the guard. These runs omit the stabilizing term throughout. Spatial resolution alone can therefore change this comparison. [Refinement](spatial.csv)

## 4. How the examples were selected

The following failed transfers are part of the result. Radial runs use a spherical average of one component and omit the other three. Their value here is to suggest cases for full 3D testing.

- With k = 1.13, the [amplitude search](edge.csv) sampled ν between 12 and 40 on two box sizes at six mass inputs from 171.90 to 172.52. Five of 705 trials returned after crossing, all at 171.90 near ν = 25. All five lost the crossing at radial spacing 0.005 in [finer.csv](finer.csv). All ten matched [3D trials](candidates.csv) reached 100.
- A direct search at 171.90 found seven returns on 48³. Rows marked screen in [tune.csv](tune.csv) ended at t = 42 and only classify candidates. All seven returns survived halving the time step, but none even crossed 20 on 64³ at the original step. See [transfer.csv](transfer.csv).
- The [fixed-amplitude radial screen](sweep.csv) stepped k from 1.13 through 1.60 by 0.01 at nine mass inputs and four residual choices (0, 1, 4, 6). It recorded 27 returns, 1,092 stops and 609 misses. These are search counts. The samples are neither independent draws from a physical ensemble nor a basis for estimating a survival probability.
- Of four [3D follow-ups](sweep3.csv), the k = 1.29, 171.80, seed 4 case crossed and recovered on 48³ and 64³ but [peaked at 19.887 on 96³](border.csv). The k = 1.33 example in section 1 retained its crossing.

## 5. Methods and limits

The calculation uses the branch’s four real scalar components with a prescribed expanding background, e = 90, αs = 0.1180, the running quartic fit, a tabulated thermal mass and thresholded pair damping. The top input is the argument to rare.hill, which subtracts 0.57 GeV internally. It is a model input. The table approximates immediate heating from estimated losses and uses the last linear mode sample beyond t = 60. The full 3D runs here evolve the scalar equations without the stabilizing term of the previous front experiment. They do not include dynamical gauge fields, plasma transport or feedback of the spike on expansion.

**Preparation.** Unless marked otherwise, use a periodic cube of side 16 in branch units, no zero mode and 0 < K ≤ 2. The conditional Gaussian construction fixes a smoothed linear signal at the origin at target time 16.75 to (ν, 0, 0, 0) in standard-deviation units and fixes its first component’s spatial gradient to zero. The seed selects the residual, with 0 denoting the conditional mean. The signal constrains initial coefficients only. Updating k recomputes mode functions and heating, so equal ν and seed across k need not produce identical fields. The two focus rows in [primary.csv](primary.csv) are separate wide-band controls.

**Measurement.** For a return, the global maximum starts below 20, the core (comoving radius 3) hits 20, the global stop at 100 is never reached, and the sampled core maximum stays below 10 from t = 60 to the end near 80 or later. A stop only identifies large amplitude. Propagation, permanent vacuum change and the fate of a universe require additional evidence. A missing time or unavailable diagnostic is marked −1. In primary and fresh, snapshot is the first full-run hit time or the final time, with controls sampled at the same time when possible. The column h gives the global maximum then. Peak refers to the core over the history.

At that maximum, h = √y |F|. The local coefficient is −cm/y − w_T/a² − λ(h)h², positive for outward forcing. The inward spatial coefficient is −F·ΔF/(a²|F|²). These are terms of the field equation, not a test of the radial acceleration by themselves. Momentum and changes of field direction matter. The above2 column sums the K > 2 part of the same Laplacian projected on the peak direction, using the actual spatial symbol. The power share uses that projected field over the box. Compare the ratio only after checking the signs.

## 6. Reproduction and independent review

From this packet directory, run the following on a scratch copy. The comparison scripts regenerate enclosure.csv and strong.csv from the rounded data. Leave Python assertions enabled.

```bash
python check.py
python constants.py
python verify.py
python strong.py
```

For the complete numerical sequence, use `bash replay.sh` from a checkout containing both Git objects named in [replay.sh](replay.sh). The script extracts pinned dependencies into a new temporary directory and prints its location. Use Linux with fork, Git, GCC, Python 3, NumPy, SciPy and Matplotlib. Allow several GB of RAM and scratch space. Native floating-point operations and multiprocessing can change last digits and row order. Compare by run parameters. The individual simulations and stored-data checks were run during development. An independent end-to-end replay is still due.

**Requested independent test for Claude Code.** Freeze both parameter sets, the conditional preparation and the measurement above. First reproduce seed 6 and the five matched branches with an independently implemented time integrator and a dealiased Fourier force at increasing resolutions. Test whether the hit and return persist, and report the first discrepancy. Then draw fresh residuals before inspecting outcomes, retain all failures and repeat the benchmark controls. A frequency estimate in nature would also need a justified distribution of initial peaks and a treatment of correlations. No extrapolation to cosmological volume follows from this packet.
