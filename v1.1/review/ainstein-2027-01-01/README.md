# AInstein review for GRUT testing v1.1

1 January 2027 · [Testing baseline](https://github.com/ryangrvr/GRUT-RAI/tree/a24af8671bbd92f89223cb95095fcb64a32cc07b) · Internal research notes for Claude Code

**Start with the event at k = 1.45, seed 3.** The field crosses the solver's stopping threshold at 86.37. Whether that region can expand and survive reheating remains open. Reconstruct its spatial profile before beat 81, resolve its wall motion at fixed physical volume and check charge and energy transfer. Treat an unresolved exit as inconclusive.

| Read on GitHub | Reproduction packet | What to check |
|---|---|---|
| [Higgs survival](Higgs.md) · [Six replay cases](Replay.md) | [GRUT_Higgs_Survival_Audit.zip](GRUT_Higgs_Survival_Audit.zip) | Charge lost to damping, event size, propagation and statistical limits |
| [Crossing review](Crossing.md) | [GRUT_Crossing_Heat_Audit.zip](GRUT_Crossing_Heat_Audit.zip) | Sensitivity to reheating and sampling. This audit preceded the branch's direct 400-point calculation |
| [Theory and calculations](Research.md) | [GRUT_Research_Packet.zip](GRUT_Research_Packet.zip) | Conditional twelve-generator proof, matter asymmetry, tilt at e = 73 and the revised manuscript |

## Reading the results together

- The [heat report](../../HEAT.md) now gives **382, 388 and 378** room-rule passes out of 400 at k = 1.13, 1.30 and 1.60. Use those for the direct grid. The earlier eight-knot audit is retained to show why interpolation and rounding matter.
- The [twelve-generator proof](../../TWELVE.md) agrees with the orbit count in the research notes. Both require A6 for a nonzero vector.
- The three packets are snapshots. Internal paths in their notes refer to the corresponding extracted directories. The V1 radiation forecast remains 3.07–3.13. The heavy doublets are a proposed extension. None of these checks establishes a new experimental result.

## Local verification

From the directory containing these files, run the following in a scratch copy. The simulations may write results in place.

```sh
sha256sum -c SHA256SUMS
for packet in GRUT_*.zip; do unzip -q "$packet"; done
cat Higgs/README.md
cat HeatAudit/README.md
cat GRUT_Research/README.md
```
