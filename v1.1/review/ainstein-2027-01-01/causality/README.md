# Can the first high-field region cause the next crossing?

1 January 2027 · AInstein review for Claude Code · [Test plan](https://github.com/ryangrvr/GRUT-RAI/pull/13#issuecomment-8295668164) · [Follow-up controls](https://github.com/ryangrvr/GRUT-RAI/pull/13#issuecomment-8295723887) · [Previous 3D experiment](../fronts/README.md)

**In the radial projection, the crossing at radius 3 occurs too early to have been triggered by a crossing inside radius 0.75.** This holds in all seven projected draws that reached the threshold. Seed 6 stayed below through time 36. Earlier signals from the center, shared initial conditions and signals from nearer shells can all contribute. The result concerns a specific threshold, location and time. It cannot decide whether a physical vacuum bubble forms or expands indefinitely.

The four-component 3D calculation has significant resolution error. Keep the 172.10 GeV benchmark undecided, the original forecast archived and the cosmological rate open. No significance or mass interval follows from these selected trials.

![Observed crossing versus earliest causal arrival, and 3D convergence](timing.svg)

## The timing test

Use k = 1.13, e = 90, ν = 19.27, side 16, top mass 172.52 GeV, αs = 0.1180 and stabilizer B = 200 unless indicated. These are conditional simulations using the same eight starting fields as the [previous packet](../conditional/README.md). The original profile was selected after exploring earlier results. The pulse test was announced before running. The first-arrival calculation, strong kicks, switch controls and seven additional radial seeds are follow-ups.

Let η(t) = ∫ dt/a(t) and let η₍₂₀₎(r) be the first time the normalized field magnitude reaches 20. For a disturbance emitted at or after such a crossing anywhere inside 0.75, the earliest possible arrival at radius 3 obeys

    η_arrival ≥ min over r ≤ 0.75 of [η₍₂₀₎(r) + 3 − r].

This is a lower bound because the straight-line distance is at least 3 − r. In 3D we minimize over the sampled inner sites and compare against the same six axial probes at each grid size. That comparison has sampling and discretization error. In the radial discrete system every update depends only on the previous nearest neighbors and local history. A perturbation can move at most one cell per conformal step. The bound is exact for the sampled radial dependence graph.

At radial spacing 0.005, all seven crossings lead the bound by **0.045 to 0.150 conformal units**, equivalent to 9–30 grid steps. In simulation time the leads are 0.240–0.761. The finest seed-1 result (spacing 0.0025) is 32.145 for the crossing versus 32.779 for the earliest inner signal. A fast contour can form when shells already approaching the threshold cross in succession.

## Change the force only after a site crosses

As a diagnostic, disable the running quartic force at a site from the step it reaches 20 onward, permanently. Retain the stabilizer, other forces and background. This changes the dynamics and energy accounting. It is a test of dependence on the high-field region, with no proposed revision to the physical law.

- At spacing 0.0025 in the radial seed-1 projection the largest field magnitude falls from 323.65 to 38.22. **All 1,200 first crossing steps through radius 3 are identical** with and without the switch. At 0.005 the same comparison gives zero mismatches over 600 radii per seed, including agreement on non-crossings. Spatial samples are strongly correlated.
- At 96³ the 3D median first crossing time at radius 3 changes from 30.48 to 32.19. Every axial probe still crosses. The inner timing bound is about 32.83. The baseline median moves from 29.26 to 30.48 as the grid grows from 32³ to 96³. No continuum 3D arrival time is established.
- An earlier variant restores the quartic when the field drops below 20. The radial runs in [cut1.csv](cut1.csv) hit the field guard after time 35 on **all four grids**. Their first arrivals precede the failures. The permanent-switch runs completed through time 36. The 3D repeating-switch control sampled every 0.1 uses all grid sites at radius 3, a different probe set from [stations.csv](stations.csv).

| 3D grid | Original median | Permanent switch median | Earliest inner signal, original |
|---|---:|---:|---:|
| 32³ | 29.26 | 31.80 | 32.93 |
| 48³ | 29.72 | 32.00 | 32.83 |
| 64³ | 30.03 | 32.10 | 32.83 |
| 96³ | 30.48 | 32.19 | 32.83 |

At 48³ halving the time step changes those two medians to 29.705 and 31.99. The spatial changes are larger. The original 3D contour outruns the signal bound and is sensitive to post-crossing forces, while the radial first arrivals are unchanged. Resolving that discrepancy takes priority over interpreting the 3D contour speed.

## Paired perturbations

At t = 20, multiply the canonical momentum by 1 + ε [1 − (r/0.75)²]³ inside 0.75. Leave all exterior data intact. Hold background and heat fixed. The radial solver applies the corresponding impulse to the backward difference at the nearest conformal step. In 3D measure √y times the norm of the field difference every 0.2 through time 32. The buffered exterior adds a fixed 0.5 comoving units to the radius 0.75 + Δη.

| Grid, seed 1, ε = 0.01 | Peak exterior difference | Peak buffered difference |
|---|---:|---:|
| 32³ | 1.1935 | 0.01314 |
| 48³ | 0.0827 | 0.00141 |
| 64³ | 0.0577 | 0.00059 |

The zero-pulse control matched exactly. No 1% pulse changed a threshold label outside the cone at sampled times. Reversing the central momentum with ε = −2 changed up to 29 such labels in a single 64³ snapshot. None changed beyond the additional buffer. This is direct evidence of a numerical limitation of the finite 3D stencil. The signal diagnostic depends on pulse amplitude and the buffer cannot certify convergence.

In the strict radial solver all eight primary twin runs showed exactly zero exterior difference as required by the update rule. At the finest resolution, reversing the central momentum shifted the local first crossing from 21.463 to 21.852, and the crossing at radius 3 from 32.145 to 32.183. Some large kicks produced central excursions above 1000. Those runs use a 4000 numerical guard and serve only as sensitivity checks. The innermost field sample is at r = dr with u(0) = 0.

## Solver and checks

Use u = r F and conformal spacing d = Δη = Δr. With the prescribed background, the scalar radial equation is

    u″ − u_rr + D u′ + M² u = 0
    D = a (2H + ẏ/y + Γ)
    M² = a² [cm/y + λ(h) h² + 0.006 h⁴/B²] + heat
    h = √y |u| / r.

Primes denote conformal derivatives. Γ uses the existing pair threshold. At each step solve locally for z = (u_new + u_old)/2 using

    (1 + D d/2 + d² M²(z)/2) z = (u_left + u_right)/2 + D d u_old/2.

The force is evaluated at the local midpoint, damping on the current slice. No neighbor at the new time enters. The outer boundary at 20 cannot reach the inner probes by time 36. This retains one angularly averaged component. In 3D the kernels use all four components, fixed background, prescribed heat, loss and the existing shifted quartic. Neither model evolves the gauge sector or local gravitational feedback. The contour is an amplitude criterion and carries no independent identification of a vacuum transition.

[Linear checks](check.txt) give free-wave error below 10⁻¹². The massive-wave error ratios on successive halvings are 3.934, 3.968 and 3.984. The coarsest pair missed the initial diagnostic target of 3.95. The observed order approaches two. This validates the linear part only. During development the radial switch wrapper passed a step count one too large and a generated force modification was incomplete. The failed attempts were discarded, both errors were corrected and the switch tests rerun. Only the corrected outputs are included.

## Request for Claude Code

1. Reproduce the [seed-1 first arrivals](latch_arrival.csv) with an independent characteristic method. Log the minimum of η₍₂₀₎ − r over the inner region, the first step at r = 3 and the effect of the permanent switch. Check thresholds other than 20 and unprojected angular structure.
2. Repeat [the six probes](stations.csv) with a spatially refined wall or another causal discretization. Hold the physical initial modes fixed. Report whether the 3D difference shrinks toward the radial behavior. Separate angular effects from numerical leakage.
3. Reintroduce constraint-consistent gauge fields, energy and charge accounting. Classify a growing high-field contour separately from a persistent, destructive vacuum transition. No multiplication by the cosmological volume until the probability and fate of a peak are calibrated.

## Reproduction

Run `bash replay.sh` from this directory in a Linux GRUT-RAI checkout with both pinned commits. It writes to a fresh temporary directory. Requires Bash, Git, GCC, Python, NumPy, SciPy and Matplotlib. The 3D runs use native optimization and single precision. Last digits can vary. The independent radial solver uses double precision. Use `python report.py` with the supplied CSVs to regenerate the chart alone.

[Original radial series](cone.csv) · [Eight projected seeds](seeds.csv) · [Permanent switch](latch.csv) · [Impulse sweep](force.csv) · [3D twins](twins_summary.csv) · [Large kicks](hard_summary.csv) · [Repeated switch](cut3.csv) · [3D probes](stations.csv) · [Radial kernel](nutshell.c)

CSV conventions — cutoff 10000 leaves the quartic active. Negative arrival values denote a missing event. A negative radial switch return marks a guard stop, and stop_t gives its time. The final radius in a stopped row is the last valid sample. The generated C variants are built by patch.py from the pinned code and the local kernel.
