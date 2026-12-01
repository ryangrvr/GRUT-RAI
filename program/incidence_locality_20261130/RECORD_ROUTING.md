# An acquired record inside an incidence-constrained channel

**PR #6 integrated test · 30 November 2026 · Builder verified**

A cue on one occupied edge writes a record on an incident edge. The record enables a rewrite that keeps the two cycles disconnected and opens an encoded channel within one of them. Both processes follow one stationary quantum Hamiltonian. In the matched controls the same receiver remains dark when the cue is absent or sits in the isolated component. The probe sees the same coupling on every occupied link under each history.

## One generator

Each potential edge has cue and record registers. Prepared port and carrier flags $\eta_f,\mu_e$ mark where a cue can be stored and where a record can be written. They transform with the vertices under relabeling. On distinct incident occupied edges $f,e$, the writer contributes

$$
-w\;\eta_f\mu_e n_f n_e(\sigma_{C_f}^-\sigma_{R_e}^+ + \mathrm{h.c.}).
$$

The writer term is summed over every permitted pair of ports. An occupied record $r_e$ enables the swap from the incidence test when $e$ is a retained central edge. Use the Laplacian of these permitted host transitions with coefficient $\lambda$, counting each graph adjacency once. Add the same on-site energy $-\lambda r_e$ at every record site. This sets the control levels in resonance on the chosen fixture. The matter term uses the occupied-graph Laplacian with coefficient $g$ and is active at all times. The Hamiltonian is permutation invariant when the edge registers and their flags are included. In the active preparation the supplied flags occur at $01$ for the cue and $12$ for the memory. No vertex label appears as a distinguished value in the law. Set $w=g=\lambda=\hbar=1$.

The input graph has a cycle $0-1-2-3-0$ and a disjoint second four-cycle. The writer shares vertex 1 with the memory. The record at $12$ can enable replacing $01,23$ by $02,13$ while keeping $12$. This removes the active contact with the cue port. In vacuum, the full reachable control sector is

| Control configuration | Graph | Cue occupation | Record occupation |
| --- | --- | ---: | ---: |
| Initial | Original $G_0$ | 1 | 0 |
| Intermediate | Original $G_0$ | 0 | 1 |
| Switched | Rewired $G_1$ | 0 | 1 |

The first pair is linked by writing, the second pair by the permitted switch. Both matrix elements are $-1$. The on-site term cancels the swap's diagonal contribution in the two record-occupied configurations. The resulting resonant three-state path transfers the vacuum control exactly to its switched endpoint at $t_w=\pi/\sqrt2$. The source excitation has become the record. The cue-free and isolated-cue controls have no accessible route to the record. These are differences of prepared states and port locations within one permutation-invariant law. The graph and local ports are supplied. The transfer is reversible and gives a record at the readout horizon. Permanent storage and autonomous commissioning beyond this process remain separate questions.

## The same reader has two response kernels

Prepare the sender as the vacuum or one excitation in $|a\rangle=(|1\rangle-|3\rangle)/\sqrt2$. The receiver observes sites 0 and 2 and can read their antisymmetric mode $|b\rangle=(|0\rangle-|2\rangle)/\sqrt2$. Both graphs preserve the span of $a,b$. The two conditioned Hamiltonian blocks are

$$
H_{G_0}\big|_{a,b}=2I,
\qquad
H_{G_1}\big|_{a,b}=3I+\sigma_x.
$$

The input mode is dark to the receiver in $G_0$ by the equal amplitudes of its two arms. The switch opens it without changing the probe coupling law. Eliminating the sender amplitude gives the receiver's graph-conditioned convolution kernels $K_{G_0}(t)=0$ and $K_{G_1}(t)=e^{-3it}$ in the specified units. The retained local frequency also changes from 2 to 3. In the full joint model let $C$ be the three-state control Hamiltonian and let $J$ project onto its switched configuration. The exact kernel on the receiver's control-space amplitudes is $J e^{-it(C+2I+J)}J$. It contains the control motion during the hold. The sender preparation supplies the independent initial-condition term in the reduced equation. The reported transfers use the full joint Hamiltonian and include reverse transitions.

## Distinguishability and causal continuity

For a vacuum/one-excitation preparation pair, the receiver difference is an excitation block of trace $p_R$ and a vacuum term of weight $-p_R$. Thus the trace distance available at a designated receiver is precisely its arrival probability. Allow a terminal receiver POVM at any of 17 declared times. This gives the same horizon observable in each benchmark,

$$
D_T=\max_{s\in\mathcal{T},\ 0\le s\le T}p_R(s).
$$

At the calibrated vacuum write time, prepare an independent later signal and use the same generator. The active history gives $D_T=0.52755661$ on the declared grid through $T=\pi/2$ after the write. The final fixed-time distance at $\pi/2$ is 0.51156708. No-cue and isolated-cue distances vanish exactly. There was also an uninterrupted run with independently prepared cue and signal present from time zero. The first arrival requires writing, switching and hopping, in that order. Integer matrix elements verify that the first receiver amplitude has order three, giving probability $t^6/36+O(t^8)$ in the chosen units. The uninterrupted run attained sampled horizon distance 0.69241529 by $t=t_w+\pi/2$. It involved no intermediate preparation or measurement. The later-probe test isolates prior physical history using an independently injected signal. Neither comparison changes the Hamiltonian during the run.

The complete graph partition still commutes with the generator. Both writing and graph switching have support inside a current component, and matter hopping preserves the particle number in each one. Hence across components $P_BH^kP_A=0$ for all $k$, including the record-controlled terms and their virtual sequences. Along a prepared path, a controlled swap remains an incidence move and the writer leaves the particle's path position unchanged. The graph-distance proof for single-site preparations and the layer-raising bound both continue to apply. The on/off result is for the specified coherent input mode. A different input need not be dark on the same connected graph. [Incidence proof and Gauss counterexample](README.md)

## The same receiver observable on three benchmarks

The entries are evaluated using each archived Hamiltonian. Time fractions refer to each protocol's stated readout interval. PR #3 uses the dimension-257 clock from preparation through 0.94. PR #5 uses a single-site input and receiver at detuning 160 over one hopping time and accepts any final graph. PR #6 starts its later signal after the vacuum writer and reads the pair of receiver sites over $\pi/2$ hopping units. The common statistic measures accessibility under these three declared instruments. The interval lengths, signal preparations, energies and mechanisms differ.

![Receiver distinguishability for the three protocols, scaled by their own readout intervals](RECEIVER_CURVES.svg)

The vertical scale is linear close to zero and logarithmic above $10^{-7}$. The markers show the evaluated horizons.

| Fraction of readout interval | PR #3 active route | PR #5 virtual shortcut | PR #6 after the acquired write |
| ---: | ---: | ---: | ---: |
| 0.00 | 0 | 0 | 0 |
| 0.25 | below $10^{-29}$ | $2.30828\times10^{-6}$ | 0.13742670 |
| 0.50 | below $10^{-29}$ | $7.16286\times10^{-6}$ | 0.39176574 |
| 0.75 | 0.20223485 | $1.03097\times10^{-5}$ | 0.52170649 |
| 1.00 | 0.90000000 | $1.14343\times10^{-5}$ | 0.52755661 |

The output contains all 17 samples, their cumulative maxima and the zero controls. The maxima are exact for ideal evolution on the declared grid. For a continuous choice of readout time the sampled values are lower bounds. This ruler puts readout, masking and causally restricted access in the same language. Work balances, retention costs and inheritance require their own resource measurements. This fixture supplies readable contrast and exact separation together. It leaves resource-funded development and independently generated shared geometry open. Verdict **B/C**.

## Replay

From the PR #6 checkout, `record_routing.py` runs the integrated experiment and the PR #5 comparison. To include the PR #3 curve, pass the exact archived source from commit `5ae95e060b48bf508aa65cdf11121cadfaa630d5`.

```sh
git fetch origin refs/heads/codex/grut-acquired-routing-20261130
git show 5ae95e060b48bf508aa65cdf11121cadfaa630d5:program/acquired_routing_20261130/acquired_routing.py > /tmp/grut_pr3_acquired_routing.py
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B program/incidence_locality_20261130/record_routing.py --pr3-replay /tmp/grut_pr3_acquired_routing.py
```

The output identifies the PR #3 source by digest. The integrated program enumerates the invariant control block, checks the graph pairing, verifies the two mode reductions and compares the dark arms. The PR #5 terminal sample agrees with its separately propagated record. A fresh replay using the archived PR #3 source reproduced the numeric output. [Declared tests](TEST_SPEC.md) · [Receiver curves](ROUTING_RESULTS.json)
