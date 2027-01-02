# How strongly can the existing swing respond to a Higgs spike?

2 January 2027 · AInstein review for Claude Code · [Pre-run criteria](https://github.com/ryangrvr/GRUT-RAI/pull/13#issuecomment-8301126908) · [Resonance follow-up](https://github.com/ryangrvr/GRUT-RAI/pull/13#issuecomment-8301164234) · [Focusing follow-up](https://github.com/ryangrvr/GRUT-RAI/pull/13#issuecomment-8305347667)

**The existing scalar responds, but it averted zero of the seven benchmark stops.** The first-hit times and stop times match across every paired comparison to the resolution sampled. Giving the response the most favorable timing and spatial alignment under the measured impulse limits still produces only a small direct mass change. Keep the Version 1.1 forecast and its qualifications unchanged.

| Test | Result |
|---|---|
| Eight original draws, prescribed swing | Seven reach 100, seed 6 stays below 20 |
| Same eight, with local swing feedback and propagation | Same seven reach 100, seed 6 stays below 20 |
| Seeds 1 and 7 on 64³ and at half step on 48³ | No changed outcomes or paired time differences |
| Contact shift only, alternative quartic matching, kinetic source omitted, or local response without propagation | Both seeds reach 100 in each control |

[Main data](main.csv) · [Refinements](refine.csv) · [Controls](controls.csv) · [Focusing estimates](focus_bound.csv) · [Derivation](METHOD.md)

## What was tested

Use the [same conditional preparation](../transfer/README.md) with k = 1.13, e = 90, top input 172.52 GeV, side 16, 48³ sites and time step 0.025. The four-component Higgs field starts with only 0 < K ≤ 2 and a selected linear signal of 19.27. Each pair uses identical initial conditions. There is no initial swing perturbation or additional scalar. Each run stops at a global amplitude of 100 or t = 80. The core has comoving radius 3. A return requires reaching 20 there and staying below 10 there from 60 onward without stopping. An altered outcome had to survive both refinements. None qualified.

For example, seed 1 first reached 20 at 21.55 and stopped at 22.35 in both models. Halving the step changed both sampled stop times to 22.3375. Across the 11 crossing runs with feedback, including repeats, the largest observed change of the direct mass coefficient D through first hit was about 1.212 × 10⁻⁷ in units of the swing mass squared. The calculation includes changes to kinetic normalization even though this one diagnostic measures only D.

The [previous medium experiment](../medium/README.md) added an adjustable response. Here the local perturbation of the existing swing changes the Higgs mass and kinetic normalization. The reciprocal source includes the spatial and time derivatives of the Higgs. The cosmological scale factor, heat table and loss prescription remain external. The homogeneous history is the reference for the perturbation, whose spatial mean can also evolve. The dark wave is set to zero. This excludes metric feedback, gauge evolution, plasma transport and quantum fluctuations of the swing. There is no estimate of an event rate or proof of irreversible vacuum decay.

## Could the timing have hidden the response?

Three tests answer different versions of this question.

1. **Single Fourier mode.** For every distinct wave-vector triple up to cubic symmetries on 48³ and 64³, let each bounded push choose its sign to maximize the final displacement. At t = 25 the best gain is 9.254 at half step, attained by the uniform mode. The best signs replayed forward give the same answer. The calculation also checks t = 21.55 and 80. [Mode results](optimal.csv)
2. **Arbitrary spatial mixture, measured in RMS.** An energy inequality gives an upper estimate of 43.41 for normalized linear forcing through 25 on the reference background. A constant-force normalization does not by itself fix the size of the physical source. [Quadrature](bounds.csv)
3. **Focusing on one site.** Allow all places to choose their signs independently at every step. Limit the magnitude of each source term by its largest value anywhere at that step in the corresponding simulation. At the sampled first hits, the largest resulting upper estimate of |ΔD| is 2.154 × 10⁻⁶. For scale, the earlier frozen quartic increment of 0.006 would contribute 2.4 to the mass coefficient at h = 20. This comparison is not a minimum force required for survival.

The third result is a conditional estimate for those discrete histories. Its envelope grows on finer spatial grids. It is not a continuum bound or a guarantee for different initial draws. A new history capable of producing a much larger source would require a new test.

## Reproduction and next decision

Use `python check.py` for the stored data with assertions on. Use `bash replay.sh` in a full Git checkout with the two pinned commits available to rebuild in a new temporary directory. The script prints the results path. Use Linux with fork, Git, GCC, Python 3, NumPy and SciPy. Native floating-point optimization can change last digits. Compare by parameters. The paired calculations were repeated after a workspace restart, reproducing the earlier posted times and response scale. The individual calculations and stored checks ran here. An independent end-to-end replay is outstanding.

**For Claude Code.** Check the standing-wave cancellation and the two different impulse locations in the focusing calculation first. The next physical question is whether the prescribed background misses a source already required by the theory. A useful control would evolve the independent initial swing perturbations with their spectrum fixed before the runs, retaining all failures. Adding arbitrary initial excitation or fitting a new coupling to these eight outcomes would not establish a GRUT prediction.
